import os
import re
import json
import shutil
import tempfile
import subprocess
from datetime import datetime
from openai import OpenAI
import anthropic
from pptx import Presentation
from pptx.util import Pt
from openai_director import run_upstream_gd, run_visual_qa

# ============================================================================
# CONFIGURATION DU STUDIO (modifiable ici ou via variables d'environnement)
# ============================================================================
MODE = os.environ.get("STUDIO_MODE", "dev").strip().lower()  # "dev" | "debate" | "launch"
QA_PUBLISH_MODE = os.environ.get("QA_PUBLISH_MODE", "test").strip().lower()  # "test" | "strict" | "candidate_only"

# Claude — Développeur principal
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-6")
CLAUDE_MAX_TOKENS = int(os.environ.get("CLAUDE_MAX_TOKENS", "64000"))
CLAUDE_THINKING_DEV = 0         # Zéro thinking en dev = 100 % du budget pour le code
CLAUDE_THINKING_LAUNCH = 4000

# OpenAI — Debate / Launch (en dev, piloté par openai_director.py)
OPENAI_LAUNCH_MODEL = os.environ.get("OPENAI_LAUNCH_MODEL", "gpt-4o")
OPENAI_REASONING_EFFORT = os.environ.get("OPENAI_REASONING_EFFORT", "high")
OPENAI_MAX_TOKENS_LAUNCH = 2500

# Fichiers
STATE_FILE = "docs/state.json"
INDEX_PATH = "index.html"
CANDIDATE_PATH = "docs/index_candidat.html"
QA_REPORT_PATH = "docs/visual_qa_report.md"

os.makedirs("docs", exist_ok=True)
os.makedirs("rapports", exist_ok=True)

openai_client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
claude_client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


# ============================================================================
# UTILITAIRES FICHIERS & ÉTAT
# ============================================================================
def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"cycle": 0}


