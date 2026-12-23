"""Offline-testable, conservative Studio ledger. All euro amounts are micro-EUR."""
import base64
import binascii
import os
import json
import re
import subprocess
from dataclasses import dataclass
from datetime import datetime
from zoneinfo import ZoneInfo

PARIS = ZoneInfo("Europe/Paris")
CAP = 5_000_000
PROVIDERS = ("claude", "openai")
REF = "refs/heads/surge-budget-ledger"


class Blocked(RuntimeError):
    pass


def require(condition):
    if not condition:
        raise Blocked("Unknown or unsafe Studio budget")


def check_id(value):
    require(type(value) is str and re.fullmatch(r"[a-zA-Z0-9._:-]{1,128}", value))


def number(value):
    require(type(value) is int and value >= 0)
    return value


@dataclass(frozen=True)
class Quote:
    provider: str
    model: str
    # Upper bounds per attempt in micro-USD, rounded UP by the tariff adapter.
    input_cost: int
    output_cost: int
    images: int
    tools: int
    other: int
    attempts: int
    eur_per_usd_ppm: int
    tax_bps: int
    valid_day: str

    def maximum(self, day):
        require(self.provider in PROVIDERS and self.valid_day == day)
        check_id(self.model)
        require(number(self.attempts) > 0 and number(self.eur_per_usd_ppm) > 0)
        require(number(self.input_cost) > 0 and number(self.output_cost) > 0)
        base = sum(map(number, (self.input_cost, self.output_cost, self.images,
                                self.tools, self.other)))
        numerator = base * self.eur_per_usd_ppm * (10000 + number(self.tax_bps))
        # Round per attempt, not after summing retries.
        return self.attempts * ((numerator + 10**10 - 1) // 10**10)


# Provision independently from a trusted source, never from the current remote tip.
PIN = "refs/surge/verified"


class GitLedger:
    """One linear history, outside the checkout. Never bootstrap a missing ledger."""
    def __init__(self, directory, key):
        # No default, no plaintext fallback. Supply a dedicated key out of band.
        require(type(key) is bytes and len(key) == 32)
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        self.cipher = AESGCM(key)
        self.directory = directory

    def git(self, *args, data=None):
        return subprocess.run(["git", *args], cwd=self.directory, input=data,
                              capture_output=True, text=True, timeout=30,
                              check=True).stdout.strip()

    @staticmethod
    def context(parent):
        return ("surge/vidalevry-png/studio-jeu-mobile/v1/" + REF + "/" + parent).encode()

    def seal(self, state, parent):
        nonce = os.urandom(12)
        payload = json.dumps(state, sort_keys=True).encode()
        encrypted = self.cipher.encrypt(nonce, payload, self.context(parent))
        return base64.b64encode(nonce + encrypted).decode("ascii")

    def unseal(self, encoded, parent):
        from cryptography.exceptions import InvalidTag
        try:
            raw = base64.b64decode(encoded, validate=True)
            require(len(raw) >= 28)
            payload = self.cipher.decrypt(raw[:12], raw[12:], self.context(parent))
            return json.loads(payload)
        except (InvalidTag, binascii.Error, ValueError):
            raise Blocked("Invalid encrypted ledger") from None

    def snapshot(self, oid):
        parent = self.git("show", "-s", "--format=%P", oid)
        require(not parent or re.fullmatch("[0-9a-f]{40}", parent))
        state = self.unseal(self.git("show", oid + ":ledger.enc"), parent)
        require(state.keys() == {"version", "entries", "frozen"})
        require(type(state["version"]) is int and state["version"] == 1)
        require(state["frozen"] is False and type(state["entries"]) is dict)
        totals(state["entries"], "9999-12-31")
        return state

    def read(self):
        # Each runner needs its own checkout. A fresh runner must receive
        # a trusted checkpoint, not silently accept an empty or restored ledger.
        try:
            pin = self.git("rev-parse", "--verify", PIN)
        except subprocess.CalledProcessError as exc:
            raise Blocked("Trusted ledger checkpoint missing") from exc
        require(re.fullmatch(r"[a-f0-9]{40}", pin))
        self.git("fetch", "--no-tags", "origin", REF)
        head = self.git("rev-parse", "FETCH_HEAD")
        state = self.snapshot(pin)
        previous = pin
        for oid in self.git("rev-list", "--reverse", pin + ".." + head).splitlines():
            require(self.git("show", "-s", "--format=%P", oid) == previous)
            following = self.snapshot(oid)
            before, after = state["entries"], following["entries"]
            require(before.keys() <= after.keys())
            for key, row in before.items():
                current = after[key]
                if row["actual"] is None:
                    require(dict(current, actual=None) == row)
                else:
                    require(current == row)
            require(all(after[k]["actual"] is None for k in after.keys() - before.keys()))
            previous, state = oid, following
        require(previous == head)
        if head != pin:
            self.git("update-ref", PIN, head, pin)
        return head, state

    def commit(self, parent, state):
        blob = self.git("hash-object", "-w", "--stdin", data=self.seal(state, parent))
        tree = self.git("mktree", data=f"100644 blob {blob}\tledger.enc\n")
        oid = self.git("commit-tree", tree, "-p", parent, "-m", "Studio budget")
        # A normal fast-forward alone would accept two identical commits made
        # in the same second. Include a nonce per writer in the state instead.
        self.git("push", "--porcelain", "--force-with-lease=" + REF + ":" + parent,
                 "origin", oid + ":" + REF)
        return oid


def now_paris():
    return datetime.now(PARIS)


def day_at(clock):
    instant = clock()
    require(instant.tzinfo is not None)
    return instant.astimezone(PARIS).date().isoformat()


def totals(entries, day):
    spent = dict.fromkeys(PROVIDERS, 0)
    for key, row in entries.items():
        check_id(key)
        require(row.keys() == {"day", "provider", "maximum", "actual", "nonce"})
        require(row["provider"] in PROVIDERS and 0 < number(row["maximum"]) <= CAP)
        require(datetime.strptime(row["day"], "%Y-%m-%d").date().isoformat() == row["day"] <= day)
        actual = row["actual"]
        if actual is None:
            # Unknown charges remain reserved even across midnight.
            spent[row["provider"]] += row["maximum"]
        else:
            require(number(actual) <= row["maximum"])
            if row["day"] == day:
                spent[row["provider"]] += actual
    return spent


def reserve(store, run_id, quotes, clock=now_paris):
    """One atomic plan for all attempts/fallbacks. No request on any failure."""
    import uuid
    check_id(run_id)
    day = day_at(clock)
    head, state = store.read()
    entries = state["entries"]
    spent = totals(entries, day)
    require(not any(k.startswith(run_id + ":") for k in entries))
    require(isinstance(quotes, (tuple, list)) and quotes)
    requested = {}
    for q in quotes:
        require(type(q) is Quote)
        requested[q.provider] = requested.get(q.provider, 0) + q.maximum(day)
    for p, amount in requested.items():
        require(spent[p] + amount <= CAP)
        key = run_id + ":" + p
        check_id(key)
        entries[key] = dict(provider=p, day=day, maximum=amount, actual=None,
                            nonce=uuid.uuid4().hex)
    store.commit(head, state)
    require(day_at(clock) == day)
    # Confirm the complete reservation from storage, including this writer's nonce.
    confirm_pending(store, run_id, {p: entries[run_id + ":" + p].copy()
                                    for p in requested}, clock)
    return requested


def reconcile(store, key, verify, clock=now_paris):
    """Trusted verifier returns a final, tax-inclusive amount for ALL attempts."""
    head, state = store.read()
    day = day_at(clock)
    totals(state["entries"], day)
    row = state["entries"][key]
    require(row["actual"] is None and row["day"] == day)
    actual = number(verify(key, dict(row)))
    if actual > row["maximum"]:
        state["frozen"] = True
        store.commit(head, state)
        raise Blocked("Tariff overrun: ledger frozen")
    require(day_at(clock) == day)
    row["actual"] = actual
    store.commit(head, state)
    _, confirmed = store.read()
    require(confirmed["entries"].get(key) == row)


def require_live_budget():
    # Deliberately no env override. No certified tariff, opening balance,
    # durable production store or provider receipt adapter is installed yet.
    raise Blocked("Studio paid calls disabled pending verified quotes and settlement")


def confirm_pending(store, run_id, expected, clock):
    _, state = store.read()
    day = day_at(clock)
    entries = state["entries"]
    require(all(v <= CAP for v in totals(entries, day).values()))
    for provider, row in expected.items():
        require(row["day"] == day and row["actual"] is None)
        require(entries.get(run_id + ":" + provider) == row)


def reserve_pair(store, run_id, quotes, clock=now_paris):
    """Both providers must be quoted before any write. No dispatch here."""
    require(type(quotes) in (tuple, list))
    plan = tuple(quotes)
    require(all(type(q) is Quote for q in plan))
    require({q.provider for q in plan} == set(PROVIDERS))
    return reserve(store, run_id, plan, clock)
