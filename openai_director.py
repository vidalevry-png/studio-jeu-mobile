import base64
import json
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
CONFIG_JSON_PATH = "docs/game_config.json"

NEO_BRUTALISM_CHARTER = """
CHARTE VISUELLE "ARCADE TACTILE / ENERGY-POP" (NON NÉGOCIABLE) :
- Surface jouable : fond ardoise-indigo profond (#0B1020 -> #121933) et plateau encaissé (#0E1426).
  INTERDIT de répéter des bordures épaisses blanches #F5F5F0 3px ou ombres dures sur les 48 tuiles.
- Tuiles : keycaps 3D glossy procéduraux (par défaut, visual.useExternalSprites=false, 0 requête 404)
  ou sprites assets/sprites/ uniquement si visual.useExternalSprites=true.
- Palette anti-daltoniens : C1 #FF4F6D (△), C2 #3B82FF (□), C3 #B8FF2E (◇), C4 #A855F7 (○).
- Lumière & nervosité : ZERO postFX.addGlow() sur les 48 nœuds, MAIS BlendModes.ADD réservé aux VFX d'action
  (arcs de chaîne, Vortex spirale 3 temps, éclairs Purge, vague Frein, laser Clean, ondes de choc).
- UI/HUD/Dock : compact, lisible en 1s sans tuto, zéro troncature sur 390x700 comme 390x844.
"""

CONFIG_SCHEMA_GUIDE = """
STRUCTURE JSON ATTENDUE POUR GAME_CONFIG_JSON (conserve ces clés racines) :
{
  "version": "v2.2",
  "palette": {
    "bg": "#0B1020", "panel": "#0E1426", "gridLine": "#1A2340",
    "stroke": "#F3F6FF", "shadowUi": "#00F0FF", "shadowAccent": "#B8FF2E",
    "ctaBg": "#FF2DAA", "ctaText": "#0B1020",
    "nodes": ["#FF4F6D", "#3B82FF", "#B8FF2E", "#A855F7"],
    "lockIntact": "#3B82FF", "lockFissured": "#FF9900",
    "bonusDouble": "#FFFFFF", "bonusVolt": "#00F0FF", "bonusShock": "#FF2DAA",
    "malusRush": "#FF0040", "malusFreeze": "#5CE1E6",
    "textPrimary": "#F3F6FF", "textSecondary": "#AAB7D8"
  },
  "visual": {
    "strokePx": 2, "shadowOffset": 0, "gridLinePx": 1,
    "dockCardHeightPx": 104, "hudFontPx": 28, "hudSubFontPx": 13,
    "zeroGlow": true, "useExternalSprites": false
  },
  "hud": {
    "title": "SURGE", "playLabel": "JOUER", "readyTag": "TAP",
    "overdriveLabel": "SURGE", "sectorPrefix": "SEC-"
  },
  "bonuses": {
    "active": {
      "purge": {"chargeType": "combo", "threshold": 3, "maxStacks": 3, "label": "PURGE", "sub": "COMBO"},
      "freeze": {"chargeType": "vortex", "threshold": 2, "maxStacks": 3, "slowFactor": 0.6, "durationMs": 5000, "label": "FREIN", "sub": "VORTEX"},
      "clean": {"chargeType": "locks", "threshold": 4, "unlockSector": 2, "maxStacks": 2, "pauseMs": 1000, "label": "CLEAN", "sub": "CRANS"}
    },
    "auto": {
      "doubleScoreMs": 6000, "voltMs": 5000, "shockLineClear": 1,
      "spawnChanceBase": 0.06, "spawnChanceMax": 0.14
    }
  },
  "malus": {
    "overchargeStartTicks": 5, "rushTempoMs": 4000, "rushSpeedMult": 1.75,
    "rushBanner": "SURTENSION 4s", "reshuffleAlertMs": 800,
    "reshuffleBanner": "TASSEMENT", "freezeTileEnabledSector": 4
  },
  "sectors": [
    {"id": 1, "code": "SEC-01", "minScore": 0, "maxScore": 800, "colors": 3, "pushIntervalBaseMs": 5600, "pushIntervalMinMs": 4800, "lockChance": 0, "overchargeChance": 0, "rushIntervalMs": 0, "reshuffleIntervalMs": 0, "freezeChance": 0, "banner": "SEC-01"},
    {"id": 2, "code": "SEC-02", "minScore": 800, "maxScore": 2000, "colors": 4, "pushIntervalBaseMs": 4900, "pushIntervalMinMs": 4200, "lockChance": 0.14, "overchargeChance": 0.10, "rushIntervalMs": 0, "reshuffleIntervalMs": 0, "freezeChance": 0, "banner": "SEC-02 : VERROUS"},
    {"id": 3, "code": "SEC-03", "minScore": 2000, "maxScore": 3500, "colors": 4, "pushIntervalBaseMs": 4300, "pushIntervalMinMs": 3700, "lockChance": 0.18, "overchargeChance": 0.14, "rushIntervalMs": 22000, "reshuffleIntervalMs": 0, "freezeChance": 0, "banner": "SEC-03 : SURTENSION"},
    {"id": 4, "code": "SEC-04", "minScore": 3500, "maxScore": 5000, "colors": 4, "pushIntervalBaseMs": 3800, "pushIntervalMinMs": 3300, "lockChance": 0.22, "overchargeChance": 0.16, "rushIntervalMs": 18000, "reshuffleIntervalMs": 26000, "freezeChance": 0.10, "banner": "SEC-04 : TASSEMENT"},
    {"id": 5, "code": "SEC-05+", "minScore": 5000, "maxScore": 999999, "colors": 4, "pushIntervalBaseMs": 3500, "pushIntervalMinMs": 3200, "lockChance": 0.24, "overchargeChance": 0.18, "rushIntervalMs": 15000, "reshuffleIntervalMs": 20000, "freezeChance": 0.14, "banner": "SEC-05+ : CHAOS"}
  ],
  "breathing": {"minVortexNodes": 5, "pushResetRatio": 0.45, "sectorChangeResetRatio": 0.6},
  "qa": {
    "qa1": {"score": 2000, "sector": 2, "purgeProgress": 2, "purgeStacks": 0, "freezeProgress": 0, "freezeStacks": 1, "cleanProgress": 0, "cleanStacks": 0, "autoBonus": "double"},
    "qaMalus": {"score": 3800, "sector": 4, "activeMalus": "rush", "banner": "SURTENSION 4s", "overchargeTicks": 1, "showFreezeTile": true}
  }
}
"""

