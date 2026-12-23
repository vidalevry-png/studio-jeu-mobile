"""One reviewed 04.2 candidate. Treat all generated content as plain text."""
import difflib
import hashlib
import html
import json
import os
import re
import sys
from pathlib import Path
from studio_budget import (PARIS, day_at, now_paris, reserve_pair, reconcile,
                           require, PROVIDERS, totals)
from studio_live import preflight, resume_once, call, review_status, trace, event
from studio_pilot import estimate_plan, RATES
from functools import partial

BASE = "e6b92309c836a7b61cbd3cde376a5f8550dc8a24"
PINNED = "9e0bb3bac357686cd4361b445d74067677d94eb0"
RUN = "v4.2.bonus.3"
BONUS_STEPS = (("patch","openai",6000,6000), ("review","claude",5600,1600))
# Retain the useful parts of design artifact 17661433047. Correct the omitted
# CLEAN and distinguish earning a stack from activating it.
BRIEF = ("Claude suggère les gestes dès qu’une place se libère, les combos rapides "
         "pour PURGE et exactement trois touches sur la cible bleue. "
         "Attention, un geste ajoute une utilisation en stock sans activer le bonus. "
         "Inclure CLEAN et préciser ses exceptions. SURGE est distinct des trois bonus.")
KEYS = ("purge", "frein", "clean")
OUT = Path("pilot-output")
TASK = """SURGE mobile : aide en pause, une fiche par bonus. Stock, charge et verrou affichés.
Geste facultatif = +1 si place, délai 10 s entre événements. Respecte les règles.
PURGE : efface la couleur dominante. 3 combos (coups espacés de moins de 3 s).
À combo ×3 ou tous les 5 coups, glisser dans le sens de la flèche rose.
FREIN : ralentit la montée 5 s. 2 Vortex ou apparition étoile Panic. Cible bleue
au 1er Vortex puis tous les 2 : exactement 3 touches en 3 s, la 4e annule.
CLEAN : secteur 2, vide tout sauf les cadenas, même fissurés. 4 impacts (chaîne
près du cadenas ou Vortex autour). Au premier impact de la jauge, maintenir
la bande citron et relâcher dans le vert. Pas de règle inventée."""


def parse(answer):
    fence = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", answer.strip(), re.I|re.S)
    data = json.loads(fence.group(1) if fence else answer)
    require(type(data) is dict and set(data) == set(KEYS))
    for fields in data.values():
        require(type(fields) is list and len(fields) == 4)
        for text, limit in zip(fields, (90,150,180,145)):
            require(type(text) is str and 0 < len(text.strip()) <= limit)
            require(all(c.isprintable() or c in "\u00a0\u202f" for c in text))
    return data


def render(source, cards):
    require(hashlib.sha256(source.encode()).hexdigest() ==
            "982355199dc4ac4dc5a2afe7d5c25f58da2059c05889b25d6f21594bccd491bb")
    css = """#guide{box-sizing:border-box;padding:16px;background:#14141f}
  #guide h2{margin:0 0 12px;font-size:15px;letter-spacing:1px}
  #guide nav{display:flex;gap:6px}
  #guide nav button{margin:0;padding:10px 0;background:#252534;color:var(--ink);border:1px solid var(--ink);font-size:14px}
  #guide nav button[aria-pressed=true]{background:var(--ink);color:#101019}
  #guide section{border-top:1px solid #47475b;margin-top:12px}
  #guide section b{display:block;color:var(--ink);font-size:12px;letter-spacing:1px;margin-top:10px}
  #guide section p{color:#f5f5ff;overflow-wrap:anywhere;line-height:1.28}
  #guide output{display:block;padding:10px 0;color:var(--ink);font-weight:bold;font-size:14px}
  #guide progress{width:100%;height:8px;display:block;accent-color:var(--ink)}
  #guide details{font-size:13px;margin-top:12px;color:#c7c7db}
  #guide summary{padding:7px 0;cursor:pointer}
  </style>"""
    source = source.replace("</style>",css,1).replace("SURGE 04.1 •","SURGE 04.2 •").replace("04.1  /  RÉFLEXE","04.2  /  RÉFLEXE")
    start = source.index('<h2 id="guide-title">')
    end = source.index('<button onclick="this.parentNode.close()',start)
    colors = dict(purge="#ff79ba",frein="#50edff",clean="#c8ff00")
    tabs = "".join(f'<button style="--ink:{colors[k]}" data-tab="{k}">{k.upper()}</button>' for k in KEYS)
    panels = ""
    for k in KEYS:
        fields = "".join(f'<b>{label}</b><p>{html.escape(value)}</p>' for label,value in
                         zip(("EFFET","POUR EN GAGNER","GESTE BONUS","ASTUCE SCORE"),cards[k]))
        panels += f'<section hidden style="--ink:{colors[k]}" data-bonus="{k}"><output></output><progress></progress>{fields}</section>'
    ui = '<h2 id="guide-title">BONUS  /  PAUSE</h2><nav>'+tabs+'</nav>'+panels
    ui += '<button onclick="this.parentNode.close()">REPRENDRE</button>'
    ui += '<details><summary>Règles complètes et jetons spéciaux</summary>'+source[source.index('<p>',start):end]+'</details>\n'
    source = source[:start]+ui+source[source.index('</dialog>',end):]
    source = source.replace("top.on('pointerdown',()=>this._bonusHelp());","top.on('pointerdown',()=>this._bonusHelp(def.key));")
    source = source.replace("id<def.unlockSector) this._bonusHelp();","id<def.unlockSector) this._bonusHelp(def.key);")
    source = source.replace("_bonusHelp(){","_bonusHelp(selected='purge'){")
    return source.replace("    d.onclose=()=>{this.scene.resume();};", """    d.querySelector('details').open=false;
    const show=k=>{
      for(const b of d.querySelectorAll('[data-tab]')) b.setAttribute('aria-pressed',String(b.dataset.tab===k));
      for(const panel of d.querySelectorAll('[data-bonus]')){
        panel.hidden=panel.dataset.bonus!==k;
        if(panel.hidden)continue;
        const def=this._dockSlots[k].def,count=this.bonusStacks[k]||0;
        const locked=this.currentSector.id<def.unlockSector,full=count>=def.maxStacks;
        const raw=Math.min(def.maxCharge,this._getChargeRaw(k));
        const status=locked?'Secteur 2':full?'Stock plein':({purge:'Combos',frein:'Vortex',clean:'Impacts'})[k]+' '+raw+'/'+def.maxCharge;
        panel.querySelector('output').textContent='Stock '+count+'/'+def.maxStacks+'   •   '+status;
        const bar=panel.querySelector('progress');bar.max=def.maxCharge;bar.value=locked?0:full?def.maxCharge:raw;
      }
      d.scrollTop=0;
    };
    for(const b of d.querySelectorAll('[data-tab]')) b.onclick=()=>show(b.dataset.tab);
    show(selected);
    d.onclose=()=>{this.scene.resume();};""")


