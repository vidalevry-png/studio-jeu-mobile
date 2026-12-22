import base64
import os
import re
import subprocess
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

DESIGN_MODEL = os.environ.get("OPENAI_DESIGN_MODEL", "gpt-5").strip()
VISION_MODEL = os.environ.get("OPENAI_VISION_MODEL", "gpt-5").strip()
REASONING_EFFORT = os.environ.get("OPENAI_REASONING_EFFORT", "high").strip().lower()

VISUAL_QA_PATH = "docs/visual_qa_report.md"
SYSTEM_DESIGN_PATH = "docs/SYSTEM_DESIGN.md"

NEO_BRUTALISM_CHARTER = """
CHARTE NÉO-BRUTALISME MOBILE (NON NÉGOCIABLE) :
- Aplats francs, bordures noires nettes (3 px), ombres dures décalées (offset 4 px, zéro flou).
- INTERDIT : gradients mous, glow flous génériques, look "jeu Flash/néon basique".
- Contraste irréprochable sur mobile 390x844 : grille, orbes, verrous, jauges et auto-bonus lisibles en 1s sans tuto.
- Le HUD et le dock de bonus ne doivent jamais chevaucher ni écraser la grille 6x8.
"""


def _read_safe(path, max_chars=3500):
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()[-max_chars:]


def _is_reasoning_model(model_name):
    m = model_name.strip().lower()
    return bool(re.match(r"^(o[134]|gpt-5)", m)) and not m.startswith("o1-mini")


def _build_cascade(primary_model):
    seen = set()
    ordered = []
    for m in (primary_model, "gpt-5", "o3", "gpt-4o"):
        if m and m not in seen:
            seen.add(m)
            ordered.append(m)
    return ordered


def _call_openai_with_cascade(primary_model, instructions, user_input, max_output_tokens):
    fallbacks = []
    for model in _build_cascade(primary_model):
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
            return text, model, fallbacks
        except Exception as e:
            err_name = type(e).__name__
            err_msg = str(e)[:120]
            msg = f"{model} indisponible ({err_name}: {err_msg})"
            print(f"Fallback OpenAI : {msg}")
            fallbacks.append(msg)

    joined_fb = " | ".join(fallbacks)
    raise RuntimeError(f"Tous les modèles OpenAI ont échoué : {joined_fb}")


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
            "Tu dois produire EXACTEMENT 2 BLOCS séparés par les balises :\n\n"
            "=== SYSTEM_DESIGN ===\n"
            "(Max 40 lignes : bible chiffrée de l'économie du jeu — bonus actifs par jauges, "
            "auto-bonus sur la grille, courbe de difficulté S1..S5+, plancher getPushInterval, "
            "règles de respiration. Zéro règle cachée.)\n\n"
            "=== SPEC_CLAUDE ===\n"
            "(Max 35 lignes : spec chirurgicale exécutable par Claude Dev dans index.html :\n"
            "1. Règles exactes et formules chiffrées à coder sur ce cycle.\n"
            "2. Affordance Néo-Brutaliste codable : HEX, bordures px, shadowOffset, jauges et particules.\n"
            "3. Hook ?qa=1 si demandé et 3 cas limites : gravité, reset restart/resumeAfterAd, zéro fuite timer.\n"
            "Interdiction d'écrire du code HTML/JS.)"
        ),
    ])

    sys_msg = (
        "Tu es Principal System Designer & Équilibreur mobile (puzzle arcade 6x8, DA Néo-Brutalisme). "
        "Tu conçois des boucles cause->effet limpides en 1s sans tutoriel, mathématiquement équilibrées. "
        "Sois sec, chiffré, zéro blabla. Réponds en français."
    )

    raw, used_model, fallbacks = _call_openai_with_cascade(
        primary_model=DESIGN_MODEL,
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
    meta = f"*(Modèle GD exécuté : `{used_model}` | effort=`{effort_used}`)*"
    if fallbacks:
        fb_str = " ; ".join(fallbacks)
        meta += f"\n*(Fallback : {fb_str})*"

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
        ("02_gameplay.png", "Gameplay (Cycle ACTUEL — état ?qa=1 si actif)"),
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
            "Livre un audit chirurgical :\n"
            "1. Note visuelle /10 + Note Compréhension sans tutoriel /10 "
            "(jauges de bonus, auto-bonus sur la grille, état des verrous).\n"
            "2. Verdict Avant/Après : progrès réels et régressions vs cycle précédent.\n"
            "3. Audit Néo-Brutalisme & Ergonomie pouce : bordures 3px, ombres 4px, contraste, chevauchement.\n"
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
        "Tu juges uniquement sur pièce (les captures fournies) et tu livres des correctifs chiffrés. Réponds en français."
    )

    report, used_model, fallbacks = _call_openai_with_cascade(
        primary_model=VISION_MODEL,
        instructions=sys_msg,
        user_input=[{"role": "user", "content": content}],
        max_output_tokens=6000,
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
