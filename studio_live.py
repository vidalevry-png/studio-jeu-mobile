"""One text-only V4 pilot. No retries, model fallback, generated code execution or merge."""
from contextlib import contextmanager
import difflib
import hashlib
import http.client
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

from studio_budget import (REF, day_at, now_paris, number, GitLedger, PIN,
                           require, reserve, reserve_pair, reconcile, PARIS, PROVIDERS)
from studio_pilot import BRIEF, LIMIT, PILOT_ID as FIRST_ID, RATES, STEPS, estimate_plan

REPO = "vidalevry-png/studio-jeu-mobile"
V4 = "863db9796f8ca119f4b6e09de281c5144b93e8ba43ce87a1452a8ff575870fba"
LABELS = ["3 TOUCHES EXACTES    +1 FREIN", "STOP !  REJOUE SUR LA GRILLE",
          "Validation à la fin", "Tape dans cette zone"]


def event(step, provider, status, **fields):
    # Only internal constants and validated numbers. Never log exception messages,
    # request headers, payloads, response bodies, prompts or raw provider errors.
    print("SURGE_PILOT " + json.dumps(dict(step=step, provider=provider,
          status=status, **fields), separators=(",", ":")), flush=True)


@contextmanager
def trace(step, provider="studio"):
    event(step, provider, "started")
    try:
        yield
    except Exception as exc:
        event(step, provider, "failed", error=type(exc).__name__)
        raise
    else:
        event(step, provider, "ok")


def check(ok, reason):
    if not ok:
        event("validation", "studio", "failed", reason=reason)
        require(False)


def request(host, path, headers, body=None):
    conn = http.client.HTTPSConnection(host, timeout=70)
    try:
        conn.request("GET" if body is None else "POST", path, body, headers)
        res = conn.getresponse()
        provider = {"api.anthropic.com":"claude", "api.openai.com":"openai",
                    "api.github.com":"github"}[host]
        event("http", provider, "received", http_status=int(res.status))
        require(res.status == 200)
        return json.loads(res.read(500000))
    finally:
        conn.close()


PILOT_ID = "v4.bonus.pilot.2"
PRIOR_HEAD = "3bf753ff06e299c6c06827b24ed6d1dcc6da3e96"


def resume_once(directory, day, prior=PRIOR_HEAD):
    # The approved retry can only start from the exact observed ledger.
    store = GitLedger(directory)
    store.git("fetch", "--no-tags", "origin", REF)
    check(store.git("rev-parse", "FETCH_HEAD") == prior, "ledger_changed")
    store.git("update-ref", PIN, prior, "0"*40)
    head, state = store.read()
    require(head == prior)
    for provider in PROVIDERS:
        previous = state["entries"][FIRST_ID+":"+provider]
        require(previous["day"] == day and previous["actual"] is None)
    return store


def check_history(payload, current):
    runs = payload["workflow_runs"]
    require(len(runs) == payload["total_count"])
    seen = set()
    for r in runs:
        if r["path"].endswith(("/studio.yml", "/surge-pilot.yml")) and r["id"] != current:
            require(r["status"] == "completed" and r["run_attempt"] == 1)
            seen.add(r["id"])
    # Known cycle, preflight failure and both attempts with unresolved holds.
    require(seen == {51269949166, 51319568111, 51320529748, 51321602143, 51322711211, 51325952261, 51329965360})


def preflight():
    e = os.environ
    require(e["GITHUB_REPOSITORY"] == REPO and e["GITHUB_RUN_ATTEMPT"] == "1")
    require(e["GITHUB_REF"] == "refs/heads/surge/budget/offline-ledger")
    day = day_at(now_paris)
    estimate_plan(day, int(e["FX_PPM"]), int(e["TAX_BPS"]))
    runs = request("api.github.com", "/repos/"+REPO+
                   "/actions/runs?per_page=100&created=%3E%3D2026-12-22T23:00:00Z",
                   {"User-Agent":"surge-pilot", "Authorization":"Bearer "+e["GH_READ"]})
    check_history(runs, int(e["GITHUB_RUN_ID"]))
    return day


