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
- Aplats de couleurs francs, bordures noires/sombres épaisses et nettes (3 px), ombres dures décalées (offset 4 px, zéro flou).
- INTERDIT : gradients mous, effets de glow flous génériques, look "jeu Flash/néon basique".
- Contraste irréprochable sur écran mobile 390×844 : grille, orbes, verrous, jauges de bonus et auto-bonus lisibles en 1 seconde sans tutoriel.
- Le HUD et le dock de bonus ne doivent jamais chevaucher ni écraser la grille 6×8.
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
    """Appelle l'API Responses avec raisonnement 'high' et cascade propre + traçabilité du modèle réel."""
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
                raise RuntimeError(f"Réponse vide (status={getattr(resp, 'status', '?')})")
            return text, model, fallbacks
        except Exception as e:
            msg = f"{model} indisponible ({type(e).__name__}: {str(e)[:120]})"
            print(f"⚠️ Fallback OpenAI : {msg}")
            fallbacks.append(msg)

    raise RuntimeError(f"Tous les modèles OpenAI ont échoué : {' | '.join(fallbacks)}")


def _extract_game_constants(index_html):
    lines = index_html.splitlines()
    hits = [
        line.strip()
        for line in lines
        if re.search(
            r"(const\s+[A-Z0-9_]+\s*=|getPushInterval|OVERDRIVE|PANIC|SURGE|LOCK|COLOR|PALETTE|BONUS|SECTOR)",
            line,
        )
    ]
    return "\n".join(hits[:90])


def run_upstream_gd(instructions, index_html):
    """Passe AVANT Claude : maintient docs/SYSTEM_DESIGN.md et produit la spec chirurgicale."""
    constants = _extract_game_constants(index_html)
    last_visual_qa = _read_safe(VISUAL_QA_PATH, 2500)
    current_design = _read_safe(SYSTEM_DESIGN_PATH, 3000)
    telemetry = _read_safe("docs/screenshots/telemetry.json", 800)

    prompt = (
        f"## Instructions du Boss\n{instructions}\n\n"
        f"{NEO_BRUTALISM_CHARTER}\n"
        f"## System Design persistant actuel (`docs/SYSTEM_DESIGN.md`)\n{current_design or 'Pas encore créé.'
