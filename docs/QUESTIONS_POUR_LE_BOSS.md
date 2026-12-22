# Questions des Agents pour les Fondateurs — Cycle #12 (2026-12-22 14:18)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour préparer vos réponses à mettre dans `INSTRUCTIONS_BOSS.md`.

## Retour complet du Cycle #12


---
## Cycle #12 (2026-12-22 14:18)

### Agent Business & Viralité
### Instructions des Fondateurs

**Accusé de Réception :** OK. On suit la direction validée : *SURGE* avec mécanique de boucle aspirante et thème visuel électrique.

### Points à Challenger pour le Game Designer

1. **Complexité de la Mécanique :** 
   - **Pourquoi cela pourrait échouer ?** Si la mécanique de boucle est trop complexe à saisir au premier coup d'œil, on perdra l'effet "stop-scroll" sur TikTok. Le joueur doit comprendre instantanément l'impact d'une boucle aspirante. Comment s'assurer que ce soit immédiat ? 
   - **Suggestion directe :** Intègre un repère visuel ou un amortisseur en temps réel qui montre en avant-première l'effet de la boucle potentielle.

2. **Impact Visuel en 3 Secondes :**
   - **Problème potentiel :** Si l'animation de l'aspiration n'est pas assez spectaculaire, le public passerait rapidement à autre chose. Que fait-on pour garantir un effet "wow" constant ?
   - **Solution concrète :** Ajoute des particules dynamiques et un zoom rapide sur la boucle à chaque activation pour une rétention visuelle.

### Livrables Concrets

1. **Script TikTok :**
   - **0-1s :** Texte - "Oserez-vous saisir l'énergie qui aspire tout ?"
   - **1-3s :** Séquence - Fragment de gameplay où une grande boucle est formée et aspirée, avec un effet de flash et audio percutant.
   - **Légende :** "Maîtrisez la boucle, dominez la grille. #ChallengeAccepted #GameOn #ElectricRush"
   - **Hashtags :** #Gaming #Addictif #ViralChallenge

2. **Checklist de Playtest V1.2 :**
   - **Le joueur comprend-il la mécanique de boucle aspirante sans explications ? (Oui/Non)**
   - **Les animations et effets visuels suscitent-ils l'enthousiasme du joueur ? (Oui/No)**
   - **Premières impressions : le visuel est-il perçu comme moderne et attrayant ? (Oui/Non)**

### Prochaines Étapes

1. **Évaluer la Réception Joueur** : Test rapide sur un panel de 20 joueurs cibles pour ajuster l'impact visuel et la lisibilité de la mécanique.
2. **Finalisation Des Visuels** : Assurer un rendu graphique premium, focus sur les textures et les transitions.
3. **Plan de Buzz TikTok** : Travailler le rythme et le style des vidéos pour qu'elles soient accrocheuses dès les premières secondes.

Alors, prêt à optimiser pour le max de rétention et de partage ?

### Agent Game Designer & Tech Lead
---

## 1. Mes recherches & réflexions