def call(stage, prompt, send=request, *, steps=STEPS):
    _, provider, inputs, outputs = next(t for t in steps if t[0] == stage)
    model, ri, ro = RATES[provider]
    headers = {"Content-Type":"application/json"}
    if provider == "claude":
        host, path = "api.anthropic.com", "/v1/messages"
        headers.update({"x-api-key":os.environ["ANTHROPIC_API_KEY"],
                        "anthropic-version":"2023-06-01"})
        data = dict(model=model, messages=[dict(role="user",content=prompt)], max_tokens=outputs)
    else:
        host, path = "api.openai.com", "/v1/responses"
        headers["Authorization"] = "Bearer " + os.environ["OPENAI_API_KEY"]
        data = dict(model=model, input=prompt, max_output_tokens=outputs, store=False)
    payload = json.dumps(data, ensure_ascii=False).encode()
    check(len(payload) + 1024 <= inputs, "input_limit")
    response = send(host, path, headers, payload)
    check(response["model"] == model or re.fullmatch(re.escape(model)+r"-\d{4}-\d\d-\d\d",response["model"]), "model_mismatch")
    check(isinstance(response.get("usage"), dict), "missing_usage")
    u = response["usage"]
    i, o = number(u["input_tokens"]), number(u["output_tokens"])
    check(response.get("id"), "missing_receipt")
    check(0 < i <= inputs and 0 < o <= outputs, "usage_out_of_range")
    if provider == "claude":
        stop = response.get("stop_reason")
        safe_stop = stop if stop in ("end_turn","max_tokens","refusal","pause_turn","stop_sequence","tool_use","model_context_window_exceeded") else "other"
        event(stage, provider, "receipt", stop=safe_stop, inputs=i, outputs=o)
        check(stop == "end_turn" or (stage == "design" and stop == "max_tokens"),
              "claude_incomplete")
        check(not u.get("cache_creation_input_tokens") and not u.get("cache_read_input_tokens"), "unexpected_cache")
        parts = response["content"]
    else:
        reason = (response.get("incomplete_details") or {}).get("reason")
        safe_reason = reason if reason in ("max_output_tokens","content_filter") else "other"
        event(stage, provider, "receipt", inputs=i, outputs=o,
              stop="completed" if response.get("status")=="completed" else safe_reason)
        check(response.get("status") == "completed", "openai_incomplete")
        parts = [p for item in response["output"] if item["type"]=="message" for p in item["content"]]
    result = "".join(p["text"] for p in parts if p["type"] in ("text","output_text")).strip()
    if provider == "claude" and stop == "max_tokens":
        # Advice only. Never pass a cut-off sentence or accept a partial review.
        lines = [line.strip() for line in result.splitlines()
                 if line.strip().endswith((".", "!", "?"))]
        check(lines, "no_complete_design_advice")
        result = "\n".join(lines)
    check(result, "empty_text")
    return result, i, o


def make_patch(source, answer):
    # Tolerate a single JSON code fence, never free text or additional blocks.
    fence = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", answer.strip(), re.S | re.I)
    labels = json.loads(fence.group(1) if fence else answer)
    check(type(labels) is list and len(labels) == len(LABELS), "label_count")
    changed = source
    for index, (old, new) in enumerate(zip(LABELS, labels)):
        check(type(new) is str and 0 < len(new) <= len(old), f"label_{index}_length")
        check(re.fullmatch(r"[\w À-ÿ!+.,:…’\-]+", new) and new.strip(), f"label_{index}_characters")
        check(source.count("'"+old+"'") == 1, f"source_{index}_not_unique")
    check("3" in labels[0] and "FREIN" in labels[0].upper(), "missing_frein_or_count")
    replacements = {"'"+old+"'": "'"+new+"'" for old,new in zip(LABELS,labels)}
    changed = re.sub("|".join(map(re.escape, replacements)), lambda m: replacements[m[0]], source)
    check(changed != source, "unchanged_patch")
    return "".join(difflib.unified_diff(source.splitlines(True),changed.splitlines(True),
                                       "a/index.html","b/index.html",n=1))


def review_status(text):
    """Only a standalone, unambiguous first line can express a verdict."""
    normalized = unicodedata.normalize("NFC", text.strip().lstrip("﻿")).upper()
    lines = normalized.splitlines()
    if not lines:
        return "manual_review"
    if ("❌" in lines[0] and "APPROUV" in lines[0]) or ("✅" in lines[0] and "REFUS" in lines[0]):
        return "manual_review"
    first = lines[0].strip().lstrip("#> ✅❌️").strip()
    first = first.replace("**", "").replace("__", "").strip(" `*_.!")
    match = re.fullmatch(r"(?:VERDICT\s*:\s*)?(APPROUV[ÉE]|REFUS[ÉE])", first)
    if not match:
        return "manual_review"
    if re.search(r"\b(?:APPROUV[ÉE]|REFUS[ÉE])\b", "\n".join(lines[1:])):
        return "manual_review"
    return "director_review" if match[1].startswith("APPROUV") else "revise"


def save_candidate(directory, patch, report):
    if directory is not None:
        with trace("artifacts"):
            directory.mkdir(exist_ok=True)
            if report["status"] == "review_pending":
                (directory / "candidate.diff").write_text(patch, encoding="utf-8")
            tmp = directory / "review.json.tmp"
            tmp.write_text(json.dumps(report, ensure_ascii=False), encoding="utf-8")
            tmp.replace(directory / "review.json")


