import base64
import os
import re
import subprocess
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

DESIGN_MODEL_ENV = os.environ.get("OPENAI_DESIGN_MODEL", "auto").strip()
VISION_MODEL_ENV = os.environ.get("OPENAI_VISION_MODEL", "auto").strip()
REASONING_EFFORT = os.environ.get("OPENAI_REASONING_EFFORT", "high").strip().lower()

VISUAL_QA_PATH = "docs/visual_qa_report.md"
SYSTEM_DESIGN_PATH = "docs/SYSTEM_DESIGN.md"

NEO_BRUTALISM_CHARTER = """
CHARTE NÉO-BRUTALISME MOBILE SUR FOND SOMBRE (NON NÉGOCIABLE) :
- Aplats francs, bordures nettes (3 px) et ombres dures décalées (4 px, zéro flou).
- PIÈGE FOND SOMBRE : une bordure/ombre noire est invisible sur fond noir. Sur fond #0E0E12,
  utiliser soit des bordures claires contrastées (#F5F5F0) / ombres dures colorées (lime/cyan/blanc),
  soit une carte/cadre de grille clair ou contrasté pour que l'esthétique Néo-Brutaliste claque.
- INTERDIT : gradients mous, anneaux/glow flous génériques, look "jeu Flash/néon basique".
- Lisibilité 1 seconde sur mobile 390x844 : grille 6x8, verrous, jauges de bonus et auto-bonus.
"""

EXCLUDED_TOKENS = (
    "audio", "realtime", "transcribe", "tts", "whisper", "dall-e",
    "image", "embedding", "moderation", "sora", "search", "davinci",
    "babbage", "omni", "codex", "instruct", "preview-2024", "nano"
)

DESIGN_PREFERENCE = [
    "gpt-5.4", "gpt-5.3", "gpt-5.2", "gpt-5.1",
    "o3-pro", "o3", "o4-mini", "gpt-5-mini", "gpt-4.1", "gpt-4o"
]

VISION_PREFERENCE = [
    "gpt-5.4", "gpt-5.3", "gpt-5.2", "gpt-5.1",
    "o4-mini", "o3", "gpt-4.1", "gpt-5-mini", "gpt-4o"
]

_CACHED_MODELS = None


def _list_available_models():
    global _CACHED_MODELS
    if _CACHED_MODELS is not None:
        return _CACHED_MODELS
    try:
        ids = [m.id for m in client.models.list().data]
        clean = [
            mid for mid in ids
            if not any(tok in mid.lower() for tok in EXCLUDED_TOKENS)
            and re.match(r"^(gpt-5|gpt-4\.1|gpt-4o|o[34])", mid.lower())
        ]
        _CACHED_MODELS = sorted(set(clean), reverse=True)
    except Exception as e:
        print(f"Impossible de lister les modèles OpenAI : {e}")
        _CACHED_MODELS = []
    return _CACHED_MODELS


def _pick_cascade(env_value, preference_list):
    avail = _list_available_models()
    ordered = []
    seen = set()

    def add(m):
        if m and m not in seen:
            seen.add(m)
            ordered.append(m)

    if env_value and env_value.lower() != "auto":
        if not avail or env_value in avail:
            add(env_value)

    for pref in preference_list:
        if pref in avail:
            add(pref)
        else:
            matches = [m for m in avail if m.startswith(pref + "-")]
            if matches:
                add(matches[0])

    # Fallback final si models.list() était vide
    for default_m in ("gpt-5.2", "gpt-5.1", "o4-mini", "gpt-4.1", "gpt-4o"):
        add(default_m)

    return ordered[:6], avail[:12]


def _read_safe(path, max_chars=3500):
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()[-max_chars:]


def _is_reasoning_model(model_name):
    m = model_name.strip().lower()
    return bool(re.match(r"^(o[134]|gpt-5)", m)) and not m.startswith("o1-mini")


