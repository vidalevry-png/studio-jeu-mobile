import base64
import os
import re
import subprocess
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

DESIGN_MODEL = os.environ.get("OPENAI_DESIGN_MODEL", "o3")
VISION_MODEL = os.environ.get("OPENAI_VISION_MODEL", "gpt-4o")
VISUAL_QA_PATH = "docs/visual_qa_report.md"

NEO_BRUTALISM_CHARTER = """
CHARTE NÉO-BRUTALISME MOBILE (NON NÉGOCIABLE) :
- Aplats de couleurs francs, bordures noires/sombres épaisses et nettes (2 à 4 px), ombres dures décalées (offset 3–5 px, zéro flou).
- INTERDIT : gradients mous, effets de glow flous génériques, look "jeu Flash/néon basique".
- Contraste irréprochable sur écran mobile 390×844 : grille, orbes, verrous et compteurs lisibles en 1 seconde sans tutoriel.
- Le HUD et le dock de bonus ne doivent jamais chevaucher ni écraser la grille 6×8.
"""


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
            r"(const\s+[A-Z0-9_]+\s*=|getPushInterval|OVERDRIVE|PANIC|SURGE|LOCK|COLOR|PALETTE|BONUS)",
            line,
        )
    ]
    return "\n".join(hits[:80])


def run_upstream_gd(instructions, index_html):
    """Passe AVANT Claude : transforme les instructions du Boss en spec chirurgicale."""
    constants = _extract_game_constants(index_html)
    last_visual_qa = _read_safe(VISUAL_QA_PATH, 2500)
    telemetry = _read_safe("docs/screenshots/telemetry.json", 800)

    prompt = (
        f"## Instructions du Boss\n{instructions}\n\n"
        f"{NEO_BRUTALISM_CHARTER}\n"
        f"## Télémétrie mobile du build précédent\n{telemetry or 'Non disponible.'}\n\n"
        f"## Dernier audit visuel (screenshots mobile)\n{last_visual_qa or 'Aucun encore.'}\n\n"
        f"## Constantes actuelles du jeu\n{constants}\n\n"
        "Produis une **SPEC CHIRURGICALE** (max 30 lignes) que Claude Dev va implémenter dans `index.html` :\n"
        "1. **Règles exactes et chiffrées** (durées, seuils, charges de bonus, interactions verrous/bonus/malus).\n"
        "2. **Affordance Néo-Brutaliste codable** (codes HEX exacts, épaisseurs de bordure, tailles de police, ombres décalées).\n"
        "3. **3 cas limites à sécuriser** (gravité, nettoyage HUD/textes, reset au restart/resumeAfterAd).\n"
        "Interdiction d'écrire du code HTML/JS. Sois sec, chiffré et directement exécutable."
    )

    sys_msg = (
        "Tu es Lead Game Designer & Équilibreur mobile senior (puzzle arcade 6x8, DA Néo-Brutalisme). "
        "Tu rédiges des specs ultra-précises et chiffrées pour un développeur Phaser 3.60. Réponds en français."
    )

    try:
        resp = client.chat.completions.create(
            model=DESIGN_MODEL,
            messages=[
                {"role": "system", "content": sys_msg},
                {"role": "user", "content": prompt},
            ],
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        print(f"Fallback DESIGN_MODEL ({DESIGN_MODEL} -> gpt-4o) : {e}")
        resp = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": sys_msg},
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
    telemetry = _read_safe("docs/screenshots/telemetry.json", 800)

    images_to_send = [
        ("01_title.png", "Écran Titre (Cycle actuel)"),
        ("02_gameplay_prev.png", "Gameplay (Cycle PRÉCÉDENT — pour comparatif Avant/Après)"),
        ("02_gameplay.png", "Gameplay (Cycle ACTUEL)"),
        ("03_action.png", "Gameplay EN ACTION (pendant un glissé de doigt)"),
    ]
    present_labels = [
        label for fname, label in images_to_send if os.path.exists(os.path.join("docs/screenshots", fname))
    ]

    content = [
        {
            "type": "text",
            "text": (
                f"Voici les captures mobile (390×844) du jeu SURGE — Cycle #{cycle}.\n"
                f"Images fournies dans l'ordre : {', '.join(present_labels)}.\n"
                f"Télémétrie : {telemetry or 'N/A'}\n"
                f"Erreurs console JS :\n{console_errors}\n\n"
                f"{NEO_BRUTALISM_CHARTER}\n"
                "BARÈME STRICT (pas de complaisance) : 5/10 = prototype amateur, 7/10 = propre mais pas encore prêt, 8.5+/10 = prêt Play Store / TikTok.\n"
                "Livre un audit sec et directement exploitable par le développeur :\n"
                "1. **Note visuelle /10** + **Verdict Avant/Après** (qu'est-ce qui a progressé ou régressé par rapport au cycle précédent ?).\n"
                "2. **Respect du Néo-Brutalisme & Lisibilité 1 seconde** : grille 6×8, contraste, verrous, HUD, dock de bonus (chevauchements ?).\n"
                "3. **Top 3 correctifs directement codables** (exige des valeurs concrètes : codes HEX, `fontSize`, `strokeThickness`, `shadowOffset`, marges en px — JAMAIS de conseils vagues ni de gradients mous).\n"
                "4. **Alertes runtime** (erreurs console ou FPS bas)."
            ),
        }
    ]

    for fname, _ in images_to_send:
        img_path = os.path.join("docs/screenshots", fname)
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
                "content": (
                    "Tu es Directeur Artistique Néo-Brutaliste & UX Mobile senior, exigeant et sans langue de bois. "
                    "Tu juges uniquement sur pièce (les captures fournies) et tu donnes des correctifs chiffrés. Réponds en français."
                ),
            },
            {"role": "user", "content": content},
        ],
        max_tokens=1200,
    )
    report = resp.choices[0].message.content.strip()

    with open(VISUAL_QA_PATH, "w", encoding="utf-8") as f:
        f.write(f"# Audit Visuel & UX — Cycle #{cycle} ({now_str})\n\n{report}\n")

    return report