def pilot(store, source, fx, tax, clock=now_paris, invoke=call, *, directory=None):
    day = day_at(clock)
    plan, held = estimate_plan(day, fx, tax)
    with trace("reserve"):
        rows = store.read()[1]["entries"]
        for provider in PROVIDERS:
            previous = rows.get(FIRST_ID+":"+provider)
            if previous:
                check(previous["maximum"] + held[provider] <= LIMIT, "combined_pilot_cap")
        require(reserve_pair(store, PILOT_ID, list(plan.values()), clock) == held)
    spent = dict.fromkeys(PROVIDERS, 0)
    usage = []
    def run(stage, prompt):
        q = plan[stage]
        with trace(stage+"_budget", q.provider):
            entries = store.read()[1]["entries"]
            require(day_at(clock) == day and clock().astimezone(PARIS).hour < 23)
            for provider in PROVIDERS:
                row = entries[PILOT_ID+":"+provider]
                require(row["actual"] is None and row["maximum"] == held[provider] and row["day"] == day)
        with trace(stage, q.provider):
            answer, i, o = invoke(stage, prompt)
        _, ri, ro = RATES[q.provider]
        cost = ((i*ri+o*ro)*fx*(10000+tax)*115+10**12-1)//10**12
        check(cost <= q.maximum(day), "quote_exceeded")
        spent[q.provider] += cost
        usage.append(dict(stage=stage, model=q.model, input_tokens=i, output_tokens=o))
        return answer
    context = BRIEF+" 3 touches en 3 s, validation au terme, 2 ou 4 échouent. Libellés actuels "+json.dumps(LABELS,ensure_ascii=False)
    design = run("design", context+" Propose en français une amélioration en 400 caractères.")
    answer = run("patch", context+" Conseil de conception "+design[:600]+
                 " Renvoie uniquement un tableau JSON de 4 chaînes françaises, dans cet ordre. "
                 "Longueurs maximales "+str(list(map(len,LABELS)))+
                 ". Premier libellé avec 3 et FREIN. Caractères permis : lettres, chiffres, espaces et ! + . , : … ’ - . Aucun code.")
    with trace("validate_patch", "openai"):
        patch = make_patch(source, answer)
    report = dict(design=design, review=None, status="review_pending", usage=usage,
                  estimated_micro_eur=spent, settled=False)
    save_candidate(directory, patch, report)
    verdict = run("review", context+" Candidat "+answer+
                  " Évalue la clarté pour débutants et experts. Première ligne uniquement "
                  "APPROUVE ou REFUSE, sans Markdown. Justifie à partir de la deuxième ligne.")
    report.update(review=verdict, status=review_status(verdict))
    event("validate_review", "claude", report["status"])
    save_candidate(directory, patch, report)
    for p in PROVIDERS:
        with trace("settle", p):
            reconcile(store, PILOT_ID+":"+p, lambda key,row: spent[row["provider"]], clock)
    report["settled"] = True
    save_candidate(directory, patch, report)
    return patch, report


def recover_patch(store, source, fx, tax, directory, clock=now_paris, invoke=call):
    run_id = "v4.bonus.recover.1"
    day = day_at(clock)
    plan, held = estimate_plan(day, fx, tax)
    with trace("reserve", "openai"):
        entries = store.read()[1]["entries"]
        prior = sum(entries[x+":openai"]["maximum"] for x in (FIRST_ID, PILOT_ID))
        require(prior + held["openai"] <= LIMIT)
        require(reserve(store, run_id, [plan["patch"]], clock) == {"openai":held["openai"]})
    prompt = (BRIEF + " 3 touches en 3 s, validation au terme, 2 ou 4 échouent. "
              "Réécris uniquement les quatre libellés de FREIN, dans cet ordre : "
              + json.dumps(LABELS, ensure_ascii=False) +
              ". Renvoie un tableau JSON de 4 chaînes en français, sans commentaire. "
              "Longueurs maximales " + str(list(map(len,LABELS))) +
              ". Premier libellé avec 3 et FREIN. Garde le sens et le gain +1. "
              "Lettres, chiffres, espaces et ! + . , : … ’ - uniquement. Change au moins un libellé.")
    with trace("patch", "openai"):
        require(day_at(clock) == day and clock().astimezone(PARIS).hour < 23)
        answer, i, o = invoke("patch", prompt)
    model, ri, ro = RATES["openai"]
    cost = ((i*ri+o*ro)*fx*(10000+tax)*115+10**12-1)//10**12
    require(0 < cost <= held["openai"])
    with trace("validate_patch", "openai"):
        diff = make_patch(source, answer)
    report = dict(status="review_pending", review=None, settled=False,
                  usage=[dict(stage="patch",model=model,input_tokens=i,output_tokens=o)],
                  estimated_micro_eur={"openai":cost})
    save_candidate(directory, diff, report)
    with trace("settle", "openai"):
        reconcile(store, run_id+":openai", lambda *_: cost, clock)
    report["settled"] = True
    save_candidate(directory, diff, report)


if __name__ == "__main__":
    try:
        with trace("preflight", "github"):
            day = preflight()
        if sys.argv[1:] == ["--check"]:
            sys.exit(0)
        with trace("credentials"):
            require(sys.argv[1:] == ["--patch-only"])
            require(os.getenv("OPENAI_API_KEY"))
        with trace("source"):
            raw = Path("v4/index.html").read_bytes()
            require(hashlib.sha256(raw).hexdigest() == V4)
        with trace("ledger"):
            store = resume_once(".", day)
        recover_patch(store, raw.decode(), int(os.environ["FX_PPM"]), int(os.environ["TAX_BPS"]),
              directory=Path("pilot-output"))
    except Exception as exc:
        event("pilot", "studio", "aborted", error=type(exc).__name__)
        sys.exit("See SURGE_PILOT events. No automatic retry.")