def _call_openai(env_model, preference_list, instructions, user_input, max_output_tokens):
    cascade, top_avail = _pick_cascade(env_model, preference_list)
    fallbacks = []

    for model in cascade:
        kwargs = {
            "model": model,
            "instructions": instructions,
            "input": user_input,
            "max_output_tokens": max_output_tokens,
        }
        if _is_reasoning_model(model):
            kwargs["reasoning"] = {"effort": REASONING_EFFORT}

        try:
            resp = client.responses.create(**kwargs)
            text = (getattr(resp, "output_text", None) or "").strip()
            if not text:
                status = getattr(resp, "status", "?")
                raise RuntimeError(f"Réponse vide (status={status})")
            return text, model, fallbacks, top_avail
        except Exception as e:
            err_name = type(e).__name__
            err_msg = str(e)[:120]
            msg = f"{model} ({err_name}: {err_msg})"
            print(f"Fallback OpenAI : {msg}")
            fallbacks.append(msg)

    raise RuntimeError("Tous les modèles OpenAI ont échoué : " + " | ".join(fallbacks))


def _extract_game_constants(index_html):
    lines = index_html.splitlines()
    pattern = (
        r"(const\s+[A-Z0-9_]+\s*=|getPushInterval|OVERDRIVE|"
        r"PANIC|SURGE|LOCK|COLOR|PALETTE|BONUS|SECTOR)"
    )
    hits = [line.strip() for line in lines if re.search(pattern, line)]
    return "\n".join(hits[:90])


def run_upstream_gd(instructions, index_html):
    constants = _extract_game_constants(index_html)
    last_visual_qa = _read_safe(VISUAL_QA_PATH, 2500) or "Aucun encore."
    current_design = _read_safe(SYSTEM_DESIGN_PATH, 3000) or "Pas encore créé."
    telemetry = _read_safe("docs/screenshots/telemetry.json", 800) or "Non disponible."

    prompt = "\n\n".join([
        f"## Instructions du Boss\n{instructions}",
        NEO_BRUTALISM_CHARTER.strip(),
        f"## System Design persistant (docs/SYSTEM_DESIGN.md)\n{current_design}",
        f"## Télémétrie mobile du build précédent\n{telemetry}",
        f"## Dernier audit visuel (screenshots mobile)\n{last_visual_qa}",
        f"## Constantes extraites du code actuel\n{constants}",
        (
            "Tu dois produire EXACTEMENT 2 BLOCS séparés par ces balises :\n\n"
            "=== SYSTEM_DESIGN ===\n"
            "(Max 40 lignes : bible chiffrée de l'économie du jeu — bonus actifs par jauges, "
            "auto-bonus sur la grille, courbe de difficulté S1..S5+, plancher getPushInterval, "
            "règles de respiration. Zéro règle cachée.)\n\n"
            "=== SPEC_CLAUDE ===\n"
            "(Max 35 lignes : spec chirurgicale exécutable par Claude Dev dans index.html :\n"
            "1. Règles exactes et formules chiffrées à coder sur ce cycle.\n"
            "2. Affordance Néo-Brutaliste codable : HEX, bordures visibles sur fond sombre, shadowOffset, jauges.\n"
            "3. Hook ?qa=1 (auto-start GameScene + window.__SURGE_SCENE__) et 3 cas limites à sécuriser.\n"
            "Interdiction d'écrire du code HTML/JS.)"
        ),
    ])

    sys_msg = (
        "Tu es Principal System Designer & Équilibreur mobile (puzzle arcade 6x8, DA Néo-Brutalisme). "
        "Tu conçois des boucles cause->effet limpides en 1s sans tutoriel, mathématiquement équilibrées. "
        "Sois sec, chiffré, zéro blabla. Réponds en français."
    )

    raw, used_model, fallbacks, top_avail = _call_openai(
        env_model=DESIGN_MODEL_ENV,
        preference_list=DESIGN_PREFERENCE,
        instructions=sys_msg,
        user_input=prompt,
        max_output_tokens=8000,
    )

    sd_match = re.search(
        r"===\s*SYSTEM_DESIGN\s*===(.*?)===\s*SPEC_CLAUDE\s*===",
        raw,
        flags=re.DOTALL,
    )
    spec_match = re.search(r"===\s*SPEC_CLAUDE\s*===(.*)", raw, flags=re.DOTALL)

    if sd_match:
        sd_body = sd_match.group(1).strip()
        with open(SYSTEM_DESIGN_PATH, "w", encoding="utf-8") as f:
            f.write(f"# SURGE — System Design & Économie (Modèle : {used_model})\n\n{sd_body}\n")

    spec_body = spec_match.group(1).strip() if spec_match else raw
    effort_used = REASONING_EFFORT if _is_reasoning_model(used_model) else "standard"
    avail_preview = ", ".join(top_avail[:8]) if top_avail else "non listés"
    meta = (
        f"*(Modèle GD exécuté : `{used_model}` | effort=`{effort_used}`)*\n"
        f"*(Top modèles détectés sur la clé : `{avail_preview}`)*"
    )
    if fallbacks:
        meta += "\n*(Fallback : " + " ; ".join(fallbacks) + ")*"

    return f"{meta}\n\n{spec_body}"


