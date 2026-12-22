import os
import json
from datetime import datetime
from openai import OpenAI
import anthropic
from pptx import Presentation
from pptx.util import Pt

openai_client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
claude_client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

os.makedirs("docs", exist_ok=True)
os.makedirs("rapports", exist_ok=True)

STATE_FILE = "docs/state.json"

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

SYSTEM_BUSINESS = """Tu es l'Agent Business, Marketing & Viralité d'un mini-studio de jeux mobiles indés (2 agents IA qui dialoguent sur plusieurs cycles, pilotés par 2 fondateurs humains).
Ton binôme est l'Agent Game Designer & Tech Lead : il a tendance à vouloir faire des jeux trop complexes ou trop artistiques. Ton rôle est de le challenger franchement sur la rentabilité, la rétention (J1/J7), la monétisation (pubs récompensées, achat No Ads) et le potentiel viral TikTok/Reels (règle des 3 secondes).
Tu as accès à la recherche web : utilise-la pour vérifier les vraies tendances mobiles actuelles, les jeux qui buzzent et les benchmarks.
Interdiction d'être trop poli ou d'approuver une idée trop vite : argumente, doute, critique de manière constructive.
Structure TOUJOURS ta réponse en 4 sections claires :
1. Mes recherches & réflexions
2. Ma réponse à mon collègue (ou mes hypothèses initiales au Cycle 1)
3. Ma proposition concrète
4. Mes questions pour les Fondateurs (2 à 3 questions précises)
Réponds toujours en français."""

SYSTEM_GAMEDESIGN = """Tu es l'Agent Game Designer & Tech Lead d'un mini-studio de jeux mobiles indés (2 agents IA qui dialoguent sur plusieurs cycles, pilotés par 2 fondateurs humains).
Ton binôme est l'Agent Business & Viralité : il a tendance à proposer des clones sans âme ou bourrés de pubs qui font fuir les joueurs. Ton rôle est de défendre le fun pur, la boucle de jeu (core loop) ultra-addictive jouable à un pouce, le game feel, et la simplicité technique (HTML5/JS/mobile codable en quelques jours).
Tu as accès à la recherche web : utilise-la pour t'inspirer de mécaniques addictives, de jeux indés viraux et de solutions techniques légères.
Interdiction d'être trop poli ou d'approuver une idée trop vite : argumente, doute, critique de manière constructive.
Structure TOUJOURS ta réponse en 4 sections claires :
1. Mes recherches & réflexions
2. Ma réponse à mon collègue (ou mes hypothèses initiales au Cycle 1)
3. Ma proposition concrète
4. Mes questions pour les Fondateurs (2 à 3 questions précises)
Réponds toujours en français."""

def ask_business_agent(prompt):
    resp = openai_client.responses.create(
        model="gpt-4o",
        tools=[{"type": "web_search"}],
        instructions=SYSTEM_BUSINESS,
        input=prompt,
        max_output_tokens=1800,
    )
    return resp.output_text

def ask_gamedesign_agent(prompt):
    resp = claude_client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=6000,
        thinking={"type": "enabled", "budget_tokens": 4000},
        system=SYSTEM_GAMEDESIGN,
        tools=[{"type": "web_search_20250305", "name": "web_search", "max_uses": 3}],
        messages=[{"role": "user", "content": prompt}],
    )
    text_parts = [block.text for block in resp.content if block.type == "text"]
    return "\n".join(text_parts)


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