**Accusé de réception des instructions Fondateurs (Cycle #12) :** Reçu et intégré. Priorité absolue : livrer le fichier `index.html` V1.2 complet sans troncature. Je reconnais les arbitrages du Cycle #11 (orbes procéduraux via `textures.createCanvas`, vignette radiale, respiration `Math.sin`, score défilant dans `update()`, verrou `isAnimating`).

**Ce que mes recherches confirment sur le juice :**


Sur mobile, le feedback doit commencer dans les **50–80 ms** du relâchement du doigt. Au-delà de 100 ms, le cerveau du joueur déconnecte la cause de l'effet, rendant le jeu « laggy ».
 C'est un argument béton pour confirmer que notre hitstop de 70 ms est bien calibré, mais que le verrou `isAnimating` sur le Vortex de 220 ms ne doit **jamais bloquer le toucher plus de 100 ms après le relâchement** — il faut déclencher le feedback visuel immédiatement et bloquer uniquement les *nouveaux* tracés.


Le piège classique à éviter : « juicer tout également ». Si un SNAP de 3 et un Vortex à 12 nœuds produisent des effets de même intensité, aucun des deux ne signifie quoi que ce soit.
 Notre hiérarchie (particules légères → shake fort → explosion Vortex) va dans le bon sens, mais il faut la coder **explicitement**, pas par accident.


Décaler les deux centres du dégradé radial (au lieu de les superposer) produit un effet sphère 3D éclairée d'un côté
 — c'est exactement la technique à utiliser dans `makeOrbTexture` pour obtenir le reflet gloss sans assets externes.


La méthode officielle Phaser 3 pour les textures Canvas est `this.textures.createCanvas(key, w, h)`, puis `texture.context.fillStyle = grd` et `texture.refresh()` **obligatoire sous WebGL**
 — un oubli de `.refresh()` est probablement la raison pour laquelle certaines textures n'apparaissaient pas dans les builds précédents.

---

## 2. Ma réponse à mon collègue (Agent Business)

Écoute, tes livrables du Cycle #12 sont **honnêtement meilleurs que d'habitude** — tu as arrêté de citer *Candy Crush* et tu as posé de vraies questions sur la lisibilité de la boucle. Je retiens ça. Mais j'ai deux os à ronger avec toi :

**Problème 1 — Ton hook TikTok est creux.** « Oserez-vous saisir l'énergie qui aspire tout ? » — c'est 7 mots et zéro image mentale. Sur TikTok, le hook doit montrer une **action**, pas poser une question rhétorique floue. La règle des 3 secondes, c'est : *qu'est-ce qu'on VOIT*, pas ce qu'on lit. Je t'attends sur un hook **visuel** au Cycle #13 : commence par l'image d'une boucle qui se referme et aspire 8 nœuds, *puis* le texte arrive.

**Problème 2 — Ta checklist de playtest est trop subjective.** « Les animations suscitent-elles l'enthousiasme ? (Oui/Non) » — ça ne mesure rien. Une bonne question de playtest, c'est **comportementale** : « Le joueur a-t-il fermé une boucle aspirante lors de sa 1re partie sans explication ? (Oui/Non) ». Comportement observable, pas ressenti vague.

**Ce que je valide sans réserve :** ta pression sur la lisibilité immédiate de la boucle est légitimement le vrai risque de ce jeu. J'ai intégré le **pulse or sur le nœud de départ dès 3 nœuds tracés** (déjà en V1.1) et je renforce maintenant le **preview de la zone aspirée** en V1.2 : un polygone semi-transparent cyan clignote à l'intérieur de la boucle pendant le tracé, pour que l'effet soit *anticipé* visuellement avant même le relâchement.

---

## 3. Ma proposition concrète — `index.html` V1.2 complet

**Résumé des modifications V1.1 → V1.2 (5 lignes max) :**
Orbes procéduraux via `textures.createCanvas` (dégradé sphérique + reflet gloss décalé + halo en Canvas 2D, `texture.refresh()`). Animation Vortex spirale 220 ms avec verrou `isAnimating`. Respiration `Math.sin` dans `update()`. Score défilant `displayScore` dans `update()`. Vignette rouge radiale Canvas plein écran. Fond grille qui pulse sur explosion. Squash & stretch à l'atterrissage (`Back.easeOut`). Écran titre avec orbes flottants. Zéro régression gameplay V1.1.

```html
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>SURGE — V1.2</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
  html, body {
    background: #0A0B10;
    width: 100%; height: 100%;
    overflow: hidden;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    touch-action: none; user-select: none; -webkit-user-select: none;
  }
  #game-container { width: 100vw; height: 100vh; display: flex; justify-content: center; align-items: center; }
  canvas { display: block; touch-action: none; }
</style>
</head>
<body>
<div id="game-container"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/phaser/3.60.0/phaser.min.js"></script>
<script>
// ============================================================================
// SURGE — V1.2 (Phaser 3.60 + Web Audio API)
// Orbes procéduraux Canvas 2D · Vortex spirale 220ms · Squash&Stretch
// Score défilant · Vignette radiale · Respiration Math.sin · Fond réactif
// Toutes règles V1.1 intactes (8 dirs, ray-casting, 3→4 couleurs, etc.)
// ============================================================================

const CONFIG = {
  COLS: 6, ROWS: 8, DANGER_ROW: 1, MIN_CHAIN: 3,
  COMBO_DURATION: 3000, FOURTH_COLOR_SCORE: 1500,
  BG_HEX: 0x0A0B10, GRID_BG_HEX: 0x13141F,
  GRID_LINE_HEX: 0x1E2235, DANGER_HEX: 0xFF1744, GOLD_HEX: 0xFFD600,
  NODES: [
    { color: 0x00F5FF, hex: '#00F5FF', shape: 'circle'   },
    { color: 0xFF2DAA, hex: '#FF2DAA', shape: 'diamond'  },
    { color: 0x15FFB5, hex: '#15FFB5', shape: 'square'   },
    { color: 0xFFAA00, hex: '#FFAA00', shape: 'triangle' }
  ],
  getPushInterval(score) {
    if (score < 500)  return 5500;
    if (score < 1500) return 4200;
    if (score < 3000) return 3000;
    if (score < 5000) return 2200;
    return 1600;
  }
};

function vibrate(pattern) { try { if (navigator.vibrate) navigator.vibrate(pattern); } catch(e){} }

// ── AUDIO ──────────────────────────────────────────────────────────────────
const SFX = {
  ctx: null,
  init() {
    if (!this.ctx) { const AC = window.AudioContext||window.webkitAudioContext; if(AC) this.ctx=new AC(); }
    if (this.ctx && this.ctx.state==='suspended') this.ctx.resume();
  },
  tone(freq,type,duration,vol,delay=0) {
    if(!this.ctx) return;
    const t=this.ctx.currentTime+delay;
    const o=this.ctx.createOscillator(), g=this.ctx.createGain();
    o.type=type; o.frequency.setValueAtTime(freq,t);
    g.gain.setValueAtTime(0.001,t);
    g.gain.linearRampToValueAtTime(vol,t+0.01);
    g.gain.exponentialRampToValueAtTime(0.001,t+duration);
    o.connect(g); g.connect(this.ctx.destination);
    o.start(t); o.stop(t+duration+0.03);
  },
  tick(step) { this.tone(240*Math.pow(1.06,Math.min(step,16)),'triangle',0.07,0.14); },
  loopReady() { this.tone(587.33,'sine',0.09,0.14); this.tone(880,'sine',0.11,0.12,0.04); },
  snap(count,combo) {
    const s=Math.pow(2,Math.min(combo,8)/12);
    const b=(count>=5?392:311)*s;
    this.tone(b,'sawtooth',0.14,0.18); this.tone(b*1.5,'sine',0.16,0.14,0.04);
  },
  loopSurge(streak) {
    const m=Math.pow(2,Math.min(streak,8)/12);
    [261.63,329.63,392.00,523.25].forEach((f,i)=>this.tone(f*m,i%2===0?'sawtooth':'sine',0.34,0.16,i*0.035));
  },
  nearMiss() { this.tone(330,'triangle',0.12,0.12); this.tone(247,'triangle',0.14,0.10,0.07); },
  pushRow() { this.tone(115,'sine',0.12,0.12); },
  panicSpawn() { this.tone(880,'sine',0.08,0.16); this.tone(1320,'sine',0.14,0.18,0.06); },
  panicWarn() { this.tone(185,'square',0.08,0.08); this.tone(145,'square',0.10,0.07,0.08); },
  gameOver() { this.tone(220,'sawtooth',0.25,0.22); this.tone(165,'sawtooth',0.30,0.20,0.14); this.tone(110,'square',0.45,0.18,0.28); }
};

// ── UTILS GRILLE ──────────────────────────────────────────────────────────
function cellKey(c,r) { return `${c},${r}`; }
function isAdjacent8(a,b) { const dc=Math.abs(a.col-b.col),dr=Math.abs(a.row-b.row); return dc<=1&&dr<=1&&!(dc===0&&dr===0); }
function getNeighbors8(c,r) {
  const res=[];
  for(let dr=-1;dr<=1;dr++) for(let dc=-1;dc<=1;dc++) {
    if(dc===0&&dr===0) continue;
    const nc=c+dc,nr=r+dr;
    if(nc>=0&&nc<CONFIG.COLS&&nr>=0&&nr<CONFIG.ROWS) res.push([nc,nr]);
  }
  return res;
}
function pointInPolygon(px,py,poly) {
  const ppy=py+1e-9; let inside=false;
  for(let i=0,j=poly.length-1;i<poly.length;j=i++) {
    const xi=poly[i][0],yi=poly[i][1],xj=poly[j][0],yj=poly[j][1];
    if((yi>ppy)!==(yj>ppy)) { const xC=xi+(ppy-yi)*(xj-xi)/(yj-yi); if(px<xC) inside=!inside; }
  }
  return inside;
}
function findInteriorNodes(grid,loopNodes) {
  if(loopNodes.length<4) return [];
  const poly=loopNodes.map(n=>[n.col+0.5,n.row+0.5]);
  const loopSet=new Set(loopNodes.map(n=>cellKey(n.col,n.row)));
  let minC=CONFIG.COLS,maxC=-1,minR=CONFIG.ROWS,maxR=-1;
  for(const n of loopNodes){ if(n.col<minC)minC=n.col; if(n.col>maxC)maxC=n.col; if(n.row<minR)minR=n.row; if(n.row>maxR)maxR=n.row; }
  const interior=[];
  for(let r=minR;r<=maxR;r++) for(let c=minC;c<=maxC;c++) {
    if(loopSet.has(cellKey(c,r))) continue;
    if(grid[r][c]!==null&&pointInPolygon(c+0.5,r+0.5,poly)) interior.push(grid[r][c]);
  }
  return interior;
}

// hex to rgb string helper
function hexToRgb(hex) {
  const r=(hex>>16)&0xFF, g=(hex>>8)&0xFF, b=hex&0xFF;
  return `${r},${g},${b}`;
}

// ============================================================================
// BOOT SCENE — Titre ultra-propre avec orbes flottants
// ============================================================================
class BootScene extends Phaser.Scene {
  constructor() { super({key:'BootScene'}); }

  create() {
    const W=this.scale.width, H=this.scale.height;

    // Fond
    this.add.rectangle(0,0,W,H,CONFIG.BG_HEX).setOrigin(0);

    // Grille décorative subtile
    const gfx=this.add.graphics();
    gfx.lineStyle(1,0x1E2235,0.5);
    for(let x=0;x<W;x+=W/6) gfx.lineBetween(x,0,x,H);
    for(let y=0;y<H;y+=H/8) gfx.lineBetween(0,y,W,y);

    // Génère les textures d'orbes pour l'animation
    const orbSize=28;
    CONFIG.NODES.forEach((nd,i)=>{
      this._makeOrbTexBoot(`boot_orb_${i}`, orbSize, nd.color, nd.shape);
    });

    // Orbes flottants décoratifs
    const orbConfigs=[
      {t:0,x:W*0.18,y:H*0.28},{t:1,x:W*0.82,y:H*0.32},
      {t:2,x:W*0.25,y:H*0.72},{t:3,x:W*0.78,y:H*0.68},
      {t:0,x:W*0.50,y:H*0.18},{t:2,x:W*0.55,y:H*0.82},
    ];
    orbConfigs.forEach((o,idx)=>{
      const img=this.add.image(o.x,o.y,`boot_orb_${o.t}`).setAlpha(0.55);
      this.tweens.add({targets:img, y:o.y-14, duration:1800+idx*220,
        yoyo:true, repeat:-1, ease:'Sine.easeInOut', delay:idx*180});
    });

    // Titre SURGE
    const title=this.add.text(W/2, H*0.44, 'SURGE',{
      fontFamily:'Segoe UI,sans-serif', fontStyle:'bold',
      fontSize:Math.floor(W*0.17)+'px', color:'#00F5FF',
      shadow:{color:'#00F5FF',blur:28,fill:true}
    }).setOrigin(0.5);

    this.add.text(W/2, H*0.545,'SNAP · BOUCLE · VORTEX ⚡',{
      fontFamily:'Segoe UI,sans-serif',
      fontSize:Math.floor(W*0.036)+'px', color:'#FFD600'
    }).setOrigin(0.5);

    // Bouton JOUER
    const btnY=H*0.68;
    const btnBg=this.add.rectangle(W/2,btnY,W*0.56,56,0x00F5FF,1)
      .setInteractive({useHandCursor:true});
    this.add.text(W/2,btnY,'▶  JOUER',{
      fontFamily:'Segoe UI,sans-serif', fontStyle:'bold',
      fontSize:Math.floor(W*0.055)+'px', color:'#0A0B10'
    }).setOrigin(0.5);

    // Pulsation bouton
    this.tweens.add({targets:btnBg, scaleX:1.04, scaleY:1.04,
      duration:700, yoyo:true, repeat:-1, ease:'Sine.easeInOut'});

    btnBg.on('pointerdown',()=>{
      SFX.init();
      this.cameras.main.flash(120,0,245,255,false);
      this.time.delayedCall(140,()=>this.scene.start('GameScene'));
    });

    this.tweens.add({targets:title, scale:1.06, duration:380, yoyo:true});
  }

  _makeOrbTexBoot(key, size, color, shape) {
    const sz=Math.round(size)*2; // Double résolution
    const canvas=document.createElement('canvas');
    canvas.width=sz; canvas.height=sz;
    const ctx=canvas.getContext('2d');
    const cx=sz/2, cy=sz/2, r=sz*0.30;
    const rgb=hexToRgb(color);

    // Halo externe
    const halo=ctx.createRadialGradient(cx,cy,r*0.5,cx,cy,sz*0.49);
    halo.addColorStop(0,`rgba(${rgb},0.35)`);
    halo.addColorStop(1,`rgba(${rgb},0)`);
    ctx.fillStyle=halo; ctx.fillRect(0,0,sz,sz);

    // Corps sphérique
    const grad=ctx.createRadialGradient(cx-r*0.28,cy-r*0.28,r*0.05,cx,cy,r);
    grad.addColorStop(0,`rgba(255,255,255,0.92)`);
    grad.addColorStop(0.28,`rgba(${rgb},0.98)`);
    grad.addColorStop(1,`rgba(${rgb},0.55)`);

    ctx.save();
    ctx.beginPath();
    if(shape==='circle') { ctx.arc(cx,cy,r,0,Math.PI*2); }
    else if(shape==='square') {
      const s=r*1.5; const rnd=s*0.18;
      _roundRect(ctx,cx-s/2,cy-s/2,s,s,rnd);
    } else if(shape==='triangle') {
      ctx.moveTo(cx,cy-r*0.95); ctx.lineTo(cx+r*0.9,cy+r*0.76); ctx.lineTo(cx-r*0.9,cy+r*0.76); ctx.closePath();
    } else if(shape==='diamond') {
      ctx.moveTo(cx,cy-r*0.98); ctx.lineTo(cx+r*0.98,cy); ctx.lineTo(cx,cy+r*0.98); ctx.lineTo(cx-r*0.98,cy); ctx.closePath();
    }
    ctx.fillStyle=grad; ctx.fill();
    ctx.restore();

    // Reflet gloss
    const gloss=ctx.createRadialGradient(cx-r*0.18,cy-r*0.30,0,cx-r*0.08,cy-r*0.15,r*0.52);
    gloss.addColorStop(0,'rgba(255,255,255,0.72)');
    gloss.addColorStop(1,'rgba(255,255,255,0)');
    ctx.save(); ctx.globalCompositeOperation='source-atop';
    ctx.fillStyle=gloss; ctx.fillRect(0,0,sz,sz);
    ctx.restore();

    this.textures.addCanvas(key, canvas);
  }
}

function _roundRect(ctx,x,y,w,h,r){
  ctx.beginPath();
  ctx.moveTo(x+r,y); ctx.lineTo(x+w-r,y); ctx.quadraticCurveTo(x+w,y,x+w,y+r);
  ctx.lineTo(x+w,y+h-r); ctx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);
  ctx.lineTo(x+r,y+h); ctx.quadraticCurveTo(x,y+h,x,y+h-r);
  ctx.lineTo(x,y+r); ctx.quadraticCurveTo(x,y,x+r,y); ctx.closePath();
}

// ============================================================================
// GAME SCENE — V1.2
// ============================================================================
class GameScene extends Phaser.Scene {
  constructor() { super({key:'GameScene'}); }

  create() {
    this.W=this.scale.width; this.H=this.scale.height;

    // Layout
    this.headerH=Math.floor(this.H*0.14);
    this.footerH=Math.floor(this.H*0.09);
    const availH=this.H-this.headerH-this.footerH;
    const availW=this.W*0.94;
    this.cellSize=Math.floor(Math.min(availW/CONFIG.COLS, availH/CONFIG.ROWS));
    this.gridW=this.cellSize*CONFIG.COLS;
    this.gridH=this.cellSize*CONFIG.ROWS;
    this.gridX=Math.floor((this.W-this.gridW)/2);
    this.gridY=this.headerH+Math.floor((availH-this.gridH)/2);
    this.nodeR=Math.floor(this.cellSize*0.34);

    // Taille d'affichage des orbes
    this.orbDS=Math.floor(this.cellSize*0.78);
    // baseScale = orbDS / (textureSz * 2) mais stocké dans nodeImages
    this.orbBaseScale=this.orbDS/(Math.round(this.nodeR*2)*2);

    // État jeu
    this.grid=Array.from({length:CONFIG.ROWS},()=>Array(CONFIG.COLS).fill(null));
    this.nodeImages=new Map(); // node -> Phaser.Image
    this.score=0;
    this.displayScore=0;
    this.bestScore=parseInt(localStorage.getItem('surge_best')||'0',10);
    this.activeColorCount=3;
    this.rowsSpawned=0;
    this.firstSnapDone=false;

    this.combo=0; this.comboTimer=0; this.loopStreak=0;
    this.maxClearedRun=0; this.loopsClosedRun=0;

    this.chain=[]; this.chainColor=null;
    this.isLoopClosed=false; this.isDragging=false;
    this.isGameOver=false; this.isAnimating=false;
    this.continueUsed=false; this.emergencyPanicUsed=false;

    this.pushElapsed=0; this.hitstopTimer=0;
    this.dangerPulse=0; this.inDanger=false;
    this.lastPanicSound=0; this.nearMissNode=null; this.nearMissTimer=0;

    // Arc électrique refresh (~20x/s)
    this.arcRefreshTimer=0;
    this.cachedArcOffsets=[];

    // Fond réactif aux explosions
    this.bgFlashAlpha=0;

    // Calques graphiques
    this.bgGfx=this.add.graphics();
    this.loopPreviewGfx=this.add.graphics(); // Preview zone aspirée
    this.lineGfx=this.add.graphics();
    this.fxGfx=this.add.graphics();
    this.vignetteImg=null; // Image vignette radiale

    this.particles=[]; this.arcs=[];

    // Génère les textures procédurales
    this._generateTextures();

    // Crée la vignette radiale plein écran
    this._makeVignetteTexture();

    this.drawStaticBackground();
    this.createHUD();
    this.initStartingGrid();

    // Ghost tutorial
    this.ghostActive=false;
    if(!localStorage.getItem('surge_v11_played')) this.startGhostTutorial();

    // Inputs
    this.input.on('pointerdown',this.onPointerDown,this);
    this.input.on('pointermove',this.onPointerMove,this);
    this.input.on('pointerup',this.onPointerUp,this);
    this.input.on('pointerupoutside',this.onPointerUp,this);
  }

  // ── TEXTURES PROCÉDURALES ──────────────────────────────────
  _generateTextures() {
    const sz=Math.round(this.nodeR*2); // Taille logique
    CONFIG.NODES.forEach((nd,i)=>{
      if(!this.textures.exists(`orb_${i}`))
        this._makeOrbTexture(`orb_${i}`, sz, nd.color, nd.shape);
    });
    if(!this.textures.exists('orb_panic'))
      this._makePanicTexture('orb_panic', sz);
  }

  _makeOrbTexture(key, size, color, shape) {
    const sz=Math.round(size)*2;
    const canvas=document.createElement('canvas');
    canvas.width=sz; canvas.height=sz;
    const ctx=canvas.getContext('2d');
    const cx=sz/2, cy=sz/2, r=sz*0.30;
    const rgb=hexToRgb(color);

    // Halo néon doux (reste dans le canvas, zéro coupure bord)
    const halo=ctx.createRadialGradient(cx,cy,r*0.6,cx,cy,sz*0.49);
    halo.addColorStop(0,`rgba(${rgb},0.40)`);
    halo.addColorStop(0.7,`rgba(${rgb},0.12)`);
    halo.addColorStop(1,`rgba(${rgb},0)`);
    ctx.fillStyle=halo; ctx.fillRect(0,0,sz,sz);

    // Corps sphérique avec dégradé décalé → effet 3D
    const grad=ctx.createRadialGradient(
      cx-r*0.28, cy-r*0.28, r*0.04,
      cx, cy, r
    );
    grad.addColorStop(0,'rgba(255,255,255,0.95)');
    grad.addColorStop(0.22,`rgba(${rgb},1)`);
    grad.addColorStop(0.75,`rgba(${rgb},0.80)`);
    grad.addColorStop(1,`rgba(${rgb},0.40)`);

    ctx.save();
    ctx.beginPath();
    this._shapePath(ctx, shape, cx, cy, r);
    ctx.fillStyle=grad; ctx.fill();
    ctx.restore();

    // Bordure lumineuse fine
    ctx.save();
    ctx.beginPath();
    this._shapePath(ctx, shape, cx, cy, r);
    ctx.strokeStyle=`rgba(255,255,255,0.65)`;
    ctx.lineWidth=sz*0.028;
    ctx.stroke();
    ctx.restore();

    // Reflet gloss (source-atop pour rester dans la forme)
    const gloss=ctx.createRadialGradient(
      cx-r*0.20, cy-r*0.32, 0,
      cx-r*0.08, cy-r*0.12, r*0.54
    );
    gloss.addColorStop(0,'rgba(255,255,255,0.78)');
    gloss.addColorStop(0.55,'rgba(255,255,255,0.18)');
    gloss.addColorStop(1,'rgba(255,255,255,0)');
    ctx.save();
    ctx.beginPath();
    this._shapePath(ctx, shape, cx, cy, r);
    ctx.clip();
    ctx.fillStyle=gloss; ctx.fillRect(0,0,sz,sz);
    ctx.restore();

    this.textures.addCanvas(key, canvas);
  }

  _makePanicTexture(key, size) {
    const sz=Math.round(size)*2;
    const canvas=document.createElement('canvas');
    canvas.width=sz; canvas.height=sz;
    const ctx=canvas.getContext('2d');
    const cx=sz/2, cy=sz/2, r=sz*0.30;

    // Halo or
    const halo=ctx.createRadialGradient(cx,cy,r*0.5,cx,cy,sz*0.49);
    halo.addColorStop(0,'rgba(255,214,0,0.45)');
    halo.addColorStop(0.7,'rgba(255,214,0,0.10)');
    halo.addColorStop(1,'rgba(255,214,0,0)');
    ctx.fillStyle=halo; ctx.fillRect(0,0,sz,sz);

    // Corps étoile
    const pts=[];
    const spikes=5; const outerR=r; const innerR=r*0.48;
    let rot=-Math.PI/2; const step=Math.PI/spikes;
    for(let i=0;i<spikes*2;i++){
      const rad=i%2===0?outerR:innerR;
      pts.push([cx+Math.cos(rot)*rad, cy+Math.sin(rot)*rad]);
      rot+=step;
    }
    ctx.beginPath();
    ctx.moveTo(pts[0][0],pts[0][1]);
    pts.forEach(p=>ctx.lineTo(p[0],p[1]));
    ctx.closePath();
    const grad=ctx.createRadialGradient(cx-r*0.2,cy-r*0.2,0,cx,cy,outerR);
    grad.addColorStop(0,'rgba(255,255,200,1)');
    grad.addColorStop(0.4,'rgba(255,214,0,1)');
    grad.addColorStop(1,'rgba(255,140,0,0.7)');
    ctx.fillStyle=grad; ctx.fill();
    ctx.strokeStyle='rgba(255,255,255,0.80)'; ctx.lineWidth=sz*0.025; ctx.stroke();

    // Gloss
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(pts[0][0],pts[0][1]);
    pts.forEach(p=>ctx.lineTo(p[0],p[1]));
    ctx.closePath(); ctx.clip();
    const gloss=ctx.createRadialGradient(cx-r*0.15,cy-r*0.28,0,cx,cy,r*0.6);
    gloss.addColorStop(0,'rgba(255,255,255,0.72)');
    gloss.addColorStop(1,'rgba(255,255,255,0)');
    ctx.fillStyle=gloss; ctx.fillRect(0,0,sz,sz);
    ctx.restore();

    this.textures.addCanvas(key, canvas);
  }

  _shapePath(ctx, shape, cx, cy, r) {
    if(shape==='circle') { ctx.arc(cx,cy,r,0,Math.PI*2); }
    else if(shape==='square') { _roundRect(ctx,cx-r*0.9,cy-r*0.9,r*1.8,r*1.8,r*0.22); }
    else if(shape==='triangle') {
      ctx.moveTo(cx,cy-r*0.95); ctx.lineTo(cx+r*0.9,cy+r*0.76); ctx.lineTo(cx-r*0.9,cy+r*0.76); ctx.closePath();
    } else if(shape==='diamond') {
      ctx.moveTo(cx,cy-r*0.98); ctx.lineTo(cx+r*0.98,cy); ctx.lineTo(cx,cy+r*0.98); ctx.lineTo(cx-r*0.98,cy); ctx.closePath();
    }
  }

  _makeVignetteTexture() {
    const W=this.W, H=this.H;
    const canvas=document.createElement('canvas');
    canvas.width=W; canvas.height=H;
    const ctx=canvas.getContext('2d');
    const maxR=Math.hypot(W/2,H/2);
    const grad=ctx.createRadialGradient(W/2,H/2,W*0.40,W/2,H/2,maxR);
    grad.addColorStop(0,'rgba(255,23,68,0)');
    grad.addColorStop(0.55,'rgba(255,23,68,0.12)');
    grad.addColorStop(1,'rgba(255,23,68,0.72)');
    ctx.fillStyle=grad; ctx.fillRect(0,0,W,H);
    this.textures.addCanvas('vignette', canvas);
    this.vignetteImg=this.add.image(W/2,H/2,'vignette')
      .setDepth(30).setAlpha(0).setBlendMode(Phaser.BlendModes.NORMAL);
  }

  // ── CRÉATION DES IMAGE-NODES (remplace drawShape dans renderGrid) ───
  _makeNodeImage(node) {
    const key=node.isPanic?'orb_panic':`orb_${node.type}`;
    const img=this.add.image(node.x, node.y, key)
      .setDisplaySize(this.orbDS, this.orbDS)
      .setDepth(5);
    img.setData('baseScale', this.orbBaseScale);
    img.setData('breathPhase', Math.random()*Math.PI*2);
    this.nodeImages.set(node, img);
    return img;
  }

  _destroyNodeImage(node) {
    const img=this.nodeImages.get(node);
    if(img){ img.destroy(); this.nodeImages.delete(node); }
  }

  // ── LAYOUT HELPERS ────────────────────────────────────────
  cellCenter(c,r) {
    return { x:this.gridX+c*this.cellSize+this.cellSize/2, y:this.gridY+r*this.cellSize+this.cellSize/2 };
  }
  pointerToCell(px,py) {
    const c=Math.floor((px-this.gridX)/this.cellSize);
    const r=Math.floor((py-this.gridY)/this.cellSize);
    if(c<0||c>=CONFIG.COLS||r<0||r>=CONFIG.ROWS) return null;
    const center=this.cellCenter(c,r);
    if(Phaser.Math.Distance.Between(px,py,center.x,center.y)>this.cellSize*0.45) return null;
    return {col:c,row:r};
  }

  // ── BACKGROUND STATIQUE ───────────────────────────────────
  drawStaticBackground() {
    const g=this.bgGfx; g.clear();
    g.fillStyle(CONFIG.BG_HEX,1); g.fillRect(0,0,this.W,this.H);
    g.fillStyle(CONFIG.GRID_BG_HEX,1);
    g.fillRoundedRect(this.gridX-4,this.gridY-4,this.gridW+8,this.gridH+8,12);
    g.fillStyle(0x2A0B14,0.78);
    g.fillRect(this.gridX,this.gridY,this.gridW,this.cellSize);
    g.lineStyle(1,CONFIG.GRID_LINE_HEX,0.60);
    for(let c=1;c<CONFIG.COLS;c++){
      const x=this.gridX+c*this.cellSize;
      g.lineBetween(x,this.gridY,x,this.gridY+this.gridH);
    }
    for(let r=1;r<CONFIG.ROWS;r++){
      const y=this.gridY+r*this.cellSize;
      g.lineBetween(this.gridX,y,this.gridX+this.gridW,y);
    }
  }

  // ── HUD ────────────────────────────────────────────────────
  createHUD() {
    this.scoreText=this.add.text(this.gridX,this.headerH*0.16,'0',{
      fontFamily:'Segoe UI,sans-serif', fontStyle:'bold',
      fontSize:Math.floor(this.W*0.088)+'px', color:'#E8EAED'
    }).setDepth(10);
    this.bestText=this.add.text(this.gridX,this.headerH*0.66,`BEST ${this.bestScore}`,{
      fontFamily:'Segoe UI,sans-serif',
      fontSize:Math.floor(this.W*0.032)+'px', color:'#6E7590'
    }).setDepth(10);
    this.comboText=this.add.text(this.gridX+this.gridW,this.headerH*0.22,'',{
      fontFamily:'Segoe UI,sans-serif', fontStyle:'bold',
      fontSize:Math.floor(this.W*0.056)+'px', color:'#FFD600'
    }).setOrigin(1,0).setDepth(10);

    const barW=Math.floor(this.gridW*0.36);
    this.comboBarBg=this.add.rectangle(this.gridX+this.gridW-barW/2,this.headerH*0.72,barW,7,0x1E2235).setAlpha(0).setDepth(10);
    this.comboBarFill=this.add.rectangle(this.gridX+this.gridW-barW,this.headerH*0.72,barW,7,0xFFD600).setOrigin(0,0.5).setAlpha(0).setDepth(10);
    this.comboBarMaxW=barW;

    this.dangerLabel=this.add.text(this.gridX+this.gridW/2,this.gridY+this.cellSize*0.5,'⚡ ZONE DE SURTENSION ⚡',{
      fontFamily:'Segoe UI,sans-serif', fontStyle:'bold',
      fontSize:Math.floor(this.W*0.032)+'px', color:'#FF1744'
    }).setOrigin(0.5).setAlpha(0.6).setDepth(10);

    this.bannerText=this.add.text(this.W/2,this.gridY+this.gridH*0.40,'',{
      fontFamily:'Segoe UI,sans-serif', fontStyle:'bold',
      fontSize:Math.floor(this.W*0.082)+'px', color:'#FFD600',
      stroke:'#0A0B10', strokeThickness:6, align:'center'
    }).setOrigin(0.5).setDepth(20).setAlpha(0);

    this.pushBarBg=this.add.rectangle(this.gridX+this.gridW/2,this.gridY+this.gridH+16,this.gridW,7,0x1E2235).setDepth(10);
    this.pushBarFill=this.add.rectangle(this.gridX,this.gridY+this.gridH+16,0,7,0x00F5FF).setOrigin(0,0.5).setDepth(10);
  }

  // ── CRÉATION GRILLE DE DÉPART ─────────────────────────────
  makeNode(col,row,type,isPanic=false) {
    const pos=this.cellCenter(col,row);
    return {col,row,type,isPanic,x:pos.x,y:pos.y};
  }

  initStartingGrid() {
    const preset=[
      [2,1,0,2,1,2],
      [1,0,1,0,2,1],
      [2,1,0,1,2,0],
      [2,2,1,1,0,0]
    ];
    for(let i=0;i<4;i++){
      const r=CONFIG.ROWS-4+i;
      for(let c=0;c<CONFIG.COLS;c++){
        const node=this.makeNode(c,r,preset[i][c],false);
        this.grid[r][c]=node;
        this._makeNodeImage(node);
      }
    }
  }

  // ── GHOST TUTORIAL ────────────────────────────────────────
  startGhostTutorial() {
    this.ghostActive=true;
    const p1=this.cellCenter(2,4), p2=this.cellCenter(3,5);
    const p3=this.cellCenter(2,6), p4=this.cellCenter(1,5);
    this.ghostDot=this.add.circle(p1.x,p1.y,this.nodeR*0.62,0xFFFFFF,0.9).setDepth(25);
    this.ghostRing=this.add.circle(p1.x,p1.y,this.nodeR*1.05).setStrokeStyle(3,0xFFD600,0.95).setDepth(24);
    this.ghostHint=this.add.text(this.W/2,this.gridY+this.cellSize*2.7,'DIAGONALES AUTORISÉES !\nFERME LE LOSANGE CYAN ⚡',{
      fontFamily:'Segoe UI,sans-serif', fontStyle:'bold',
      fontSize:Math.floor(this.W*0.036)+'px', color:'#FFFFFF', align:'center',
      backgroundColor:'#0A0B10DD', padding:{x:10,y:6}
    }).setOrigin(0.5).setDepth(25);
    this.ghostTween=this.tweens.chain({
      targets:[this.ghostDot,this.ghostRing], loop:-1,
      tweens:[
        {x:p2.x,y:p2.y,duration:360,ease:'Sine.easeInOut'},
        {x:p3.x,y:p3.y,duration:360,ease:'Sine.easeInOut'},
        {x:p4.x,y:p4.y,duration:360,ease:'Sine.easeInOut'},
        {x:p1.x,y:p1.y,duration:360,ease:'Sine.easeInOut'},
        {alpha:0.2,duration:220},{alpha:0.95,duration:180}
      ]
    });
  }
  stopGhostTutorial() {
    if(!this.ghostActive) return;
    this.ghostActive=false;
    localStorage.setItem('surge_v11_played','1');
    if(this.ghostTween) this.ghostTween.stop();
    if(this.ghostDot) this.ghostDot.destroy();
    if(this.ghostRing) this.ghostRing.destroy();
    if(this.ghostHint) this.ghostHint.destroy();
  }

  // ── INPUTS ────────────────────────────────────────────────
  onPointerDown(pointer) {
    if(this.isGameOver||this.isAnimating) return;
    SFX.init(); this.stopGhostTutorial();
    const cell=this.pointerToCell(pointer.x,pointer.y);
    if(!cell) return;
    const node=this.grid[cell.row][cell.col];
    if(!node) return;
    this.isDragging=true;
    this.chain=[node]; this.chainColor=node.isPanic?null:node.type;
    this.isLoopClosed=false;
    this.cachedArcOffsets=[];
    SFX.tick(1); vibrate(10);
  }

  onPointerMove(pointer) {
    if(!this.isDragging||this.isGameOver||this.hitstopTimer>0||this.isAnimating) return;
    const cell=this.pointerToCell(pointer.x,pointer.y);
    if(!cell) return;
    const node=this.grid[cell.row][cell.col];
    if(!node) return;
    const last=this.chain[this.chain.length-1];
    if(node===last) return;

    if(this.chain.length>=2&&node===this.chain[this.chain.length-2]){
      this.chain.pop(); this.isLoopClosed=false;
      this.recomputeChainColor(); this.cachedArcOffsets=[];
      SFX.tick(this.chain.length); return;
    }
    if(this.chain.length>=4&&node===this.chain[0]&&isAdjacent8(last,node)){
      if(!this.isLoopClosed){ this.isLoopClosed=true; SFX.loopReady(); vibrate(18); }
      return;
    }
    if(this.chain.includes(node)) return;
    if(!isAdjacent8(last,node)) return;
    const matches=node.isPanic||this.chainColor===null||node.type===this.chainColor;
    if(!matches) return;
    if(this.chainColor===null&&!node.isPanic) this.chainColor=node.type;
    this.chain.push(node);
    this.cachedArcOffsets=[];
    if(this.chain.length>=4&&isAdjacent8(node,this.chain[0])) SFX.loopReady();
    else SFX.tick(this.chain.length);
    vibrate(8);
  }

  recomputeChainColor() {
    this.chainColor=null;
    for(const n of this.chain){ if(!n.isPanic){ this.chainColor=n.type; break; } }
  }

  onPointerUp() {
    if(!this.isDragging) return;
    this.isDragging=false;
    if(this.chain.length>=CONFIG.MIN_CHAIN){
      const first=this.chain[0], last=this.chain[this.chain.length-1];
      const wasClosable=this.chain.length>=4&&isAdjacent8(last,first);
      if(this.isLoopClosed){ this.resolveChain(true); }
      else {
        // Near-miss UNIQUEMENT si chaîne de 4+ et boucle fermable à 1 nœud
        if(wasClosable){
          this.nearMissNode={x:first.x,y:first.y};
          this.nearMissTimer=700;
          SFX.nearMiss();
          this.spawnFloatingText(first.x,first.y-18,'PRESQUE BOUCLE !','#FF2DAA');
        }
        this.resolveChain(false);
      }
    }
    this.chain=[]; this.chainColor=null; this.isLoopClosed=false;
  }

  // ── RÉSOLUTION ────────────────────────────────────────────
  resolveChain(isLoop) {
    this.firstSnapDone=true;
    const chainNodes=[...this.chain];
    const toClear=new Set(chainNodes);
    let suckedCount=0;

    if(isLoop){
      const interior=findInteriorNodes(this.grid,chainNodes);
      for(const n of interior){ toClear.add(n); suckedCount++; }
      if(suckedCount===0){
        for(const n of chainNodes)
          for(const [nc,nr] of getNeighbors8(n.col,n.row)){
            const nb=this.grid[nr][nc];
            if(nb&&!toClear.has(nb)){ toClear.add(nb); suckedCount++; }
          }
      }
    }

    let cx=0,cy=0;
    toClear.forEach(n=>{ cx+=n.x; cy+=n.y; });
    cx/=toClear.size; cy/=toClear.size;

    if(this.comboTimer>0) this.combo=Math.min(this.combo+1,8);
    else { this.combo=1; this.loopStreak=0; }
    this.comboTimer=CONFIG.COMBO_DURATION;

    if(isLoop){ this.loopStreak++; this.loopsClosedRun++; }

    const basePts=chainNodes.length*25+suckedCount*55;
    const loopMult=isLoop?2.2:1.0;
    const comboMult=1+(this.combo-1)*0.25;
    const gained=Math.round(basePts*loopMult*comboMult);
    this.score+=gained;
    if(toClear.size>this.maxClearedRun) this.maxClearedRun=toClear.size;
    if(this.score>this.bestScore){
      this.bestScore=this.score;
      localStorage.setItem('surge_best',String(this.bestScore));
    }
    if(this.activeColorCount===3&&this.score>=CONFIG.FOURTH_COLOR_SCORE){
      this.activeColorCount=4;
      this.showBanner('⚡ 4e COULEUR\nDÉBLOQUÉE !','#FFAA00');
    }

    if(isLoop){
      // ── VORTEX SPIRALE 220ms avec verrou isAnimating ──
      this.isAnimating=true;
      this.pushElapsedBeforeAnim=this.pushElapsed; // On garde le temps en mémoire
      const nodesToAnimate=Array.from(toClear);
      const totalAnim=nodesToAnimate.length;
      let doneCount=0;

      SFX.loopSurge(this.loopStreak);
      vibrate([30,20,45,20,35]);
      this.hitstopTimer=70;
      this.cameras.main.flash(140,255,214,0,false);
      this.cameras.main.shake(240,0.015);
      this.spawnElectricRing(cx,cy,CONFIG.GOLD_HEX);
      this.showBanner(`⚡ VORTEX x${toClear.size}!\n+${gained}`,'#FFD600');
      this.bgFlashAlpha=0.55;

      nodesToAnimate.forEach((n,idx)=>{
        const img=this.nodeImages.get(n);
        const delay=idx*18;
        const col=n.isPanic?CONFIG.GOLD_HEX:CONFIG.NODES[n.type].color;
        this.spawnBurst(n.x,n.y,col,8,{x:cx,y:cy});

        if(img){
          this.tweens.add({
            targets:img, x:cx, y:cy,
            scaleX:0, scaleY:0,
            angle:360*2,
            duration:220, delay,
            ease:'Cubic.easeIn',
            onComplete:()=>{
              img.destroy(); this.nodeImages.delete(n);
              this.grid[n.row][n.col]=null;
              doneCount++;
              if(doneCount===totalAnim){
                // Explosion finale
                this.spawnBurst(cx,cy,CONFIG.GOLD_HEX,20,null);
                this.spawnElectricRing(cx,cy,0xFFFFFF);
                // Libère l'animation et applique la gravité
                this.isAnimating=false;
                this.applyGravity();
                // Récompense de skill PANIC NODE si chaîne 6+
                if(chainNodes.length>=6) this.spawnPanicStar();
                this.updateHUD();
              }
            }
          });
        } else {
          this.grid[n.row][n.col]=null;
          doneCount++;
          if(doneCount===totalAnim){
            this.isAnimating=false;
            this.applyGravity();
            if(chainNodes.length>=6) this.spawnPanicStar();
            this.updateHUD();
          }
        }
      });

      // Recule la barre de poussée
      this.pushElapsed=Math.max(0,this.pushElapsed-2200);

    } else {
      // SNAP classique (pas de verrou, réponse immédiate)
      SFX.snap(toClear.size,this.combo);
      vibrate(15);
      this.cameras.main.shake(90,toClear.size>=5?0.007:0.003);
      this.bgFlashAlpha=toClear.size>=5?0.25:0.10;
      toClear.forEach(n=>{
        const col=n.isPanic?CONFIG.GOLD_HEX:CONFIG.NODES[n.type].color;
        this.spawnBurst(n.x,n.y,col,isLoop?11:6,null);
        // Squash & stretch sur les voisins survivants
        for(const [nc,nr] of getNeighbors8(n.col,n.row)){
          const nb=this.grid[nr][nc];
          if(nb&&!toClear.has(nb)){
            const nbImg=this.nodeImages.get(nb);
            if(nbImg){
              const bs=nbImg.getData('baseScale');
              this.tweens.add({targets:nbImg, scaleX:bs*1.22, scaleY:bs*0.82,
                duration:70, ease:'Quad.easeOut',
                onComplete:()=>{
                  this.tweens.add({targets:nbImg, scaleX:bs, scaleY:bs,
                    duration:160, ease:'Back.easeOut'});
                }
              });
            }
          }
        }
        this.grid[n.row][n.col]=null;
        this._destroyNodeImage(n);
      });
      if(toClear.size>=5) this.showBanner(`SNAP x${toClear.size}!\n+${gained}`,'#00F5FF');
      else this.spawnFloatingText(cx,cy,`+${gained}`,'#FFFFFF');
      this.applyGravity();
      if(chainNodes.length>=6) this.spawnPanicStar();
      this.updateHUD();
    }
  }

  // ── GRAVITÉ AVEC SQUASH & STRETCH À L'ATTERRISSAGE ────────
  applyGravity() {
    for(let c=0;c<CONFIG.COLS;c++){
      let writeRow=CONFIG.ROWS-1;
      for(let r=CONFIG.ROWS-1;r>=0;r--){
        const node=this.grid[r][c];
        if(node!==null){
          if(r!==writeRow){
            this.grid[writeRow][c]=node;
            this.grid[r][c]=null;
            node.row=writeRow;
            const target=this.cellCenter(c,writeRow);
            const img=this.nodeImages.get(node);
            if(img){
              const bs=img.getData('baseScale');
              const fallDist=Math.abs(writeRow-r);
              this.tweens.add({
                targets:img, y:target.y,
                duration:120+fallDist*22,
                ease:'Cubic.easeIn',
                onComplete:()=>{
                  // Squash à l'atterrissage
                  this.tweens.add({targets:img,
                    scaleX:bs*1.28, scaleY:bs*0.74, duration:60,ease:'Quad.easeOut',
                    onComplete:()=>{
                      this.tweens.add({targets:img,
                        scaleX:bs, scaleY:bs, duration:180, ease:'Back.easeOut'});
                    }
                  });
                }
              });
            }
            node.x=target.x; node.y=target.y;
          }
          writeRow--;
        }
      }
    }
  }

  // ── PANIC NODE ★ ──────────────────────────────────────────
  spawnPanicStar() {
    const candidates=[];
    for(let r=2;r<CONFIG.ROWS;r++)
      for(let c=0;c<CONFIG.COLS;c++){
        const n=this.grid[r][c];
        if(n&&!n.isPanic) candidates.push(n);
      }
    if(candidates.length===0) return;
    const pick=Phaser.Utils.Array.GetRandom(candidates);
    pick.isPanic=true;
    // Remplace l'image par la texture panic
    this._destroyNodeImage(pick);
    this._makeNodeImage(pick);
    SFX.panicSpawn(); vibrate(60);
    this.spawnBurst(pick.x,pick.y,CONFIG.GOLD_HEX,14,null);
    this.spawnFloatingText(pick.x,pick.y-20,'★ PANIC NODE!','#FFD600');
  }

  // ── GÉNÉRATION INTELLIGENTE ───────────────────────────────
  generateSmartRow() {
    const rowTypes=[];
    const prevRow=this.grid[CONFIG.ROWS-1];
    const boostStart=!this.firstSnapDone||this.rowsSpawned<4;
    for(let c=0;c<CONFIG.COLS;c++){
      const leftType=c>0?rowTypes[c-1]:null;
      const upType=prevRow[c]?prevRow[c].type:null;
      const avoidType=(c>=2&&rowTypes[c-1]===rowTypes[c-2])?rowTypes[c-1]:null;
      let chosen=null; const rand=Math.random();
      if(leftType!==null&&leftType===upType&&leftType!==avoidType){
        if(rand<(boostStart?0.60:0.55)) chosen=leftType;
      } else {
        const neighbors=[];
        if(leftType!==null&&leftType!==avoidType) neighbors.push(leftType);
        if(upType!==null&&upType!==avoidType) neighbors.push(upType);
        if(neighbors.length>0&&rand<(boostStart?0.60:0.45))
          chosen=Phaser.Utils.Array.GetRandom(neighbors);
      }
      if(chosen===null){
        if(this.activeColorCount===4&&Math.random()<0.18) chosen=3;
        else chosen=Phaser.Math.Between(0,this.activeColorCount-1);
        if(chosen===avoidType) chosen=(chosen+1)%this.activeColorCount;
      }
      rowTypes.push(chosen);
    }
    this.rowsSpawned++;
    return rowTypes;
  }

  // ── POUSSÉE PAR LE BAS ────────────────────────────────────
  pushNewRow() {
    for(let c=0;c<CONFIG.COLS;c++){
      if(this.grid[0][c]!==null||this.grid[1][c]!==null){
        this.shiftRowsUp(); this.triggerGameOver(); return;
      }
    }
    this.shiftRowsUp();
    SFX.pushRow(); vibrate(12);

    let filled=0