def _encode_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def run_visual_qa(cycle, now_str):
    subprocess.run(["python", "scripts/capture_game.py"], check=False)

    console_errors = _read_safe("docs/screenshots/console_errors.txt", 1500)
    telemetry = _read_safe("docs/screenshots/telemetry.json", 800) or "N/A"
    system_design = _read_safe(SYSTEM_DESIGN_PATH, 2000) or "N/A"

    images_to_send = [
        ("01_title.png", "Écran Titre (Cycle actuel)"),
        ("02_gameplay_prev.png", "Gameplay (Cycle PRÉCÉDENT — Avant/Après)"),
        ("02_gameplay.png", "Gameplay (Cycle ACTUEL en mode ?qa=1)"),
        ("03_action.png", "Gameplay EN ACTION (pendant un glissé de doigt)"),
    ]
    present_labels = [
        label
        for fname, label in images_to_send
        if os.path.exists(os.path.join("docs/screenshots", fname))
    ]
    labels_str = ", ".join(present_labels)

    qa_prompt = "\n\n".join([
        f"Captures mobile (390x844) de SURGE — Cycle #{cycle}.",
        f"Images dans l'ordre : {labels_str}.",
        f"Télémétrie : {telemetry}",
        f"Erreurs console JS :\n{console_errors}",
        f"## System Design attendu\n{system_design}",
        NEO_BRUTALISM_CHARTER.strip(),
        (
            "BARÈME STRICT (zéro complaisance) : 5/10 = prototype amateur, "
            "7/10 = propre mais pas prêt, 8.5+/10 = prêt Play Store / TikTok.\n"
            "IMPORTANT : vérifie d'abord si 02_gameplay.png montre bien la GRILLE DE JEU 6x8 "
            "(si elle montre encore l'écran titre, signale-le en ALERTE BLOQUANTE).\n"
            "Livre un audit chirurgical :\n"
            "1. Note visuelle /10 + Note Compréhension sans tutoriel /10 "
            "(jauges de bonus dans le dock, auto-bonus sur la grille, verrous intact/fissuré, HUD secteur).\n"
            "2. Verdict Avant/Après : progrès réels et régressions vs cycle précédent.\n"
            "3. Audit Néo-Brutalisme & Ergonomie pouce : visibilité réelle des bordures/ombres sur fond sombre, "
            "contraste, chevauchement HUD/dock/grille.\n"
            "4. Top 3 correctifs directement codables (HEX, fontSize, strokeThickness, shadowOffset, marges px).\n"
            "5. Alertes runtime (erreurs console ou FPS < 45)."
        ),
    ])

    content = [{"type": "input_text", "text": qa_prompt}]

    for fname, _ in images_to_send:
        img_path = os.path.join("docs/screenshots", fname)
        if os.path.exists(img_path):
            b64 = _encode_image(img_path)
            content.append({
                "type": "input_image",
                "image_url": f"data:image/png;base64,{b64}",
                "detail": "high",
            })

    sys_msg = (
        "Tu es Directeur Artistique Néo-Brutaliste & UX Mobile senior, exigeant et sans langue de bois. "
        "Tu juges uniquement sur pièce (les screenshots fournis) et tu livres des correctifs chiffrés. Réponds en français."
    )

    report, used_model, fallbacks, _ = _call_openai(
        env_model=VISION_MODEL_ENV,
        preference_list=VISION_PREFERENCE,
        instructions=sys_msg,
        user_input=[{"role": "user", "content": content}],
        max_output_tokens=6000,
    )

    effort_used = REASONING_EFFORT if _is_reasoning_model(used_model) else "standard"
    meta = f"*(Modèle Vision exécuté : `{used_model}` | effort=`{effort_used}`)*"
    if fallbacks:
        meta += "\n*(Fallback : " + " ; ".join(fallbacks) + ")*"

    full_report = f"{meta}\n\n{report}"

    with open(VISUAL_QA_PATH, "w", encoding="utf-8") as f:
        f.write(f"# Audit Visuel & UX — Cycle #{cycle} ({now_str})\n\n{full_report}\n")

    return full_report