def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def read_file(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return ""


def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def append_file(path, content):
    existing = read_file(path)
    write_file(path, existing + content)


# ============================================================================
# PROMPTS SYSTÈME
# ============================================================================
INVARIANTS_JEU = """
INVARIANTS GAMEPLAY À PRÉSERVER (sauf ordre contraire explicite des Fondateurs) :
- Fichier unique `index.html` autonome (Phaser 3.60 via CDN, zéro asset externe).
- Grille 6x8, 4 lignes du haut vides (null) au démarrage, poussée par le bas.
- Connexions en 8 directions (diagonales autorisées) + retour arrière au glissé.
- Boucle fermée : détection Point-in-Polygon par ray-casting (py + 1e-9) + onde de choc si boucle trop serrée.
- 3 couleurs au départ -> 4e couleur à 1 500 pts + clustering intelligent (plafond 3 identiques consécutifs).
- Gravité effective après chaque SNAP/Vortex (aucun nœud flottant).
- Near-miss conditionnel non punitif : un SNAP valide de 3+ nœuds rapporte toujours ses points.
- Halo or pulsant sur le nœud de départ quand une boucle est fermable.
- PANIC NODE ★ (joker toutes couleurs) + jauge combo 3s + audio Web Audio API + vibrations Android.
- Game Over en overlay dans GameScene permettant une vraie reprise (-3 lignes nettoyées) après pub simulée 5s.
"""

SYSTEM_DEV = f"""Tu es le développeur principal Phaser 3.60 / JS / HTML5 d'un jeu mobile vertical Android (SURGE).
MODE DEV PUR : pas de dissertation, pas de section débat, pas de fiche marketing.

RÈGLES DE SORTIE STRICTES :
1. Écris un résumé technique de 3 lignes maximum.
2. Fournis ensuite l'intégralité du fichier `index.html` dans UN SEUL bloc ```html ... ``` allant de `<!DOCTYPE html>` à `</html>`.
3. Interdiction d'abréger des fonctions (`// ... reste inchangé`) ou d'omettre du code existant sain.
4. En cas de textures Canvas 2D générées à échelle double (`size * 2`), stocke toujours le `baseScale` réel (`displaySize / canvasSize`) : tous les tweens et animations de scale doivent multiplier par `baseScale`, jamais `1` ou `1.2` en dur.
5. Pas d'API invalide ou fragile (utilise `textures.addCanvas`, pas `addRenderTexture`, pas de `yoyoDuration`, pas de tween `fillColor` sur Shape, pas de `postFX.addGlow` sur 48 nœuds, pas de `setInterval` fuyant au restart, utilise `Set.size` et pas `Set.length`).
6. Tout verrou `isAnimating` doit impérativement être relâché dans un `onComplete` ou garde-fou temporel pour éviter tout blocage permanent.
{INVARIANTS_JEU}
Réponds en français."""

SYSTEM_LAUNCH_BUSINESS = """
Tu es le Directeur Growth, Viralité TikTok et Monétisation d'un studio de jeux mobiles Android.
Ton collègue est un Game Designer / Tech Lead.
RÈGLES STRICTES :
1. Interdiction des banalités ("la simplicité est clé", "comme Candy Crush"). Chiffres, hooks concrets et failles précises uniquement.
2. Respecte les arbitrages déjà tranchés par les Fondateurs (Android vertical, budget zéro pub, Rewarded Ads + Sans pub).
3. Livrables prêts à l'emploi : scripts TikTok seconde par seconde, fiche Google Play Store, wording exact des écrans/boutons et plan de test chiffré.
Réponds en français."""

SYSTEM_LAUNCH_GD = """Tu es l'Agent Game Designer & Tech Lead d'un mini-studio de jeux mobiles indés en phase de lancement.
Ton binôme gère la croissance TikTok et la monétisation.
Challenge ses propositions pour protéger le fun, la lisibilité immédiate et la faisabilité technique HTML5/Android.
Structure ta réponse en 4 sections claires :
1. Mes recherches & réflexions
2. Ma réponse à mon collègue
3. Ma proposition concrète
4. Mes questions pour les Fondateurs (2 à 3 questions précises)
Réponds en français."""


# ============================================================================
# EXTRACTION & VALIDATION SYNTAXIQUE
# ============================================================================
def extract_html_block(text):
    matches = re.findall(
        r"```html\s*(<!DOCTYPE html>.*?</html>)\s*```",
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if not matches:
        return None
    return max(matches, key=len).strip()


def check_html_js_syntax(html_content):
    lower = html_content.lower()
    if "<!doctype html" not in lower or "</html>" not in lower:
        return False, "Structure HTML incomplète (<!DOCTYPE html> ou </html> manquant)."

    scripts = [
        m.group(1)
        for m in re.finditer(
            r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>",
            html_content,
            flags=re.DOTALL | re.IGNORECASE,
        )
    ]
    if not scripts:
        return False, "Aucun bloc <script> inline trouvé."

    combined_js = "\n".join(scripts)
    if "new Phaser.Game" not in combined_js:
        return False, "Initialisation `new Phaser.Game` introuvable dans le script."

    node_bin = shutil.which("node")
    if not node_bin:
        return True, "OK structure HTML (node absent : vérification syntaxe JS ignorée)"

    for idx, js_code in enumerate(scripts, start=1):
        tmp_path = None
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tmp:
                tmp.write(js_code)
                tmp_path = tmp.name
            proc = subprocess.run(
                [node_bin, "--check", tmp_path],
                capture_output=True,
                text=True,
                timeout=15,
            )
            if proc.returncode != 0:
                err = (proc.stderr or proc.stdout).strip()
                return False, f"Erreur syntaxe JS (bloc <script> #{idx}) :\n{err}"
        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)

    return True, "OK (HTML + node --check)"


# ============================================================================
# APPELS API (CLAUDE & OPENAI)
# ============================================================================
def is_reasoning_model(model_name):
    m = model_name.strip().lower()
    return bool(re.match(r"^(o[134]|gpt-5)", m)) and not m.startswith("o1-mini")


def ask_claude(prompt, system_prompt, thinking_budget=CLAUDE_THINKING_DEV, use_web_search=False):
    kwargs = {
        "model": CLAUDE_MODEL,
        "max_tokens": CLAUDE_MAX_TOKENS,
        "system": system_prompt,
        "messages": [{"role": "user", "content": prompt}],
    }
    if thinking_budget and thinking_budget >= 1024:
        kwargs["thinking"] = {"type": "enabled", "budget_tokens": thinking_budget}

    if use_web_search:
        kwargs["tools"] = [{"type": "web_search_20250305", "name": "web_search", "max_uses": 3}]

    with claude_client.messages.stream(**kwargs) as stream:
        resp = stream.get_final_message()

    text_parts = [block.text for block in resp.content if block.type == "text"]
    return "\n".join(text_parts), resp.stop_reason


def ask_openai(prompt, system_prompt, model, max_output_tokens, use_web_search=False, use_reasoning=False):
    kwargs = {
        "model": model,
        "instructions": system_prompt,
        "input": prompt,
        "max_output_tokens": max_output_tokens,
    }
    if use_web_search:
        kwargs["tools"] = [{"type": "web_search"}]
    if use_reasoning and is_reasoning_model(model):
        kwargs["reasoning"] = {"effort": OPENAI_REASONING_EFFORT}

    resp = openai_client.responses.create(**kwargs)
    if getattr(resp, "status", None) == "incomplete":
        details = getattr(resp, "incomplete_details", None)
        print(f"⚠️ Réponse OpenAI incomplète ({model}) : {details}")
    return resp.output_text


# ============================================================================
# EXPORT POWERPOINT (conservé si tu souhaites le réactiver plus tard)
# ============================================================================
def generate_pptx(cycle, slides_data):
    prs = Presentation()
    date_str = datetime.now().strftime("%Y-%m-%d")

    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.shapes.title.text = f"Studio Jeu Mobile — Rapport Cycle #{cycle}"
    title_slide.placeholders[1].text = f"Date : {date_str} | Synthèse des 2 Agents IA"

    for slide_info in slides_data:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = slide_info.get("titre", "Point d'avancement")
        body = slide.placeholders[1].text_frame
        body.clear()
        for i, point in enumerate(slide_info.get("points", [])):
            p = body.paragraphs[0] if i == 0 else body.add_paragraph()
            p.text = point
            p.font.size = Pt(18)

    filename = f"rapports/rapport_cycle_{cycle:02d}_{date_str}.pptx"
    prs.save(filename)
    print(f"PowerPoint généré : {filename}")


# ============================================================================
# WORKFLOW MODE DEV : OPENAI GD -> CLAUDE CODE -> NODE --CHECK -> VISION QA
# ============================================================================
def run_dev_cycle(cycle, now_str, instructions):
    print(f"Cycle #{cycle} [MODE=dev] : OpenAI GD -> Claude Dev -> node --check -> OpenAI Vision QA")
    current_html = read_file(INDEX_PATH)

    # 1. OpenAI en amont : transforme les instructions Boss en spec chirurgicale
    print("🎯 Passe 1/3 : OpenAI Game Designer rédige la spec chirurgicale...")
    gd_spec = run_upstream_gd(instructions, current_html)

    # 2. Claude Dev : implémente la spec dans index.html
    print("💻 Passe 2/3 : Claude Dev code index.html...")
    dev_prompt = (
        f"DIRECTIVES IMPÉRATIVES DU BOSS — Cycle #{cycle} :\n{instructions}\n\n"
        f"SPEC CHIRURGICALE GAME DESIGN & DA (À APPLIQUER EXACTEMENT) :\n{gd_spec}\n\n"
        "Règle : applique ces instructions en direct sans casser les invariants. "
        "Supprime le code mort si besoin pour garder un fichier propre.\n\n"
        + (
            f"### CODE ACTUEL DE index.html (À FAIRE ÉVOLUER SANS RÉGRESSION) :\n```html\n{current_html}\n```"
            if current_html
            else "Aucun `index.html` existant : crée la version complète."
        )
    )

    res_claude, stop_reason = ask_claude(
        prompt=dev_prompt,
        system_prompt=SYSTEM_DEV,
        thinking_budget=CLAUDE_THINKING_DEV,
        use_web_search=False,
    )
    print(f"Claude terminé (stop_reason={stop_reason})")

    dev_summary = res_claude.split("```html")[0].strip()[:600]
    candidate_html = extract_html_block(res_claude)
    syntax_ok = False
    syntax_msg = ""
    visual_qa_report = ""

    if stop_reason == "max_tokens" or not candidate_html:
        syntax_msg = f"ÉCHEC : sortie tronquée (`stop_reason={stop_reason}`) ou bloc ```html ... </html>``` introuvable."
        status_line = "🛑 `index.html` conservé intact (aucun bloc HTML complet exploitable)."
    else:
        syntax_ok, syntax_msg = check_html_js_syntax(candidate_html)
        print(f"Vérification syntaxe : {syntax_ok} ({syntax_msg})")

        if syntax_ok and QA_PUBLISH_MODE != "candidate_only":
            write_file(INDEX_PATH, candidate_html)
            if os.path.exists(CANDIDATE_PATH):
                os.remove(CANDIDATE_PATH)
            status_line = "✅ `index.html` mis à jour automatiquement (syntaxe OK)."

            # 3. Playwright + OpenAI Vision QA sur le build fraîchement publié
            print("👁️ Passe 3/3 : Capture mobile Playwright + Audit Visuel OpenAI...")
            visual_qa_report = run_visual_qa(cycle, now_str)
        else:
            write_file(CANDIDATE_PATH, candidate_html)
            status_line = (
                f"🛑 `index.html` conservé intact (mode={QA_PUBLISH_MODE}, syntaxe_ok={syntax_ok}). "
                f"Candidat sauvegardé dans `{CANDIDATE_PATH}`."
            )
            visual_qa_report = f"Audit visuel sauté car la syntaxe a échoué :\n```\n{syntax_msg}\n```"

    print(status_line)

    append_file(
        "docs/carnet_gamedesign.md",
        f"\n\n---\n## Cycle #{cycle} [DEV] ({now_str})\n{status_line}\n\n### Spec GD (OpenAI)\n{gd_spec}\n\n### Résumé Claude\n{dev_summary}\n",
    )
    append_file(
        "docs/carnet_business.md",
        f"\n\n---\n## Cycle #{cycle} [VISUAL QA] ({now_str})\n{visual_qa_report}\n",
    )

    entree_journal = (
        f"\n\n---\n## Cycle #{cycle} [MODE=dev] ({now_str})\n\n"
        f"**Statut build :** {status_line}\n"
        f"**Syntaxe :** {syntax_msg}\n\n"
        f"### 1. Spec Game Design (OpenAI)\n{gd_spec}\n\n"
        f"### 2. Résumé Claude (Dev)\n{dev_summary or '(aucun résumé)'}\n\n"
        f"### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)\n{visual_qa_report}\n"
    )
    append_file("docs/JOURNAL_DEBATS.md", entree_journal)

    write_file(
        "docs/QUESTIONS_POUR_LE_BOSS.md",
        f"# Rapport Cycle #{cycle} [MODE=dev] ({now_str})\n\n"
        f"Copiez-collez ce fichier dans ChatGPT ou Gemini pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.\n"
        f"{entree_journal}",
    )


# ============================================================================
# WORKFLOW MODE LAUNCH : GROWTH / TIKTOK / PLAY STORE (OpenAI + Claude)
# ============================================================================
def run_launch_cycle(cycle, now_str, instructions):
    print(f"Cycle #{cycle} [MODE=launch] : Growth/TikTok ({OPENAI_LAUNCH_MODEL}) + Game Design")
    carnet_b = read_file("docs/carnet_business.md")[-3000:]
    carnet_gd = read_file("docs/carnet_gamedesign.md")[-3000:]
    journal = read_file("docs/JOURNAL_DEBATS.md")[-4000:]
    current_html = read_file(INDEX_PATH)

    html_hint = (
        f"\n\n(Info technique : le jeu actuel `index.html` fait {len(current_html)} caractères. "
        "Ne modifie pas le code en MODE=launch, concentre-toi sur le lancement, TikTok, Play Store et la monétisation.)"
        if current_html else ""
    )

    res_business = ask_openai(
        prompt=(
            f"Instructions des Fondateurs (PRIORITAIRES) :\n{instructions}\n\n"
            f"Dernières notes Game Design / QA :\n{carnet_gd}\n\n"
            f"Historique récent :\n{journal}\n\n"
            f"Cycle #{cycle} : Fais les recherches web nécessaires, challenge le Game Designer, "
            "et livre des éléments immédiatement utilisables pour le buzz TikTok, la fiche Play Store et la monétisation."
        ),
        system_prompt=SYSTEM_LAUNCH_BUSINESS,
        model=OPENAI_LAUNCH_MODEL,
        max_output_tokens=OPENAI_MAX_TOKENS_LAUNCH,
        use_web_search=True,
        use_reasoning=False,
    )

    res_gd, _ = ask_claude(
        prompt=(
            f"Instructions des Fondateurs (PRIORITAIRES) :\n{instructions}\n\n"
            f"Dernières notes Business :\n{carnet_b}\n\n"
            f"Dernier message Business (Cycle #{cycle}) :\n{res_business}\n\n"
            f"Cycle #{cycle} : Réponds frontalement à l'Agent Business pour préparer le lancement sans sacrifier le fun."
            f"{html_hint}"
        ),
        system_prompt=SYSTEM_LAUNCH_GD,
        thinking_budget=CLAUDE_THINKING_LAUNCH,
        use_web_search=True,
    )

    append_file("docs/carnet_business.md", f"\n\n---\n## Cycle #{cycle} [LAUNCH] ({now_str})\n{res_business}\n")
    append_file("docs/carnet_gamedesign.md", f"\n\n---\n## Cycle #{cycle} [LAUNCH] ({now_str})\n{res_gd}\n")

    entree_journal = (
        f"\n\n---\n## Cycle #{cycle} [MODE=launch] ({now_str})\n\n"
        f"### Agent Business & Viralité\n{res_business}\n\n"
        f"### Agent Game Designer & Tech Lead\n{res_gd}\n"
    )
    append_file("docs/JOURNAL_DEBATS.md", entree_journal)

    write_file(
        "docs/QUESTIONS_POUR_LE_BOSS.md",
        f"# Questions des Agents pour les Fondateurs — Cycle #{cycle} [MODE=launch] ({now_str})\n\n"
        f"Copiez-collez ce fichier dans ChatGPT ou Gemini pour préparer vos réponses à mettre dans `INSTRUCTIONS_BOSS.md`.\n"
        f"{entree_journal}",
    )


# ============================================================================
# WORKFLOW MODE DEBATE : ARBITRAGE DA / ARCHI / V2.0 (ZÉRO MODIF index.html)
# ============================================================================
def run_debate_cycle(cycle, now_str, instructions):
    print(f"Cycle #{cycle} [MODE=debate] : Débat OpenAI + Claude (sans toucher à index.html)")
    carnet_b = read_file("docs/carnet_business.md")[-3000:]
    carnet_gd = read_file("docs/carnet_gamedesign.md")[-3000:]
    journal = read_file("docs/JOURNAL_DEBATS.md")[-4000:]
    last_qa = read_file(QA_REPORT_PATH)[-2000:]

    debate_sys_a = (
        "Tu es Directeur Artistique & UX mobile senior (Néo-brutalisme, lisibilité 6x8, zéro tuto). "
        "Tu débats avec le Tech Lead/Game Designer pour trancher des décisions concrètes et chiffrées. "
        "Interdiction de modifier ou réécrire `index.html`. Réponds en français."
    )
    debate_sys_b = (
        "Tu es Game Designer & Tech Lead Phaser 3.60 (fichier unique `index.html`, 6x8, 8 directions, ray-casting). "
        "Tu challenges la DA pour protéger les FPS, la lisibilité des blockers et la non-régression. "
        "Interdiction de réécrire `index.html`. Réponds en français."
    )

    res_a = ask_openai(
        prompt=(
            f"Instructions du Boss (PRIORITAIRES) — Cycle #{cycle} :\n{instructions}\n\n"
            f"Dernier audit visuel :\n{last_qa}\n\n"
            f"Carnet GD récent :\n{carnet_gd}\n\n"
            f"Journal récent :\n{journal}\n\n"
            "Livre une prise de position structurée (décisions, règles visuelles, risques) pour préparer la V2.0."
        ),
        system_prompt=debate_sys_a,
        model=OPENAI_LAUNCH_MODEL,
        max_output_tokens=OPENAI_MAX_TOKENS_LAUNCH,
        use_web_search=False,
        use_reasoning=False,
    )

    res_b, _ = ask_claude(
        prompt=(
            f"Instructions du Boss (PRIORITAIRES) — Cycle #{cycle} :\n{instructions}\n\n"
            f"Carnet Business/QA récent :\n{carnet_b}\n\n"
            f"Position de ton binôme :\n{res_a}\n\n"
            "Réponds frontalement, tranche les arbitrages et propose le découpage exact en runs de dev "
            "(avec critères d'acceptation et garde-fous)."
        ),
        system_prompt=debate_sys_b,
        thinking_budget=CLAUDE_THINKING_LAUNCH,
        use_web_search=False,
    )

    append_file("docs/carnet_business.md", f"\n\n---\n## Cycle #{cycle} [DEBATE-A] ({now_str})\n{res_a}\n")
    append_file("docs/carnet_gamedesign.md", f"\n\n---\n## Cycle #{cycle} [DEBATE-B] ({now_str})\n{res_b}\n")

    entree_journal = (
        f"\n\n---\n## Cycle #{cycle} [MODE=debate] ({now_str})\n\n"
        f"### Position A (DA / UX)\n{res_a}\n\n"
        f"### Arbitrage B (GD / Tech Lead)\n{res_b}\n"
    )
    append_file("docs/JOURNAL_DEBATS.md", entree_journal)

    write_file(
        "docs/QUESTIONS_POUR_LE_BOSS.md",
        f"# Synthèse Débat — Cycle #{cycle} [MODE=debate] ({now_str})\n\n"
        f"Copiez-collez ce fichier pour valider le découpage avant de repasser en `MODE=dev`.\n"
        f"{entree_journal}",
    )


# ============================================================================
# POINT D'ENTRÉE
# ============================================================================
def main():
    state = load_state()
    cycle = state["cycle"] + 1
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    instructions = read_file("INSTRUCTIONS_BOSS.md")

    if MODE == "launch":
        run_launch_cycle(cycle, now_str, instructions)
    elif MODE == "debate":
        run_debate_cycle(cycle, now_str, instructions)
    else:
        run_dev_cycle(cycle, now_str, instructions)

    state["cycle"] = cycle
    save_state(state)


if __name__ == "__main__":
    main()
