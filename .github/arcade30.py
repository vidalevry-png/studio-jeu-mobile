"""One-shot configuration for the Studio text API connectors. No game code."""
from pathlib import Path
import json,re,os,sys,subprocess
import studio_budget as budget, studio_pilot as pilot
from studio_live import call, resume_once, event, check
from studio_budget import require, now_paris, day_at, reserve_pair, reconcile
# Exception only in this process, inclusive of unresolved holds. No retries.
budget.CAP=5_750_000
pilot.LIMIT=750_000
RUN='arcade.30.1'
STEPS=[('proposal','openai',7500,3200),('design','claude',10500,1400),
       ('build','claude',30000,7200),('review','openai',40000,4000),
       ('revision','claude',43500,6800)]
day=day_at(now_paris)
plan,held=pilot.estimate_plan(day,1000000,2000,STEPS)
print('Maximum micro-EUR',held,flush=True)
source=Path('v4/index.html').read_text()
brief=Path('v4/INSTRUCTIONS_BOSS.md').read_text()
out=Path('pilot-output')
out.mkdir(exist_ok=True)
lines=source.splitlines(True)
blocks={}
for name in ['bakeCaps','drawStaticBackground','_drawRushStripes','_drawDockCard','renderChain','_activateFrein','triggerPurgeColor','triggerCleanAll']:
    start=next(i for i,s in enumerate(lines) if s.startswith(('function '+name+'(','  '+name+'(')))
    stop=next(i for i in range(start+1,len(lines)) if lines[i].rstrip()==('}' if name=='bakeCaps' else '  }'))
    blocks[name]=''.join(lines[start:stop+1])
context=brief+'\nPhaser 3.60, 390x844 logique, grille x15 y84 cellules 60, tuiles profondeur 10.1. Blocs disponibles : '+', '.join(blocks)
spec="""
Tu es Claude développeur. Réponds uniquement en blocs de remplacement complets, sans Markdown.
Pour chaque bloc modifié, ligne exacte @@ nom puis définition entière avec signature initiale et accolade finale. Exemple de marqueur : @@ renderChain
Ne recopie pas les blocs inchangés. Conserve les règles, états, entrées, calculs, sons, signatures, noms et appels existants. Uniquement du rendu Phaser 3.60 et Canvas local, pas de réseau, import, DOM externe, audio nouveau, stockage, eval ni dépendance. Utilise des variables locales et détruis les effets transitoires. Aucun nouvel appel à une méthode absente. Priorité aux 3 bonus différenciés, malus et cohérence visuelle selon votre débat. Pour les bonus ajoute des effets sans supprimer de lignes existantes. Maximum 4200 tokens de réponse.
"""
def pack(parts):
    return ''.join('@@ '+key+'\n'+value+'\n' for key,value in parts.items())
def parse(text):
    text=re.sub(r'(?m)^\s*```\w*\s*$', '', text).strip()
    parts=re.split(r'(?m)^@@\s*([a-zA-Z_]+)\s*$',text)
    require(len(parts)>1)
    result={}
    for name,value in zip(parts[1::2],parts[2::2]):
        require(name in blocks and name not in result)
        value=value.strip()
        require(value.startswith(blocks[name].splitlines()[0].strip()) and value.endswith('}'))
        require(not re.search(r'(?i:</?script)|https?:|\b(fetch|eval|XMLHttpRequest|WebSocket|localStorage|sendBeacon|import|Function|document|window)\b',value))
        result[name]=('' if name=='bakeCaps' else '  ')+value+'\n'
    return result
def candidate(parts):
    result=source
    for name,value in parts.items():
        require(result.count(blocks[name])==1)
        result=result.replace(blocks[name],value,1)
    require(result!=source)
    return result
def syntax(html):
    js=html.split('<script>')[-1].split('</script>')[0]
    p=subprocess.run(['node','--check'],input=js,text=True,capture_output=True)
    return p.stderr[:450]
def sequence(run):
    a=run('proposal',context+'\nPropose une DA et des animations distinctes, critique les défauts. En français, 200 mots maximum, sans code.')
    b=run('design',context+'\nOpenAI propose : '+a[:2300]+'\nContredis, arbitre et arrête une DA réalisable. Français, 200 mots maximum, sans code.')
    design=context+'\nDécision Claude : '+b[:3000]+spec
    initial=run('build',design+pack(blocks))
    try:
        parts=parse(initial)
        error=syntax(candidate(parts))
    except Exception:
        parts={}
        error='Format non conforme, réémettre tous les blocs corrigés.'
    review=run('review',context+'\nDécision : '+b[:2200]+'\nOriginal : '+pack(blocks)+'\nProposition Claude : '+initial[:16500]+'\nDiagnostic : '+error+'\nRevue critique de rendu, régressions et Phaser. Donne à Claude les corrections précises indispensables en 180 mots maximum, sans code.')
    final=run('revision',design+'\nOriginal : '+pack(blocks)+'\nPremier jet : '+initial[:16000]+'\nDiagnostic : '+error+'\nRevue OpenAI : '+review[:2400]+'\nCorrige les problèmes. Renvoie seulement les blocs corrigés EN ENTIER. Les autres blocs du premier jet seront conservés. Si aucune correction nécessaire et premier jet valide, réponds OK.')
    if final.strip()!='OK': parts.update(parse(final))
    html=candidate(parts)
    require(not syntax(html))
    (out/'index.html').write_text(html)
if __name__=='__main__':
    require(os.environ['GITHUB_RUN_ATTEMPT']=='1' and os.environ['GITHUB_REF']=='refs/heads/surge/budget/offline-ledger')
    store=resume_once('.',day,prior='06b538d4457d4f30104387fee1a650428f2eb484')
    require(reserve_pair(store,RUN,list(plan.values()))==held)
    costs=dict.fromkeys(held,0)
    usage=[]
    def run(stage,prompt):
        q=plan[stage]
        require(day_at(now_paris)==day and now_paris().hour<23)
        result,i,o=call(stage,prompt,steps=STEPS)
        _,ri,ro=pilot.RATES[q.provider]
        cost=((i*ri+o*ro)*138+99)//100
        require(0<cost<=q.maximum(day))
        costs[q.provider]+=cost
        usage.append(dict(stage=stage,model=q.model,inputs=i,outputs=o,micro_eur=cost))
        (out/'usage.json').write_text(json.dumps(usage))
        (out/(stage+'.txt')).write_text(result)
        if stage in ('review','revision'):
            reconcile(store,RUN+':'+q.provider,lambda *_:costs[q.provider])
        return result
    sequence(run)
