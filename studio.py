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
from openai_director import run_upstream_gd, run_visual_qa, _call_openai, DESIGN_MODEL_ENV, DESIGN_PREFERENCE

# ============================================================================
# CONFIGURATION DU STUDIO
# ============================================================================
MODE = os.environ.get("STUDIO_MODE", "dev").strip().lower()
QA_PUBLISH_MODE = os.environ.get("QA_PUBLISH_MODE", "test").strip().lower()

CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-opus-5-6")
CLAUDE_MAX_TOKENS = int(os.environ.get("CLAUDE_MAX_TOKENS", "64000"))
CLAUDE_THINKING_DEV = int(os.environ.get("CLAUDE_THINKING_DEV", "4000"))
CLAUDE_THINKING_LAUNCH = 4000

OPENAI_LAUNCH_MODEL = os.environ.get("OPENAI_LAUNCH_MODEL", "gpt-6.3-astra")
OPENAI_REASONING_EFFORT = os.environ.get("OPENAI_REASONING_EFFORT", "high")
OPENAI_MAX_TOKENS_LAUNCH = 4000

STATE_FILE = "docs/state.json"
INDEX_PATH = "index.html"
CANDIDATE_PATH = "docs/index_candidat.html"
CONFIG_JSON_PATH = "docs/game_config.json"
QA_REPORT_PATH = "docs/visual_qa_report.md"

CONFIG_BLOCK_RE = re.compile(
    r'<script\s+id=["\']surge-config["\'][^>]*>.*?</script>',
    flags=re.DOTALL | re.IGNORECASE,
)

os.makedirs("docs", exist_ok=True)
os.makedirs("rapports", exist_ok=True)

openai_client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
claude_client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


# ============================================================================
# UTILITAIRES FICHIERS, CONFIG & PATCHS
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


def read_json_safe(path):
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def append_file(path, content):
    existing = read_file(path)
    write_file(path, existing + content)


def strip_config_block_for_prompt(html_content):
    placeholder = "<!-- SURGE_CONFIG_PLACEHOLDER : ne pas cibler ni modifier -->"
    return CONFIG_BLOCK_RE.sub(placeholder, html_content, count=1)


def inject_surge_config(html_content, config_dict):
    if not config_dict or not html_content:
        return html_content
    raw_json = json.dumps(config_dict, indent=2, ensure_ascii=False)
    raw_json = raw_json.replace("</", "<\\/")
    tag = f'<script id="surge-config">\nwindow.SURGE_CONFIG = {raw_json};\n</script>'

    if CONFIG_BLOCK_RE.search(html_content):
        return CONFIG_BLOCK_RE.sub(lambda _: tag, html_content, count=1)

    first_script = re.search(r"<script\b", html_content, flags=re.IGNORECASE)
    if first_script:
        pos = first_script.start()
        return html_content[:pos] + tag + "\n" + html_content[pos:]

    head_end = re.search(r"</head>", html_content, flags=re.IGNORECASE)
    if head_end:
        pos = head_end.start()
        return html_content[:pos] + tag + "\n" + html_content[pos:]

    return tag + "\n" + html_content


def apply_search_replace_patches(base_html, claude_text):
    base_norm = base_html.replace("\r\n", "\n")
    text_norm = claude_text.replace("\r\n", "\n")
    blocks = re.findall(
        r"<<<SEARCH\n(.*?)\n===\n(.*?)>>>REPLACE",
        text_norm,
        flags=re.DOTALL,
    )
    if not blocks:
        return None, 0, "Aucun bloc patch détecté."

    working = base_norm
    applied = 0
    for idx, (search_raw, replace_raw) in enumerate(blocks, start=1):
        if not search_raw:
            return None, applied, f"Patch #{idx} vide."
        replace_block = replace_raw[:-1] if replace_raw.endswith("\n") else replace_raw
        count = working.count(search_raw)
        if count == 0:
            return None, applied, f"Patch #{idx} introuvable dans index.html."
        if count > 1:
            return None, applied, f"Patch #{idx} ambigu ({count} occurrences)."
        working = working.replace(search_raw, replace_block, 1)
        applied += 1

    return working, applied, f"{applied} patch(s) appliqué(s)."


