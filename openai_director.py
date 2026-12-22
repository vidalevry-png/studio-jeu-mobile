import base64
import os
import re
import subprocess
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

DESIGN_MODEL = os.environ.get("OPENAI_DESIGN_MODEL", "o3")
VISION_MODEL = os.environ.get("OPENAI_VISION_MODEL", "gpt-4o")
VISUAL_QA_PATH = "docs/visual_qa_report.md"


def _read_safe(path, max_chars=3000):
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()[-max_chars:]


def _extract_game_constants(index_html):
    """Extrait uniquement les constantes clés (couleurs, timings, seuils) sans envoyer tout le fichier."""
    lines = index_html.splitlines()
    hits = [
        line.strip()
        for line in lines
        if re.search(
            r"(const\s+[A-Z0-9_]+\s*=|getPushInterval|OVERDRIVE|PANIC|SURGE|LOCK|COLOR|PALETTE)",
            line,
        )
    ]
    return "\n".join(hits[:80])


def run_upstream_gd(instructions, index_html):
    """Passe AVANT Claude : transforme les instructions du Boss en spec chirurgicale."""
    constants = _extract_game_constants(index_html)
    last_visual_qa = _read_safe(VISUAL_QA_PATH, 2500)

    prompt = (
        f"## Instructions du Boss\n{instructions}\n\n"
        f"## Dernier audit visuel (screenshots mobile)\n{last_visual_qa or 'Aucun encore.'}\n\n"
        f"## Constantes actuelles du jeu\n{constants}\n\n"
        "Produis une **SPEC CHIRURGICALE** (max 25 lignes) que Claude Dev va implémenter dans `index.html` :\n"
        "1. Règles exactes et chiffrées (durées, seuils, interactions verrous/bonus/malus).\n"
        "2. Affordance Néo-Brutalisme (contraste, badges, feedback 1 seconde sans tuto).\n"
        "3. 3 cas limites à sécuriser (ex: gravité, nettoyage de textes, reprise après pub).\n"
        "Interdiction d'écrire du code HTML/JS. Sois sec, précis et actionnable."
    )

    try:
        resp = client.chat.completions.create(
            model=DESIGN_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Tu es Lead Game Designer & Équilibreur mobile senior (puzzle arcade 6x8, DA Néo-Brutalisme). "
                        "Tu rédiges des specs ultra-précises pour un développeur Phaser 3.60. Réponds en français."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        # Fallback automatique sur gpt-4o si le modèle de raisonnement n'est pas activé sur le compte
        print(f"Fallback DESIGN_MODEL ({DESIGN_MODEL} -> gpt-4o) : {e}")
        resp = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Tu es Lead Game Designer & Équilibreur mobile senior (puzzle arcade 6x8, DA Néo-Brutalisme). "
                        "Tu rédiges des specs ultra-précises pour un développeur Phaser 3.60. Réponds en français."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
        )
        return resp.choices[0].message.content.strip()


def _encode_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def run_visual_qa(cycle, now_str):
    """Passe APRÈS Claude : capture le jeu mobile avec Playwright et fait auditer les screenshots par OpenAI Vision."""
    subprocess.run(["python", "scripts/capture_game.py"], check=False)

    console_errors = _read_safe("docs/screenshots/console_errors.txt", 1500)
    content = [
        {
            "type": "text",
            "text": (
                f"Voici les captures mobile (390×844) du jeu SURGE (Cycle #{cycle}).\n"
                f"Erreurs console JS relevées :\n{console_errors}\n\n"
                "En tant que Directeur Artistique Néo-Brutaliste & UX Mobile, livre un audit court et sans langue de bois :\n"
                "1. **Note visuelle /10** + ce qui fait 'poussif' ou amateur.\n"
                "2. **Lisibilité 1 seconde** : grille, couleurs, verrous, compteurs, HUD (chevauchements ?).\n"
                "3. **Top 3 correctifs visuels/UX concrets** pour le cycle suivant (valeurs hex, tailles, contrastes).\n"
                "4. **Alertes runtime** si des erreurs JS console apparaissent."
            ),
        }
    ]

    for img_name in ("01_title.png", "02_gameplay.png"):
        img_path = os.path.join("docs/screenshots", img_name)
        if os.path.exists(img_path):
            content.append(
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{_encode_image(img_path)}",
                        "detail": "high",
                    },
                }
            )

    resp = client.chat.completions.create(
        model=VISION_MODEL,
        messages=[
            {
                "role": "system",
                "content": "Tu es Directeur Artistique Néo-Brutaliste & UX Mobile senior. Tu juges uniquement sur pièce (les images). Réponds en français.",
            },
            {"role": "user", "content": content},
        ],
        max_tokens=900,
    )
    report = resp.choices[0].message.content.strip()

    with open(VISUAL_QA_PATH, "w", encoding="utf-8") as f:
        f.write(f"# Audit Visuel & UX — Cycle #{cycle} ({now_str})\n\n{report}\n")

    return report
