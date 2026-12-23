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

BASE = "e6b92309c836a7b61cbd3cde376a5f8550dc8a24"
PINNED = "282792897d9b04f51992416fb282bf8c82b842a1"
RUN = "v4.2.bonus.1"
KEYS = ("purge", "frein", "clean")
OUT = Path("pilot-output")
TASK = """SURGE 04.2, puzzle mobile en français, 390x700. Conçois les trois fiches tactiles
d'aide en pause. Le joueur doit savoir en 3 s ce que fait un bonus et comment le gagner.
Le haut de la carte ouvre la fiche. Le bas dépense une utilisation si disponible.
Stock, charge / seuil et verrou du secteur 2 sont affichés dynamiquement.
Les gestes sont facultatifs (+1), espacés de 10 s minimum et limités par le stock.
Respecte les règles ci-dessous. Pas de nouveau bonus, aucun chiffre inventé.
Chaque fiche donne effet, charge normale, geste et conseil de timing expert concret.
"""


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


def cycle(store, source, fx, tax, clock=now_paris, invoke=call):
    day = day_at(clock)
    plan, held = estimate_plan(day, fx, tax)
    blank = {k:["x"]*4 for k in KEYS}
    render(source,blank)
    rules = re.sub("<[^>]+>","",source[source.index("<p>Les gestes"):source.index("<h3>SURGE")])
    context = TASK+rules
    OUT.mkdir(exist_ok=True)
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
            return result
    design = run("design",context+"\nChallenge la compréhension et le jeu expert. Donne un brief précis en 1000 caractères.")
    report["design"] = design
    proposal = run("patch",context+"\nBrief à challenger : "+design[:2000]+
        '\nLivre uniquement un objet JSON avec les clés purge, frein, clean. Chaque valeur est un tableau de 4 chaînes françaises : effet (65 caractères), charge (105), geste facultatif (130), astuce (95). Ni HTML ni Markdown. Respecte les exceptions, les seuils et le sens des gestes.')
    cards = parse(proposal)
    candidate = render(source,cards)
    (OUT/"index.html").write_text(candidate)
    (OUT/"candidate.diff").write_text("".join(difflib.unified_diff(source.splitlines(True),
                        candidate.splitlines(True),"a/index.html","b/index.html")))
    report["status"]="review_pending"
    save()
    verdict = run("review",context+"\nFiches proposées, dans l’ordre effet, charge, geste, conseil : "+
                  json.dumps(cards,ensure_ascii=False)+
                  "\nRevue indépendante. Refuse toute erreur de règle, contresens ou conseil trompeur. Première ligne exactement APPROUVE ou REFUSE. Justifie ensuite sans répéter le verdict.")
    report.update(review=verdict,status=review_status(verdict))
    save()
    for provider in PROVIDERS:
        cost = sum(x["estimated_micro_eur"] for x in report["usage"] if x["provider"]==provider)
        reconcile(store,RUN+":"+provider,lambda *_:cost,clock)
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