# ============================================================================
# PROMPTS SYSTÈME
# ============================================================================
INVARIANTS_JEU = """
INVARIANTS GAMEPLAY À PRÉSERVER :
- Fichier unique `index.html` autonome (Phaser 3.60 via CDN, zéro asset externe).
- Grille 6x8, 4 lignes du haut vides (null) au démarrage, poussée par le bas.
- Connexions en 8 directions (diagonales autorisées) + retour arrière au glissé.
- Boucle fermée : Point-in-Polygon par ray-casting (py + 1e-9) + onde de choc.
- 3 couleurs au départ -> 4e couleur selon secteur/seuil dans window.SURGE_CONFIG.
- Gravité effective après chaque SNAP/Vortex (aucun nœud flottant).
- Near-miss conditionnel non punitif : un SNAP valide de 3+ nœuds rapporte toujours ses points.
- Halo/repère sur le nœud de départ quand une boucle est fermable.
- PANIC NODE + jauge combo 3s + audio Web Audio API + vibrations Android.
- Game Over en overlay dans GameScene avec vraie reprise (-3 lignes) après pub simulée 5s.
"""

SYSTEM_DEV = f"""Tu es le développeur principal Phaser 3.60 / JS / HTML5 du jeu mobile SURGE.
MODE DEV ÉCONOME EN TOKENS : pas de dissertation ni de marketing.

MODE DE SORTIE PRÉFÉRÉ (ECONOMIE DE TOKENS) :
1. Écris un résumé technique de 3 lignes maximum.
2. Si `index.html` existe et que moins de ~45 % du fichier change, renvoie UNIQUEMENT
   des blocs de patch exacts (jamais le fichier entier) avec ce format strict :
<<<SEARCH
lignes exactes existantes
===
nouvelles lignes
>>>REPLACE
   (Chaque bloc SEARCH doit être unique dans `index.html`.)
3. Si une refonte majeure touche la majorité du fichier (ou s'il n'existe pas encore),
   renvoie l'intégralité du fichier dans UN SEUL bloc ```html ... ``` de <!DOCTYPE html> à </html>.
4. NE MODIFIE ET NE CIBLE JAMAIS le bloc `<script id="surge-config">` : il est injecté
   automatiquement par `studio.py` depuis `docs/game_config.json`.
   Lis les valeurs depuis `window.SURGE_CONFIG` avec des fallbacks sûrs.
5. Respecte les règles Phaser 3.60 (addCanvas, pas addRenderTexture, pas de yoyoDuration,
   pas de tween fillColor sur Shape, pas de postFX.addGlow sur les 48 nœuds, pas de setInterval
   fuyant au restart, Set.size et non Set.length, isAnimating toujours relâché).
{INVARIANTS_JEU}
Réponds en français."""

SYSTEM_LAUNCH_BUSINESS = """
Tu es le Directeur Growth, Viralité TikTok et Monétisation d'un studio mobile Android.
Chiffres, hooks concrets et failles précises uniquement.
Arbitrages : Android vertical, budget zéro pub, Rewarded Ads + Sans pub.
Réponds en français."""