def settle_history(store, clock):
    # Evidence pinned to the exact previous ledger and run set in preflight.
    # 51325952261 stopped at Claude design before OpenAI dispatch.
    # 51329965360 completed design only (312 in, 106 out); review never started.
    # Leave the incomplete Claude and OpenAI calls reserved in full.
    for key, maximum, amount in (("v4.2.bonus.1:openai",149040,0),
                                 ("v4.2.bonus.2:claude",64170,3486)):
        def verified(k,row):
            require(k==key and row["maximum"]==maximum and row["day"]=="2026-12-23")
            return amount
        reconcile(store,key,verified,clock)


def cycle(store, source, fx, tax, clock=now_paris, invoke=partial(call, steps=BONUS_STEPS)):
    day = day_at(clock)
    plan, held = estimate_plan(day, fx, tax, BONUS_STEPS)
    blank = {k:["x"]*4 for k in KEYS}
    render(source,blank)
    context = TASK
    OUT.mkdir(exist_ok=True)
    settle_history(store,clock)
    require(reserve_pair(store,RUN,list(plan.values()),clock)==held)
    report = dict(status="incomplete",usage=[])
    def save():
        (OUT/"review.json").write_text(json.dumps(report,ensure_ascii=False))
    def run(stage, prompt):
        q = plan[stage]
        with trace(stage,q.provider):
            row = store.read()[1]["entries"][RUN+":"+q.provider]
            require(row["actual"] is None and row["maximum"]==held[q.provider])
            require(day_at(clock)==day and clock().astimezone(PARIS).hour<23)
            result,i,o = invoke(stage,prompt)
            _,ri,ro = RATES[q.provider]
            cost = ((i*ri+o*ro)*fx*(10000+tax)*115+10**12-1)//10**12
            require(0<cost<=q.maximum(day))
            report["usage"].append(dict(stage=stage,provider=q.provider,model=q.model,
                                      inputs=i,outputs=o,estimated_micro_eur=cost))
            save()
            # This retry makes exactly one call per provider.
            reconcile(store,RUN+":"+q.provider,lambda *_:cost,clock)
            return result
    design = BRIEF
    report["design_source"] = "51329965360 + director corrections"
    report["design"] = design
    save()
    proposal = run("patch",context+"\nBrief à challenger : "+design[:550]+
        '\nLivre uniquement un objet JSON avec les clés purge, frein, clean. Chaque valeur est un tableau de 4 chaînes françaises : effet (65 caractères), charge (105), geste facultatif (130), astuce (95). Ni HTML ni Markdown. Respecte les exceptions, les seuils et le sens des gestes.')
    report["proposal_received"] = True
    save()
    cards = parse(proposal)
    candidate = render(source,cards)
    (OUT/"index.html").write_text(candidate)
    (OUT/"candidate.diff").write_text("".join(difflib.unified_diff(source.splitlines(True),
                        candidate.splitlines(True),"a/index.html","b/index.html")))
    report["status"]="review_pending"
    save()
    verdict = run("review",context+"\nFiches proposées, dans l’ordre effet, charge, geste, conseil : "+
                  json.dumps(cards,ensure_ascii=False)+
                  "\nRevue indépendante. Refuse toute erreur de règle, contresens ou conseil trompeur. Première ligne exactement APPROUVE ou REFUSE. Puis une phrase de 120 caractères maximum. Ne répète pas le verdict.")
    report.update(review=verdict,status=review_status(verdict))
    save()

    event("review","claude",report["status"])
    require(report["status"]=="director_review")


if __name__=="__main__":
    try:
        day=preflight()
        require(os.getenv("OPENAI_API_KEY") and os.getenv("ANTHROPIC_API_KEY"))
        ledger=resume_once(".",day,prior=PINNED)
        cycle(ledger,Path("v4/index.html").read_bytes().decode(),int(os.environ["FX_PPM"]),int(os.environ["TAX_BPS"]))
    except Exception as exc:
        event("bonus_cycle","studio","aborted",error=type(exc).__name__)
        sys.exit(1)
