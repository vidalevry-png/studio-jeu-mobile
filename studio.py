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

# ============================================================================
# CONFIGURATION DU STUDIO (modifiable ici ou via variables d'environnement)
# ============================================================================
MODE = os.environ.get("STUDIO_MODE", "dev").strip().lower()  # "dev" | "debate" | "launch"
QA_PUBLISH_MODE = os.environ.get("QA_PUBLISH_MODE", "test").strip().lower()  # "test" | "strict" | "candidate_only"
AUTO_FIX_PASS = os.environ.get("AUTO_FIX_PASS", "0") == "1"  # En mode "dev" : passe corrective auto si bug BLOQUANT

MAX_FIX_ATTEMPTS = 1    # Plafond coût API : max 1 correction par cycle

# Claude — Développeur principal
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-6")
CLAUDE_MAX_TOKENS = 32000
CLAUDE_THINKING_DEV = 0         # Zéro thinking en dev = 100 % du budget pour le code
CLAUDE_THINKING_FIX = 0         # Passe corrective ciblée : encore plus de marge
CLAUDE_THINKING_LAUNCH = 4000

# OpenAI — Auditeur QA (dev) / Growth & TikTok (launch)
# Vérifie dans ta console OpenAI (platform.openai.com) les slugs exacts actifs sur ton compte.
OPENAI_QA_MODEL = os.environ.get("OPENAI_QA_MODEL", "gpt-4o")
OPENAI_LAUNCH_MODEL = os.environ.get("OPENAI_LAUNCH_MODEL", "gpt-4o")
OPENAI_REASONING_EFFORT = os.environ.get("OPENAI_REASONING_EFFORT", "high")  # low | medium | high
OPENAI_MAX_TOKENS_QA = 6000
OPENAI_MAX_TOKENS_LAUNCH = 2500

# Fichiers
STATE_FILE = "docs/state.json"
INDEX_PATH = "index.html"
CANDIDATE_PATH = "docs/index_candidat.html"
QA_REPORT_PATH = "docs/qa_report.md"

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

SYSTEM_QA = f"""Tu es l'ingénieur QA senior et équilibreur de gameplay d'un studio de jeux mobiles (Phaser 3.60 / HTML5 / Canvas 2D).
Tu reçois le code source complet d'un prototype `index.html` fraîchement généré.

TON RÔLE : Traquer les bugs réels avec précision chirurgicale. Zéro blabla marketing, zéro référence à Candy Crush ou TikTok.

POINTS D'AUDIT PRIORITAIRES :
1. Validité API Phaser 3.60 (ex. `textures.addCanvas` vs `addRenderTexture`, pas de `yoyoDuration`, pas de tween `fillColor` sur Shape/Circle, `Set.size` vs `.length`).
2. Géométrie, textures et échelles :
   - Bug du double-scale (canvas généré à `size * 2` puis tweens utilisant `scaleX: 1` au lieu de `baseScale`).
   - Halos radiaux coupés par les bords du canvas (`rad * haloFactor > 0.5 * canvasSize`).
   - Vignette rouge invisible (rayon transparent dépassant `Math.hypot(W/2, H/2)`).
3. Cycle de vie & fuites : `setInterval`/`setTimeout` non nettoyés au `scene.restart()`, sprites orphelins dans `Map` (`nodeImages`) lors de `shiftRowsUp`, `applyGravity`, `resolveChain` ou `resumeAfterAd`, soft-lock possible sur `isAnimating` ou `hitstopTimer`.
4. Respect des invariants gameplay :
{INVARIANTS_JEU}
5. Équilibrage numérique : inspecte les constantes (`getPushInterval`, clustering, `COMBO_DURATION`, scoring) et propose des ajustements chiffrés concrets dans le champ `equilibrage` (jamais en `BLOQUANT` sauf Game Over instantané, division par zéro ou NaN).

CLASSEMENT :
- `bloquants` : crash, erreur JS/Phaser, soft-lock, Game Over instantané, absence de gravité, bug majeur d'échelle ou de rendu (orbes géants, vignette invisible, sprites orphelins), régression d'invariant, fuite de timer au restart.
- `mineurs` : micro-imperfection visuelle, lisibilité, propreté du code.

RÈGLE ANTI-FAUX POSITIF : ne cite JAMAIS un identifiant, une Map ou une fonction absente du code fourni (ex. n'invente pas `nodeImages` s'il n'existe pas). Si un point n'est pas prouvé ligne/fonction dans le HTML, classe-le en `mineurs` ou omets-le.

FORMAT DE SORTIE : UNIQUEMENT un objet JSON valide (sans texte avant ni après) respectant exactement cette structure :
{{
  "verdict": "OK" ou "A_CORRIGER",
  "bloquants": [
    {{"zone": "fonction ou section", "probleme": "description exacte", "correctif": "correction précise attendue"}}
  ],
  "mineurs": [
    {{"zone": "fonction ou section", "probleme": "description concise", "correctif": "suggestion"}}
  ],
  "equilibrage": [
    {{"parametre": "nom constante", "actuel": "valeur", "propose": "valeur chiffrée", "raison": "justification courte"}}
  ],
  "resume": "2 phrases max sur l'état du build."
}}"""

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
# EXTRACTION, VALIDATION SYNTAXIQUE & PARSING QA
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