SYSTEM_LAUNCH_GD = """Tu es l'Agent Game Designer & Tech Lead d'un studio mobile indé.
Structure : 1. Recherches 2. Réponse 3. Proposition concrète 4. Questions (2-3 max).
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
        return False, "Initialisation `new Phaser.Game` introuvable."

    node_bin = shutil.which("node")
    if not node_bin:
        return True, "OK structure HTML (node absent)"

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
# APPELS API
# ============================================================================
def is_reasoning_model(model_name):
    m = model_name.strip().lower()
    return bool(re.match(r"^(o[134]|gpt-[56])", m)) and not m.startswith("o1-mini")


def ask_claude(prompt, system_prompt, thinking_budget=CLAUDE_THINKING_DEV, use_web_search=False):
    kwargs = {
        "model": CLAUDE_MODEL,
        "max_tokens": CLAUDE_MAX_TOKENS,
        "system": system_prompt,
        "messages": [{"role": "user", "content": prompt}],
    }
    if CLAUDE_MODEL.startswith("claude-opus-5-6"):
        kwargs["output_config"] = {"effort": os.environ.get("CLAUDE_EFFORT", "high")}
    elif thinking_budget and thinking_budget >= 1024:
        kwargs["thinking"] = {"type": "enabled", "budget_tokens": thinking_budget}

    if use_web_search:
        kwargs["tools"] = [{"type": "web_search_20250305", "name": "web_search", "max_uses": 3}]

    with claude_client.messages.stream(**kwargs) as stream:
        resp = stream.get_final_message()

    text_parts = [block.text for block in resp.content if block.type == "text"]
    u = getattr(resp, "usage", None)
    usage = {
        "input_tokens": getattr(u, "input_tokens", 0) if u else 0,
        "output_tokens": getattr(u, "output_tokens", 0) if u else 0,
    }
    return "\n".join(text_parts), resp.stop_reason, usage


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
    return resp.output_text


# ============================================================================
# EXPORT POWERPOINT (optionnel)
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
# WORKFLOW MODE BALANCE : 0 TOKEN CLAUDE (OPENAI CONFIG -> INJECT -> VISION)
# ============================================================================
def run_balance_cycle(cycle, now_str, instructions):
    print(f"Cycle #{cycle} [MODE=balance] : OpenAI config -> Injection -> Vision (0 token Claude)")
    current_html = read_file(INDEX_PATH)

    print("Passe 1/2 : OpenAI recalibre docs/game_config.json...")
    gd_res = run_upstream_gd(instructions, current_html, balance_only=True)
    active_config = gd_res["config"] or read_json_safe(CONFIG_JSON_PATH)

    syntax_ok = False
    syntax_msg = "Config JSON non valide ou index.html absent."
    visual_qa_report = ""

    if current_html and gd_res["config"]:
        updated_html = inject_surge_config(current_html, active_config)
        syntax_ok, syntax_msg = check_html_js_syntax(updated_html)
        if syntax_ok and QA_PUBLISH_MODE != "candidate_only":
            write_file(INDEX_PATH, updated_html)
            status_line = "✅ `index.html` recalibré (SURGE_CONFIG injecté, **0 token Claude**)."
            print("Passe 2/2 : Capture mobile Playwright + Audit Visuel OpenAI...")
            visual_qa_report = run_visual_qa(cycle, now_str)
        else:
            write_file(CANDIDATE_PATH, updated_html)
            status_line = f"🛑 `index.html` conservé (syntaxe_ok={syntax_ok})."
            visual_qa_report = f"Audit visuel sauté :\n```\n{syntax_msg}\n```"
    else:
        status_line = "🛑 Aucun changement injecté (`game_config.json` invalide ou HTML manquant)."
        visual_qa_report = "Audit visuel sauté."

    entree_journal = (
        f"\n\n---\n## Cycle #{cycle} [MODE=balance] ({now_str})\n\n"
        f"**Statut build :** {status_line}\n"
        f"**Syntaxe :** {syntax_msg}\n"
        f"**Tokens Claude :** 0 in / 0 out\n\n"
        f"### 1. Recalibrage OpenAI\n{gd_res['meta']}\n\n"
        f"### 2. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)\n{visual_qa_report}\n"
    )
    append_file("docs/JOURNAL_DEBATS.md", entree_journal)
    write_file(
        "docs/QUESTIONS_POUR_LE_BOSS.md",
        f"# Rapport Cycle #{cycle} [MODE=balance] ({now_str})\n{entree_journal}",
    )


# ============================================================================
# WORKFLOW MODE DEV : OPENAI CONFIG+SPEC -> CLAUDE PATCH/FULL -> INJECT -> VISION
# ============================================================================
def run_dev_cycle(cycle, now_str, instructions):
    print(f"Cycle #{cycle} [MODE=dev] : OpenAI Config+Spec -> Claude Patch -> Inject -> Vision")
    current_html = read_file(INDEX_PATH)

    print("Passe 1/3 : OpenAI génère game_config.json + SPEC_CLAUDE...")
    gd_res = run_upstream_gd(instructions, current_html, balance_only=False)
    active_config = gd_res["config"] or read_json_safe(CONFIG_JSON_PATH)
    config_preview = json.dumps(active_config, indent=2, ensure_ascii=False) if active_config else "{}"

    html_for_claude = strip_config_block_for_prompt(current_html) if current_html else ""

    print("Passe 2/3 : Claude Dev applique la spec (patch préféré)...")
    dev_prompt = "\n\n".join([
        f"DIRECTIVES DU BOSS — Cycle #{cycle} :\n{instructions}",
        f"SPEC TECHNIQUE OPEN AI (À APPLIQUER) :\n{gd_res['spec']}",
        f"CONFIGURATION `window.SURGE_CONFIG` (INJECTÉE AUTO, NE PAS ÉCRIRE) :\n```json\n{config_preview}\n```",
        (
            f"### CODE ACTUEL DE index.html :\n```html\n{html_for_claude}\n```"
            if html_for_claude
            else "Aucun `index.html` existant : crée la version complète."
        ),
    ])

    res_claude, stop_reason, usage = ask_claude(
        prompt=dev_prompt,
        system_prompt=SYSTEM_DEV,
        thinking_budget=CLAUDE_THINKING_DEV,
        use_web_search=False,
    )
    in_tok = usage["input_tokens"]
    out_tok = usage["output_tokens"]
    print(f"Claude terminé (stop_reason={stop_reason}, in={in_tok}, out={out_tok})")

    dev_summary = re.split(r"(<<<SEARCH|```html)", res_claude)[0].strip()[:600]

    candidate_html = None
    apply_mode = "aucun"
    patch_note = ""

    if current_html and "<<<SEARCH" in res_claude:
        patched, applied_count, patch_note = apply_search_replace_patches(current_html, res_claude)
        if patched is not None:
            candidate_html = patched
            apply_mode = f"patch ({applied_count} bloc(s))"

    if candidate_html is None:
        full_html = extract_html_block(res_claude)
        if full_html:
            candidate_html = full_html
            apply_mode = "full" + (f" [fallback après: {patch_note}]" if patch_note else "")

    syntax_ok = False
    syntax_msg = ""
    visual_qa_report = ""

    if stop_reason == "max_tokens" or not candidate_html:
        syntax_msg = f"ÉCHEC : stop_reason={stop_reason}, {patch_note or 'HTML introuvable'}."
        status_line = "🛑 `index.html` conservé intact."
    else:
        if active_config:
            candidate_html = inject_surge_config(candidate_html, active_config)

        syntax_ok, syntax_msg = check_html_js_syntax(candidate_html)
        print(f"Mode={apply_mode} | Syntaxe={syntax_ok} ({syntax_msg})")

        if syntax_ok and QA_PUBLISH_MODE != "candidate_only":
            write_file(INDEX_PATH, candidate_html)
            if os.path.exists(CANDIDATE_PATH):
                os.remove(CANDIDATE_PATH)
            status_line = f"✅ `index.html` mis à jour (`{apply_mode}`, syntaxe OK)."

            print("Passe 3/3 : Capture mobile Playwright + Audit Visuel OpenAI...")
            visual_qa_report = run_visual_qa(cycle, now_str)
        else:
            write_file(CANDIDATE_PATH, candidate_html)
            status_line = (
                f"🛑 `index.html` conservé (mode={QA_PUBLISH_MODE}, syntaxe_ok={syntax_ok}). "
                f"Candidat dans `{CANDIDATE_PATH}`."
            )
            visual_qa_report = f"Audit visuel sauté :\n```\n{syntax_msg}\n```"

    print(status_line)

    append_file(
        "docs/carnet_gamedesign.md",
        f"\n\n---\n## Cycle #{cycle} [DEV] ({now_str})\n{status_line}\n\n"
        f"{gd_res['meta']}\n\n### Spec\n{gd_res['spec']}\n\n### Claude ({apply_mode})\n{dev_summary}\n",
    )
    append_file(
        "docs/carnet_business.md",
        f"\n\n---\n## Cycle #{cycle} [VISUAL QA] ({now_str})\n{visual_qa_report}\n",
    )

    entree_journal = (
        f"\n\n---\n## Cycle #{cycle} [MODE=dev] ({now_str})\n\n"
        f"**Statut build :** {status_line}\n"
        f"**Syntaxe :** {syntax_msg}\n"
        f"**Claude tokens :** {in_tok} in / {out_tok} out | **Application :** `{apply_mode}`\n\n"
        f"### 1. Spec & Config Game Design (OpenAI)\n{gd_res['meta']}\n\n{gd_res['spec']}\n\n"
        f"### 2. Résumé Claude (Dev)\n{dev_summary or '(aucun résumé)'}\n\n"
        f"### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)\n{visual_qa_report}\n"
    )
    append_file("docs/JOURNAL_DEBATS.md", entree_journal)

    write_file(
        "docs/QUESTIONS_POUR_LE_BOSS.md",
        f"# Rapport Cycle #{cycle} [MODE=dev] ({now_str})\n\n"
        f"Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.\n"
        f"{entree_journal}",
    )


# ============================================================================
# WORKFLOW MODE LAUNCH
# ============================================================================
def run_launch_cycle(cycle, now_str, instructions):
    print(f"Cycle #{cycle} [MODE=launch] : Growth/TikTok ({OPENAI_LAUNCH_MODEL}) + GD")
    carnet_b = read_file("docs/carnet_business.md")[-3000:]
    carnet_gd = read_file("docs/carnet_gamedesign.md")[-3000:]
    journal = read_file("docs/JOURNAL_DEBATS.md")[-4000:]
    current_html = read_file(INDEX_PATH)

    html_hint = (
        f"\n\n(Info : index.html fait {len(current_html)} car. Ne modifie pas le code.)"
        if current_html else ""
    )

    res_business = ask_openai(
        prompt=(
            f"Instructions (PRIORITAIRES) :\n{instructions}\n\n"
            f"Notes GD :\n{carnet_gd}\n\nHistorique :\n{journal}\n\n"
            f"Cycle #{cycle} : livre plan TikTok, Play Store et monétisation."
        ),
        system_prompt=SYSTEM_LAUNCH_BUSINESS,
        model=OPENAI_LAUNCH_MODEL,
        max_output_tokens=OPENAI_MAX_TOKENS_LAUNCH,
        use_web_search=True,
        use_reasoning=True,
    )

    res_gd, _, _ = ask_claude(
        prompt=(
            f"Instructions :\n{instructions}\n\nBusiness :\n{carnet_b}\n\n"
            f"Message Business #{cycle} :\n{res_business}\n\nRéponds frontalement.{html_hint}"
        ),
        system_prompt=SYSTEM_LAUNCH_GD,
        thinking_budget=CLAUDE_THINKING_LAUNCH,
        use_web_search=True,
    )

    append_file("docs/carnet_business.md", f"\n\n---\n## Cycle #{cycle} [LAUNCH] ({now_str})\n{res_business}\n")
    append_file("docs/carnet_gamedesign.md", f"\n\n---\n## Cycle #{cycle} [LAUNCH] ({now_str})\n{res_gd}\n")

    entree_journal = (
        f"\n\n---\n## Cycle #{cycle} [MODE=launch] ({now_str})\n\n"
        f"### Agent Business\n{res_business}\n\n### Agent GD\n{res_gd}\n"
    )
    append_file("docs/JOURNAL_DEBATS.md", entree_journal)
    write_file("docs/QUESTIONS_POUR_LE_BOSS.md", f"# Rapport Cycle #{cycle} [MODE=launch]\n{entree_journal}")


# ============================================================================
# WORKFLOW MODE DEBATE
# ============================================================================
def _extract_mechanics_brief(index_html, max_chars=18000):
    """Extrait les repères de gameplay (fonctions, constantes, timers, règles) sans envoyer tout le CSS/rendu."""
    if not index_html:
        return "index.html introuvable."
    lines = index_html.splitlines()
    keywords = re.compile(
        r"(function\s+\w+\s*\(|"
        r"getPushInterval|pushRow|pushElapsed|spawn|lock|fissur|overcharge|"
        r"rush|tempo|reshuffle|tassement|freeze|gel|purge|clean|frein|"
        r"surge|overdrive|panic|vortex|loop|combo|sector|fourthColor|nearMiss|"
        r"doublePush|doubleScore|volt|shock|autoBonus|gravity|isAnimating|"
        r"trigger\w+|apply\w+|check\w+|handle\w+)",
        re.IGNORECASE,
    )
    selected = []
    included = set()
    for idx, line in enumerate(lines):
        if keywords.search(line):
            for j in range(max(0, idx), min(len(lines), idx + 3)):
                if j not in included:
                    included.add(j)
                    selected.append(f"L{j+1}: {lines[j][:180]}")
    out = "\n".join(selected)
    return out[:max_chars]


def run_debate_cycle(cycle, now_str, instructions):
    print(f"Cycle #{cycle} [MODE=debate] : Gros débat stratégique 3 rounds (OpenAI <-> Claude -> Arbitrage)")
    current_html = read_file(INDEX_PATH)
    html_for_claude = strip_config_block_for_prompt(current_html) if current_html else ""
    mechanics_brief = _extract_mechanics_brief(html_for_claude, max_chars=18000)

    current_config = read_file(CONFIG_JSON_PATH)[:7000] or "Absent."
    current_design = read_file("docs/SYSTEM_DESIGN.md")[:4500] or "Absent."
    last_qa = read_file(QA_REPORT_PATH)[-2500:] or "Absent."
    journal = read_file("docs/JOURNAL_DEBATS.md")[-3000:] or "Absent."
    telemetry = read_file("docs/screenshots/telemetry.json")[:800] or "N/A"

    debate_sys_a = (
        "Tu es Principal Systems Game Designer & Architecte Core-Loop "
        "(puzzle arcade compétitif mobile, Street-Pop / Cel-Shading, 6x8 à un pouce). "
        "Ta mission : transformer un jeu où le joueur SUBIT le hasard et les bonus en un jeu "
        "nerveux, logique, lisible, à haut plafond de maîtrise (hardcore skill ceiling) "
        "tout en restant compréhensible en 3s sans son sur TikTok. "
        "Zéro flatterie, zéro idée gadget, interdiction de réécrire index.html. Réponds en français."
    )
    debate_sys_b = (
        "Tu es Lead Game Designer Hardcore & Tech Lead Phaser 3.60. "
        "Tu as accès au VRAI code `index.html` : vérifie factuellement les mécaniques existantes, "
        "démolis sans pitié les propositions molles ou irréalistes de l'Agent A, "
        "repère ce qui rend le jeu passif ou injuste dans le code réel, "
        "et évalue l'effort technique précis. Interdiction de modifier index.html. Réponds en français."
    )
    debate_sys_arb = (
        "Tu es Directeur de Jeu & Arbitre Principal (orienté profondeur stratégique, rythme, "
        "rétention J7 et potentiel TikTok/revenus). Tu tranches froidement le débat entre A et B "
        "et tu livres un blueprint exécutable sans bloat, découpé en lots courts. Réponds en français."
    )

    context_a = "\n\n".join([
        f"## Brief du Boss — Cycle #{cycle}\n{instructions}",
        f"## Config actuelle (docs/game_config.json)\n{current_config}",
        f"## System Design actuel\n{current_design}",
        f"## Télémétrie QA\n{telemetry}",
        f"## Dernier audit visuel\n{last_qa}",
        f"## Extraits mécaniques du vrai index.html\n{mechanics_brief}",
        f"## Historique récent\n{journal}",
    ])

    print("Round 1/3 : OpenAI (diagnostic systèmes, agence & 3 architectures)...")
    res_a, model_a, fb_a, _ = _call_openai(
        env_model=DESIGN_MODEL_ENV,
        preference_list=DESIGN_PREFERENCE,
        instructions=debate_sys_a,
        user_input=context_a + "\n\nLivre ta position Round 1 structurée, chiffrée et sans langue de bois.",
        max_output_tokens=16000,
    )

    print("Round 2/3 : Claude (contre-attaque & fact-check contre le vrai index.html)...")
    claude_html_snippet = html_for_claude[:180000] if html_for_claude else "(index.html absent)"
    res_b, stop_b, usage_b = ask_claude(
        prompt="\n\n".join([
            f"## Brief du Boss — Cycle #{cycle}\n{instructions}",
            f"## Position A (OpenAI `{model_a}`)\n{res_a}",
            f"## Config JSON actuelle\n{current_config}",
            f"## Vrai code index.html (pour fact-check des mécaniques réelles)\n```html\n{claude_html_snippet}\n```",
            (
                "ROUND 2 — Réponds frontalement à A :\n"
                "1. Fact-check réel dans `index.html` : qu'est-ce qui fait VRAIMENT que le joueur subit aujourd'hui ?\n"
                "2. Ce que tu valides vs ce que tu rejettes (avec arguments durs) dans la proposition de A.\n"
                "3. Tes propres contre-propositions mécaniques (rythme, prévisibilité, combos intentionnels, contre-jeu malus).\n"
                "4. Contraintes techniques Phaser 3.60 / ergonomie 1 pouce / risque de complexité."
            ),
        ]),
        system_prompt=debate_sys_b,
        thinking_budget=max(CLAUDE_THINKING_LAUNCH, 8000),
        use_web_search=False,
    )
    in_tok = usage_b["input_tokens"]
    out_tok = usage_b["output_tokens"]
    print(f"Round 2 terminé (stop={stop_b}, in={in_tok}, out={out_tok})")

    print("Round 3/3 : OpenAI (arbitrage final & blueprint découpé en lots courts)...")
    res_arb, model_arb, fb_arb, _ = _call_openai(
        env_model=DESIGN_MODEL_ENV,
        preference_list=DESIGN_PREFERENCE,
        instructions=debate_sys_arb,
        user_input="\n\n".join([
            f"## Brief du Boss — Cycle #{cycle}\n{instructions}",
            f"## Round 1 (Position A — {model_a})\n{res_a}",
            f"## Round 2 (Critique & fact-check B — Claude)\n{res_b}",
            (
                "ROUND 3 — TRANCHE ET PRODUIS LE BLUEPRINT FINAL V3 :\n"
                "1. **Diagnostic racine validé** (5 puces max).\n"
                "2. **Les 3–5 piliers stratégiques retenus** (et explicitement ce que tu COUPES/SUPPRIMES pour éviter la surcharge).\n"
                "3. **Règles exactes & signaux visuels 1 seconde** (prochaines arrivées télégraphiées, "
                "déclenchement/routage des bonus sous contrôle joueur, contre-jeu sur chaque malus, boucle rythme tension/respiration).\n"
                "4. **Économie chiffrée indicative** (plages à mettre dans `game_config.json`).\n"
                "5. **Plan d'implémentation strict** : découpe en 1 passe `balance` (0 token Claude) + max 2–3 lots `dev` courts (<= 6 tâches chacun).\n"
                "6. **2–3 décisions à trancher par Nicolas** avant d'autoriser le code."
            ),
        ]),
        max_output_tokens=14000,
    )

    fb_note = ""
    if fb_a or fb_arb:
        fb_note = f"\n*(Fallbacks OpenAI : R1={fb_a} | R3={fb_arb})*"

    meta_header = (
        f"*(Round 1 : `{model_a}` | Round 2 : `{CLAUDE_MODEL}` [{in_tok} in / {out_tok} out] | "
        f"Round 3 : `{model_arb}`)*{fb_note}"
    )

    append_file("docs/carnet_business.md", f"\n\n---\n## Cycle #{cycle} [DEBATE-R1/R3] ({now_str})\n{meta_header}\n\n### Round 1\n{res_a}\n\n### Round 3 — Arbitrage\n{res_arb}\n")
    append_file("docs/carnet_gamedesign.md", f"\n\n---\n## Cycle #{cycle} [DEBATE-R2] ({now_str})\n### Round 2 (Claude)\n{res_b}\n")

    write_file(
        "docs/DEBATE_BLUEPRINT.md",
        f"# SURGE — Blueprint Stratégie & Rythme (Cycle #{cycle}, {now_str})\n\n{meta_header}\n\n{res_arb}\n",
    )

    entree_journal = (
        f"\n\n---\n## Cycle #{cycle} [MODE=debate] ({now_str})\n\n{meta_header}\n\n"
        f"### Round 1 — Diagnostic & Architectures (OpenAI)\n{res_a}\n\n"
        f"### Round 2 — Fact-check & Contre-attaque (Claude)\n{res_b}\n\n"
        f"### Round 3 — Arbitrage Final & Blueprint V3 (OpenAI)\n{res_arb}\n"
    )
    append_file("docs/JOURNAL_DEBATS.md", entree_journal)
    write_file(
        "docs/QUESTIONS_POUR_LE_BOSS.md",
        f"# Synthèse Débat Stratégie & Rythme — Cycle #{cycle} ({now_str})\n\n"
        f"{meta_header}\n\n"
        f"*(Blueprint complet aussi enregistré dans `docs/DEBATE_BLUEPRINT.md`. "
        f"Détail complet R1/R2/R3 dans `docs/JOURNAL_DEBATS.md`.)*\n\n"
        f"## Arbitrage Final (Round 3)\n{res_arb}\n",
    )


def main():
    state = load_state()
    cycle = state["cycle"] + 1
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    instructions = read_file("INSTRUCTIONS_BOSS.md")

    if MODE == "launch":
        run_launch_cycle(cycle, now_str, instructions)
    elif MODE == "debate":
        run_debate_cycle(cycle, now_str, instructions)
    elif MODE == "balance":
        run_balance_cycle(cycle, now_str, instructions)
    else:
        run_dev_cycle(cycle, now_str, instructions)

    state["cycle"] = cycle
    save_state(state)


if __name__ == "__main__":
    main()