EXCLUDED_TOKENS = (
    "audio", "realtime", "transcribe", "tts", "whisper", "dall-e",
    "image", "embedding", "moderation", "sora", "search", "davinci",
    "babbage", "omni", "codex", "instruct", "preview-2024", "nano",
    "healthcare"
)

DESIGN_PREFERENCE = [
    "gpt-6.3-astra", "gpt-5.6-terra", "gpt-5.6-sol", "gpt-5.6-luna",
    "gpt-5.5-pro", "gpt-5.5", "gpt-5.4-pro", "gpt-5.4",
    "gpt-5.2", "gpt-5.1", "o3-pro", "o3", "o4-mini",
    "gpt-5-mini", "gpt-4.1", "gpt-4o"
]

VISION_PREFERENCE = [
    "gpt-6.3-astra", "gpt-5.6-terra", "gpt-5.6-sol", "gpt-5.6-luna",
    "gpt-5.5-pro", "gpt-5.5", "gpt-5.4-pro", "gpt-5.4",
    "gpt-5.2", "gpt-5.1", "o4-mini", "o3",
    "gpt-5-mini", "gpt-4.1", "gpt-4o"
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
            and re.match(r"^(gpt-[56]|gpt-4\.1|gpt-4o|o[34])", mid.lower())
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

    for default_m in ("gpt-5.5", "gpt-5.2", "o4-mini", "gpt-4.1", "gpt-4o"):
        add(default_m)

    return ordered[:8], avail[:12]


def _read_safe(path, max_chars=4000):
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()[-max_chars:]


def _is_reasoning_model(model_name):
    m = model_name.strip().lower()
    return bool(re.match(r"^(o[134]|gpt-[56])", m)) and not m.startswith("o1-mini")


def _parse_json_object(raw_text):
    if not raw_text:
        return None
    cleaned = raw_text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", cleaned, flags=re.DOTALL)
    if fence:
        cleaned = fence.group(1)
    else:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end > start:
            cleaned = cleaned[start:end + 1]
    try:
        data = json.loads(cleaned)
        return data if isinstance(data, dict) else None
    except json.JSONDecodeError:
        return None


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
                details = getattr(resp, "incomplete_details", None)
                raise RuntimeError(f"Réponse vide (status={status}, details={details})")
            return text, model, fallbacks, top_avail
        except Exception as e:
            err_name = type(e).__name__
            err_msg = str(e)[:140]
            msg = f"{model} ({err_name}: {err_msg})"
            print(f"Fallback OpenAI : {msg}")
            fallbacks.append(msg)

    joined_fb = " | ".join(fallbacks)
    raise RuntimeError(f"Tous les modèles OpenAI ont échoué : {joined_fb}")


def _extract_game_constants(index_html):
    lines = index_html.splitlines()
    pattern = (
        r"(const\s+[A-Z0-9_]+\s*=|getPushInterval|SURGE_CONFIG|"
        r"OVERDRIVE|PANIC|LOCK|PALETTE|BONUS|SECTOR|MALUS|__SURGE_SCENE__)"
    )
    hits = [line.strip() for line in lines if re.search(pattern, line)]
    return "\n".join(hits[:100])


def run_upstream_gd(instructions, index_html, balance_only=False):
    constants = _extract_game_constants(index_html)
    last_visual_qa = _read_safe(VISUAL_QA_PATH, 2500) or "Aucun encore."
    current_design = _read_safe(SYSTEM_DESIGN_PATH, 3000) or "Pas encore créé."
    current_config = _read_safe(CONFIG_JSON_PATH, 4500) or "Pas encore créé."
    telemetry = _read_safe("docs/screenshots/telemetry.json", 800) or "Non disponible."

    if balance_only:
        output_contract = (
            "MODE BALANCE PUR (0 code Claude) : produis EXACTEMENT 2 BLOCS :\n\n"
            "=== GAME_CONFIG_JSON ===\n"
            "(Un objet JSON valide complet prêt à être injecté dans window.SURGE_CONFIG, "
            "sans commentaire ni virgule traînante. Garde toutes les clés existantes.)\n\n"
            "=== SYSTEM_DESIGN ===\n"
            "(Max 35 lignes : résumé chiffré des réglages modifiés et pourquoi.)"
        )
    else:
        output_contract = (
            "Produis EXACTEMENT 3 BLOCS séparés par ces balises :\n\n"
            "=== GAME_CONFIG_JSON ===\n"
            "(Un objet JSON valide complet prêt à être injecté dans window.SURGE_CONFIG, "
            "sans commentaire ni virgule traînante. N'ajoute PAS de nouvelles sections inutiles.)\n\n"
            "=== SYSTEM_DESIGN ===\n"
            "(Max 35 lignes : bible cohérente de l'économie — bonus actifs par jauges, "
            "auto-bonus sur la grille, malus visibles par secteur, respiration.)\n\n"
            "=== SPEC_CLAUDE ===\n"
            "(Max 8 points courts, 1 ligne chacun : UNIQUEMENT les changements JS demandés "
            "par le Boss. Interdiction d'ajouter des chantiers hors brief ou de répéter le JSON.)"
        )

    prompt = "\n\n".join([
        f"## Instructions du Boss\n{instructions}",
        NEO_BRUTALISM_CHARTER.strip(),
        CONFIG_SCHEMA_GUIDE.strip(),
        f"## Config JSON actuelle (docs/game_config.json)\n{current_config}",
        f"## System Design persistant (docs/SYSTEM_DESIGN.md)\n{current_design}",
        f"## Télémétrie mobile\n{telemetry}",
        f"## Dernier audit visuel\n{last_visual_qa}",
        f"## Extraits de constantes/repères JS actuels\n{constants}",
        output_contract,
    ])

    sys_msg = (
        "Tu es Principal System Designer & Équilibreur mobile (puzzle arcade 6x8, Arcade Tactile). "
        "Tu possèdes la data du jeu via GAME_CONFIG_JSON pour que le dev Claude dépense "
        "le minimum de tokens. Zéro règle cachée, cause->effet limpide en 1s. "
        "Sois sec et chiffré. Réponds en français."
    )

    raw, used_model, fallbacks, top_avail = _call_openai(
        env_model=DESIGN_MODEL_ENV,
        preference_list=DESIGN_PREFERENCE,
        instructions=sys_msg,
        user_input=prompt,
        max_output_tokens=16000,
    )

    cfg_match = re.search(
        r"===\s*GAME_CONFIG_JSON\s*===(.*?)(?====\s*SYSTEM_DESIGN\s*===|$)",
        raw,
        flags=re.DOTALL,
    )
    sd_match = re.search(
        r"===\s*SYSTEM_DESIGN\s*===(.*?)(?====\s*SPEC_CLAUDE\s*===|$)",
        raw,
        flags=re.DOTALL,
    )
    spec_match = re.search(r"===\s*SPEC_CLAUDE\s*===(.*)", raw, flags=re.DOTALL)

    parsed_config = _parse_json_object(cfg_match.group(1)) if cfg_match else None
    if parsed_config:
        with open(CONFIG_JSON_PATH, "w", encoding="utf-8") as f:
            json.dump(parsed_config, f, indent=2, ensure_ascii=False)
        config_status = "OK (docs/game_config.json mis à jour)"
    else:
        config_status = "ECHEC parse JSON (ancienne config conservée)"

    if sd_match:
        sd_body = sd_match.group(1).strip()
        with open(SYSTEM_DESIGN_PATH, "w", encoding="utf-8") as f:
            f.write(f"# SURGE — System Design & Économie (Modèle : {used_model})\n\n{sd_body}\n")

    spec_body = spec_match.group(1).strip() if spec_match else ""
    if not spec_body and not balance_only:
        spec_body = raw[:2500]

    effort_used = REASONING_EFFORT if _is_reasoning_model(used_model) else "standard"
    avail_preview = ", ".join(top_avail[:8]) if top_avail else "non listés"
    meta_lines = [
        f"*(Modèle GD exécuté : `{used_model}` | effort=`{effort_used}`)*",
        f"*(Config JSON : {config_status})*",
        f"*(Top modèles détectés : `{avail_preview}`)*",
    ]
    if fallbacks:
        fb_str = " ; ".join(fallbacks)
        meta_lines.append(f"*(Fallback : {fb_str})*")

    return {
        "meta": "\n".join(meta_lines),
        "spec": spec_body,
        "config": parsed_config,
        "config_status": config_status,
        "model": used_model,
    }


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
        ("03_action.png", "Gameplay EN ACTION (glissé de doigt)"),
        ("04_malus.png", "Gameplay MALUS ACTIF (mode ?qa=malus)"),
        ("05_short_390x700.png", "Gameplay viewport court 390x700 (?qa=1)"),
    ]
    present_labels = [
        label
        for fname, label in images_to_send
        if os.path.exists(os.path.join("docs/screenshots", fname))
    ]
    labels_str = ", ".join(present_labels)

    qa_prompt = "\n\n".join([
        f"Captures mobile (390x844 et 390x700) de SURGE — Cycle #{cycle}.",
        f"Images dans l'ordre : {labels_str}.",
        f"Télémétrie : {telemetry}",
        f"Erreurs console JS :\n{console_errors}",
        f"## System Design attendu\n{system_design}",
        NEO_BRUTALISM_CHARTER.strip(),
        (
            "BARÈME STRICT : 5/10 = proto amateur, 7/10 = propre mais pas prêt, "
            "8.5+/10 = prêt Play Store / TikTok.\n"
            "Vérifie d'abord si 02_gameplay.png montre bien la grille 6x8, si "
            "04_malus.png montre bien un malus actif et si 05_short_390x700.png "
            "reste lisible sans troncature du dock (sinon ALERTE BLOQUANTE).\n"
            "Livre un audit chirurgical :\n"
            "1. Note visuelle /10 + Note Compréhension Bonus & Malus sans tuto /10.\n"
            "2. Verdict Avant/Après (progrès et régressions vs cycle précédent).\n"
            "3. Audit Arcade Tactile & ergonomie pouce (relief, contraste à 48 px, palette daltoniens, dock, 390x700).\n"
            "4. Top 3 correctifs précis (précise si réglable via game_config.json ou code JS).\n"
            "5. Alertes runtime (console, has_surge_config, perf)."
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
        "Tu es Directeur Artistique Arcade Tactile & UX Mobile senior, exigeant et sans langue de bois. "
        "Tu juges uniquement sur pièce (captures fournies) et tu sépares ce qui se règle en JSON "
        "(game_config.json) de ce qui demande du code JS. Réponds en français."
    )

    report, used_model, fallbacks, _ = _call_openai(
        env_model=VISION_MODEL_ENV,
        preference_list=VISION_PREFERENCE,
        instructions=sys_msg,
        user_input=[{"role": "user", "content": content}],
        max_output_tokens=10000,
    )

    effort_used = REASONING_EFFORT if _is_reasoning_model(used_model) else "standard"
    meta = f"*(Modèle Vision exécuté : `{used_model}` | effort=`{effort_used}`)*"
    if fallbacks:
        fb_str = " ; ".join(fallbacks)
        meta += f"\n*(Fallback : {fb_str})*"

    full_report = f"{meta}\n\n{report}"

    with open(VISUAL_QA_PATH, "w", encoding="utf-8") as f:
        f.write(f"# Audit Visuel & UX — Cycle #{cycle} ({now_str})\n\n{full_report}\n")

    return full_report