def parse_qa_json(raw_text):
    cleaned = raw_text.strip()
    fence_match = re.search(r"```(?:json)?\s*(\{.*\})\s*```", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if fence_match:
        cleaned = fence_match.group(1)
    else:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            cleaned = cleaned[start:end + 1]

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        return {
            "verdict": "PARSE_ERROR",
            "bloquants": [{"zone": "rapport QA", "probleme": f"JSON invalide ({exc})", "correctif": "Vérifier la réponse brute ci-dessous."}],
            "mineurs": [],
            "equilibrage": [],
            "resume": "Le rapport QA n'a pas pu être parsé automatiquement.",
            "raw": raw_text[:3000],
        }

    bloquants = data.get("bloquants") or []
    mineurs = data.get("mineurs") or []
    equilibrage = data.get("equilibrage") or []
    resume = str(data.get("resume") or "").strip()
    verdict = "A_CORRIGER" if len(bloquants) > 0 else "OK"

    return {
        "verdict": verdict,
        "bloquants": bloquants,
        "mineurs": mineurs,
        "equilibrage": equilibrage,
        "resume": resume,
    }

def format_qa_markdown(qa, syntax_status, pass_label="Passe #1"):
    lines = [
        f"### Audit QA OpenAI — {pass_label}",
        f"- **Verdict QA :** `{qa['verdict']}`",
        f"- **Vérification syntaxe (`node --check`) :** {syntax_status}",
    ]
    if qa.get("resume"):
        lines.append(f"- **Résumé :** {qa['resume']}")

    lines.append("\n#### Bugs bloquants")
    if qa["bloquants"]:
        for i, b in enumerate(qa["bloquants"], start=1):
            lines.append(f"{i}. **`{b.get('zone', '?')}`** — {b.get('probleme', '')} *(Correctif : {b.get('correctif', '')})*")
    else:
        lines.append("- Aucun bug bloquant détecté.")

    lines.append("\n#### Points mineurs")
    if qa["mineurs"]:
        for i, m in enumerate(qa["mineurs"], start=1):
            lines.append(f"{i}. **`{m.get('zone', '?')}`** — {m.get('probleme', '')} *(Suggestion : {m.get('correctif', '')})*")
    else:
        lines.append("- Rien à signaler.")

    if qa["equilibrage"]:
        lines.append("\n#### Propositions d'équilibrage")
        lines.append("| Paramètre | Actuel | Proposé | Raison |")
        lines.append("|---|---|---|---|")
        for eq in qa["equilibrage"]:
            lines.append(
                f"| `{eq.get('parametre', '')}` | {eq.get('actuel', '')} | {eq.get('propose', '')} | {eq.get('raison', '')} |"
            )

    if qa.get("raw"):
        lines.append(f"\n#### Extrait brut QA\n```\n{qa['raw']}\n```")

    return "\n".join(lines)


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

def run_qa_audit(candidate_html, syntax_ok, syntax_msg, cycle_goal):
    prompt = (
        f"Objectif de ce cycle :\n{cycle_goal}\n\n"
        f"Résultat du contrôle syntaxique local : ok={syntax_ok} | {syntax_msg}\n\n"
        f"Code complet du candidat `index.html` à auditer :\n```html\n{candidate_html}\n```"
    )
    raw = ask_openai(
        prompt=prompt,
        system_prompt=SYSTEM_QA,
        model=OPENAI_QA_MODEL,
        max_output_tokens=OPENAI_MAX_TOKENS_QA,
        use_web_search=False,
        use_reasoning=True,
    )
    return parse_qa_json(raw)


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
# WORKFLOW MODE DEV : CLAUDE CODE -> NODE --CHECK -> OPENAI QA -> (FIX AUTO)
# ============================================================================
def run_dev_cycle(cycle, now_str, instructions):
    print(f"Cycle #{cycle} [MODE=dev, QA_PUBLISH_MODE={QA_PUBLISH_MODE}] : Claude code -> node --check -> OpenAI QA ({OPENAI_QA_MODEL})")
    current_html = read_file(INDEX_PATH)
    last_qa = read_file(QA_REPORT_PATH)[-2500:]

    dev_prompt = (
        f"DIRECTIVES IMPÉRATIVES DU BOSS (PRIORITÉ ABSOLUE SUR L'HISTORIQUE QA) — Cycle #{cycle} :\n"
        f"{instructions}\n\n"
        "Règle : applique ces instructions en direct. Ne réécris pas l'architecture si un symbole n'existe pas "
        "dans le code actuel.\n\n"
        + (f"Dernier rapport QA (référence secondaire, ne pas bloquer les directives Boss) :\n{last_qa}\n\n" if last_qa else "")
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

    qa_sections = []
    dev_summary = res_claude.split("```html")[0].strip()[:600]
    candidate_html = extract_html_block(res_claude)
    accepted = False
    syntax_ok = False
    qa = {"verdict": "SKIPPED", "bloquants": [], "mineurs": [], "equilibrage": [], "resume": ""}
    fix_count = 0

    if stop_reason == "max_tokens" or not candidate_html:
        syntax_msg = (
            f"ÉCHEC : sortie tronquée (`stop_reason={stop_reason}`) ou bloc ```html ... </html>``` introuvable."
        )
        qa_sections.append(f"### Passe #1\n- {syntax_msg}")
    else:
        while True:
            pass_num = fix_count + 1
            syntax_ok, syntax_msg = check_html_js_syntax(candidate_html)
            print(f"Passe #{pass_num} — syntaxe : {syntax_ok} ({syntax_msg})")

            if syntax_ok:
                qa = run_qa_audit(candidate_html, syntax_ok, syntax_msg, instructions)
                print(f"Passe #{pass_num} — verdict QA OpenAI : {qa['verdict']} ({len(qa['bloquants'])} bloquant(s))")
            else:
                qa = {
                    "verdict": "A_CORRIGER",
                    "bloquants": [{"zone": "syntaxe JS/HTML", "probleme": syntax_msg, "correctif": "Corriger l'erreur de syntaxe."}],
                    "mineurs": [],
                    "equilibrage": [],
                    "resume": "Audit OpenAI sauté car la syntaxe JS/HTML échoue.",
                }

            qa_sections.append(format_qa_markdown(qa, syntax_msg, pass_label=f"Passe #{pass_num}"))

            if syntax_ok and qa["verdict"] == "OK":
                accepted = True
                break

            if not AUTO_FIX_PASS or fix_count >= MAX_FIX_ATTEMPTS or qa["verdict"] == "PARSE_ERROR":
                break

            # Passe corrective ciblée par Claude
            fix_count += 1
            print(f"🔧 Déclenchement de la passe corrective #{fix_count} par Claude...")
            blockers_txt = "\n".join(
                f"- [{b.get('zone', '?')}] {b.get('probleme', '')} -> {b.get('correctif', '')}"
                for b in qa["bloquants"]
            )
            fix_prompt = (
                f"Voici les bugs BLOQUANTS détectés sur ton `index.html` :\n{blockers_txt}\n\n"
                "Corrige UNIQUEMENT ces problèmes (sans supprimer de fonctionnalités saines ni contredire les "
                "directives du Boss) et renvoie le fichier complet dans un seul bloc ```html <!DOCTYPE html> ... </html> ```.\n\n"
                f"```html\n{candidate_html}\n```"
            )
            res_fix, fix_stop = ask_claude(
                prompt=fix_prompt,
                system_prompt=SYSTEM_DEV,
                thinking_budget=CLAUDE_THINKING_FIX,
                use_web_search=False,
            )
            print(f"Passe corrective terminée (stop_reason={fix_stop})")
            fixed_html = extract_html_block(res_fix)
            if fix_stop == "max_tokens" or not fixed_html:
                qa_sections.append(
                    f"### Passe corrective #{fix_count}\n- ÉCHEC : sortie tronquée (`stop_reason={fix_stop}`) ou HTML introuvable."
                )
                break
            candidate_html = fixed_html
            dev_summary = res_fix.split("```html")[0].strip()[:600]

    # Décision d'écriture selon QA_PUBLISH_MODE
    can_publish = bool(candidate_html) and (
        (QA_PUBLISH_MODE == "strict" and accepted)
        or (QA_PUBLISH_MODE == "test" and syntax_ok)
    )

    if can_publish:
        write_file(INDEX_PATH, candidate_html)
        if os.path.exists(CANDIDATE_PATH):
            os.remove(CANDIDATE_PATH)
        if accepted:
            status_line = "✅ `index.html` mis à jour automatiquement (syntaxe OK + 0 bug bloquant OpenAI)."
        else:
            status_line = (
                f"⚠️ `index.html` mis à jour en MODE TEST (syntaxe OK, {len(qa['bloquants'])} remarque(s) QA ignorée(s))."
            )
    else:
        if candidate_html:
            write_file(CANDIDATE_PATH, candidate_html)
            status_line = (
                f"🛑 `index.html` conservé intact (mode={QA_PUBLISH_MODE}, syntaxe_ok={syntax_ok}). "
                f"Candidat sauvegardé dans `{CANDIDATE_PATH}`."
            )
        else:
            status_line = "🛑 `index.html` conservé intact (aucun bloc HTML complet exploitable)."

    print(status_line)

    qa_full_md = "\n\n---\n\n".join(qa_sections)
    write_file(
        QA_REPORT_PATH,
        f"# Rapport QA — Cycle #{cycle} ({now_str})\n\n{status_line}\n\n{qa_full_md}\n",
    )

    append_file(
        "docs/carnet_gamedesign.md",
        f"\n\n---\n## Cycle #{cycle} [DEV] ({now_str})\n{status_line}\n\n{dev_summary}\n",
    )
    append_file(
        "docs/carnet_business.md",
        f"\n\n---\n## Cycle #{cycle} [QA OpenAI — {OPENAI_QA_MODEL}] ({now_str})\n{qa_full_md}\n",
    )

    entree_journal = (
        f"\n\n---\n## Cycle #{cycle} [MODE=dev] ({now_str})\n\n"
        f"**Statut build :** {status_line}\n\n"
        f"### Résumé Claude (Dev)\n{dev_summary or '(aucun résumé)'}\n\n"
        f"{qa_full_md}\n"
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
            f"Dernier QA :\n{last_qa}\n\n"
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