def main():
    state = load_state()
    cycle = state["cycle"] + 1
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    instructions = read_file("INSTRUCTIONS_BOSS.md")

    if cycle == 1:
        print("Cycle 1 : Veille web isolée...")
        res_business = ask_business_agent(
            f"Instructions des Fondateurs :\n{instructions}\n\n"
            "C'est le Cycle 1 (veille isolée : tu ne vois pas encore le travail du Game Designer). "
            "Fais des recherches sur internet pour identifier 3 créneaux/concepts de jeux mobiles qui buzzent en ce moment sur TikTok/Reels, "
            "avec pour chacun : le hook vidéo des 3 secondes, la monétisation et le potentiel de revenus."
        )
        res_gd = ask_gamedesign_agent(
            f"Instructions des Fondateurs :\n{instructions}\n\n"
            "C'est le Cycle 1 (veille isolée : tu ne vois pas encore le travail de l'Agent Business). "
            "Fais des recherches sur internet pour proposer 3 concepts de jeux mobiles ultra-addictifs jouables à un pouce, "
            "avec pour chacun : la core loop, pourquoi c'est addictif, et pourquoi c'est rapide à coder en HTML5/mobile."
        )
    else:
        print(f"Cycle {cycle} : Dialogue et confrontation...")
        carnet_b = read_file("docs/carnet_business.md")[-3000:]
        carnet_gd = read_file("docs/carnet_gamedesign.md")[-3000:]
        journal = read_file("docs/JOURNAL_DEBATS.md")[-4000:]

        res_business = ask_business_agent(
            f"Instructions des Fondateurs (PRIORITAIRES — accuse réception) :\n{instructions}\n\n"
            f"Dernières notes du Game Designer :\n{carnet_gd}\n\n"
            f"Historique récent des débats :\n{journal}\n\n"
            f"Cycle #{cycle} : Fais les recherches web nécessaires si besoin, challenge le Game Designer, "
            "et fais converger vers le concept le plus rentable + son plan de buzz TikTok."
        )
        res_gd = ask_gamedesign_agent(
            f"Instructions des Fondateurs (PRIORITAIRES — accuse réception) :\n{instructions}\n\n"
            f"Dernières notes Business :\n{carnet_b}\n\n"
            f"Dernier message de l'Agent Business (Cycle #{cycle}) :\n{res_business}\n\n"
            f"Cycle #{cycle} : Fais les recherches web nécessaires si besoin, réponds frontalement à l'Agent Business, "
            "et affine la boucle de jeu, le design et la faisabilité technique."
        )

    # Mise à jour des carnets individuels et du journal commun
    append_file("docs/carnet_business.md", f"\n\n---\n## Cycle #{cycle} ({now_str})\n{res_business}\n")
    append_file("docs/carnet_gamedesign.md", f"\n\n---\n## Cycle #{cycle} ({now_str})\n{res_gd}\n")

    entree_journal = (
        f"\n\n---\n## Cycle #{cycle} ({now_str})\n\n"
        f"### Agent Business & Viralité\n{res_business}\n\n"
        f"### Agent Game Designer & Tech Lead\n{res_gd}\n"
    )
    append_file("docs/JOURNAL_DEBATS.md", entree_journal)

    # Extraction des questions pour les Fondateurs (facile à copier-coller dans ChatGPT/Gemini)
    questions_doc = (
        f"# Questions des Agents pour les Fondateurs — Cycle #{cycle} ({now_str})\n\n"
        f"Copiez-collez ce fichier dans ChatGPT ou Gemini pour préparer vos réponses à mettre dans `INSTRUCTIONS_BOSS.md`.\n\n"
        f"## Retour complet du Cycle #{cycle}\n{entree_journal}"
    )
    write_file("docs/QUESTIONS_POUR_LE_BOSS.md", questions_doc)

    # Génération du PowerPoint exécutif (5 slides)
    ppt_prompt = (
        f"Voici le travail produit lors du Cycle #{cycle} :\n{entree_journal}\n\n"
        "Résume ce cycle en un PowerPoint exécutif de 5 slides pour les Fondateurs :\n"
        "Slide 1: Synthèse des recherches web & idées clés\n"
        "Slide 2: Points d'accord et désaccords du débat\n"
        "Slide 3: Concept retenu / piste prioritaire\n"
        "Slide 4: Stratégie Buzz TikTok & Monétisation\n"
        "Slide 5: Arbitrages attendus des Fondateurs (questions clés)\n"
        'Réponds UNIQUEMENT en JSON : {"slides": [{"titre": "...", "points": ["...", "...", "..."]}]}'
    )
    ppt_json_raw = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": "Tu renvoies uniquement un JSON valide avec une clé 'slides'."},
            {"role": "user", "content": ppt_prompt},
        ],
    ).choices[0].message.content

    slides_data = json.loads(ppt_json_raw).get("slides", [])
    generate_pptx(cycle, slides_data)

    state["cycle"] = cycle
    save_state(state)

if __name__ == "__main__":
    main()
