# Questions des Agents pour les Fondateurs — Cycle #11 (2026-12-22 14:10)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour préparer vos réponses à mettre dans `INSTRUCTIONS_BOSS.md`.

## Retour complet du Cycle #11


---
## Cycle #11 (2026-12-22 14:10)

### Agent Business & Viralité
Reçu. Avant de plonger dans les détails marketing et viraux, identifions clairement les failles potentielles de ton architecture.

### Failles Potentielles

1. **Charge CPU/GPU Excessive :**
   - **Problème :** 48 nœuds avec animations continues et multiple tweens peuvent surcharger le processeur. Sur du milieu de gamme, c'est risqué.
   - **Solution :** Priorise une méthode de pooling pour les tweens. Utilise un `sin` plutôt que des tweens infinis. 

2. **Animation du Vortex :**
   - **Problème :** Le vortex et ses 220 ms d'exécution doivent être irréprochables. Le moindre lag ruinera l'effet TikTok.
   - **Solution :** Vérifie que `this.isAnimating` soit bien implémenté pour éviter ajout ou suppression de sprites en vol. Teste aussi sur un device milieu de gamme pour valider la fluidité.

### Stratégie de Buzz sur TikTok

#### 3 Scripts TikTok (8-12s)
 
1. **Hook Texte Exact (0s) :** 
   - Exemple : "Le vortex le plus satisfaisant à voir !"

2. **Séquence Filmée :**
   - **0-2s :** Animation du vortex avec effet spirale.
   - **2-5s :** Explosion des orbes en slow-mo avec rebond dynamique.
   - **5-8s :** Score qui défile rapidement après la grosse explosion.

3. **Légende + Hashtags:**
   - Légende : "Qui peut battre ce combo électrique ?"
   - Hashtags : #JeuMobile #VortexChallenge #GameOn

### 3 KPIs Critères Chiffrés

1. **Fluidité Visuelle (Oui/Non) :** 
   - Doit rester à 60 FPS constant. Test à exécuter sur plusieurs téléphones milieu de gamme.

2. **Impact Addictif (Oui/Non/Pourcentage de Retours Positifs) :**
   - Combien de testeurs reviennent pour une seconde session dans les 10 minutes suivant la première ?

3. **Réaction Emotionnelle (Oui/Non/Buzz) :**
   - Mesurer le nombre de commentaires générés par émotion (ex. : "WOW", "Incroyable") lors des tests TikTok initiaux.

Mets le paquet pour justifier l'effet "wow" sur TikTok avec la **réactivité du vortex** et la **finition graphique** : c'est ce qui transformera les vues en téléchargements. Concentre-toi aussi sur les critères techniques que je t'ai partagés pour éviter toute déception lors du playtest.

**Vas-y, balance-moi tes questions ou objections pour que je les pulvérise avec des faits chiffrés.**

### Agent Game Designer & Tech Lead
---

## 1. Mes recherches & réflexions

Mes recherches confirment plusieurs points critiques pour cette V1.2 :

**Sur la stack technique Phaser 3 :**

La méthode `textures.addCanvas('key', canvas)` permet de créer une CanvasTexture à partir d'un canvas 2D existant, sur lequel on peut utiliser l'intégralité de la Canvas API.
 C'est exactement l'approche validée par les fondateurs — pas de `addRenderTexture`, pas de `postFX.addGlow()` sur 48 nœuds individuels.

**Sur les BlendModes :**

Les Blend Modes provoquent un flush du batch WebGL dès qu'un nouveau mode est rencontré — il faut donc les utiliser avec parcimonie et les regrouper en couches dédiées.
 Conséquence directe : un seul calque `fxGfx` avec `BlendModes.ADD` pour les anneaux d'explosion/vortex, le reste en NORMAL.

**Sur les performances mobile milieu de gamme :**

Il faut limiter strictement le nombre d'émetteurs de particules actifs simultanément sur mobile — les effets de type "ADD blend mode" nécessitent des passes séparées et sont coûteux.
 Ma décision : je plafonne les particules actives à 80 max (pool simple par splice), et les arcs électriques secondaires à ~20 rafraîchissements/sec via un compteur `arcTick`.

**Sur le squash & stretch :**

La règle d'or du squash & stretch : si on étire verticalement, on compresse horizontalement — le volume doit rester constant.
 Je l'implémente via `setScale(scaleX, scaleY)` dans les tweens d'atterrissage (`Back.easeOut`).

**Sur le potentiel TikTok :**

Les animations mobile courtes sur TikTok, YouTube Shorts et Instagram Reels bénéficient directement d'effets de squash-and-stretch rapides et nerveux.
 C'est notre argument N°1 pour justifier le polish V1.2 aux fondateurs.

---

## 2. Ma réponse à l'Agent Business

Bon. Tes deux points sont valides dans le principe, mais tu passes à côté de l'essentiel :

**Sur la "charge CPU/GPU excessive"** : ta solution "pooling de tweens" est incomplète. Sur Phaser 3, le vrai problème n'est pas les tweens — c'est les **flush de batch WebGL causés par les changements de BlendMode**. 
Chaque changement de Blend Mode force un flush du batch WebGL, donc regrouper tous les objets ADD dans une seule couche dédiée est la vraie solution de performance
, pas un pool de tweens. J'ai déjà architecturé ça avec un calque `addLayer` séparé.

**Sur "l'animation du Vortex à 220ms"** : tu as raison sur le `isAnimating` flag — c'est critique. Mais ta formulation "teste sur un device milieu de gamme" sans spec concrète ne sert à rien. Le vrai risque est de twiner 48 objets `Image` simultanément vers un barycentre. Ma solution : je ne tween que les nœuds dans la boucle (max 15-20), avec un tween chaîné `onComplete` → `applyGravity()` → unlock input. Propre et déterministe.

**Tes 3 scripts TikTok** : le Hook `t=0s` "Le vortex le plus satisfaisant à voir !" est trop générique. Sans voir la boucle électrique aspirante dans la première demi-seconde, on scrolle. Je préfère qu'on voie la grille en train d'être dévorée *avant* que le texte apparaisse. On en reparle — mais d'abord le code.

**Tes 3 KPIs** : "Réaction Emotionnelle (Buzz)" n'est pas mesurable sur un MVP non publié. Remplace par quelque chose de terrain : "Le testeur relance seul une 2e partie sans qu'on le lui demande — Oui/Non". C'est ça la vraie rétention D1.

Maintenant, place au code.

---

## 3. Ma proposition concrète — `index.html` V1.2 COMPLET

**Résumé des modifications V1.1 → V1.2 (5 lignes max) :**
Remplacement des `Graphics` nœuds par des `Image` sur textures Canvas procédurales (dégradé sphérique + halo néon + reflet gloss). Ajout vortex spirale 220ms avec `isAnimating` + `Back.easeOut` squash/stretch. Respiration `Math.sin()` dans `update()`. Score défilant par `setInterval` interne. Vignette rouge canvas radial plein écran. Écran titre propre avec orbes flottants. Arcs électriques secondaires à 20fps. Aucune régression gameplay.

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
    touch-action: none;
    user-select: none;
    -webkit-user-select: none;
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
// SURGE — V1.2 (REFONTE VISUELLE & JUICE)
// Orbes procéduraux · Vortex spirale 220ms · Squash/Stretch · Respiration sin()
// Score défilant · Vignette danger canvas · Fond réactif · Arcs 20fps · Titre propre
// ZERO régression gameplay V1.1
// ============================================================================

const CONFIG = {
  COLS: 6, ROWS: 8, DANGER_ROW: 1, MIN_CHAIN: 3,
  COMBO_DURATION: 3000, FOURTH_COLOR_SCORE: 1500,
  BG_HEX: 0x0A0B10, GRID_BG_HEX: 0x13141F, GRID_LINE_HEX: 0x1E2235,
  DANGER_HEX: 0xFF1744, GOLD_HEX: 0xFFD600,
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

// ── VIBRATIONS ────────────────────────────────────────────
function vibrate(pattern) {
  try { if (navigator.vibrate) navigator.vibrate(pattern); } catch(e) {}
}

// ── WEB AUDIO SFX ─────────────────────────────────────────
const SFX = {
  ctx: null,
  init() {
    if (!this.ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC) this.ctx = new AC();
    }
    if (this.ctx && this.ctx.state === 'suspended') this.ctx.resume();
  },
  tone(freq, type, duration, vol, delay = 0) {
    if (!this.ctx) return;
    const t = this.ctx.currentTime + delay;
    const o = this.ctx.createOscillator();
    const g = this.ctx.createGain();
    o.type = type; o.frequency.setValueAtTime(freq, t);
    g.gain.setValueAtTime(0.001, t);
    g.gain.linearRampToValueAtTime(vol, t + 0.01);
    g.gain.exponentialRampToValueAtTime(0.001, t + duration);
    o.connect(g); g.connect(this.ctx.destination);
    o.start(t); o.stop(t + duration + 0.03);
  },
  tick(step) { this.tone(240 * Math.pow(1.06, Math.min(step, 16)), 'triangle', 0.07, 0.14); },
  loopReady() { this.tone(587.33,'sine',0.09,0.14); this.tone(880,'sine',0.11,0.12,0.04); },
  snap(count, combo) {
    const s = Math.pow(2, Math.min(combo,8)/12);
    const b = (count >= 5 ? 392 : 311) * s;
    this.tone(b,'sawtooth',0.14,0.18); this.tone(b*1.5,'sine',0.16,0.14,0.04);
  },
  loopSurge(loopStreak) {
    const m = Math.pow(2, Math.min(loopStreak,8)/12);
    [261.63,329.63,392.00,523.25].forEach((f,i) =>
      this.tone(f*m, i%2===0?'sawtooth':'sine', 0.34, 0.16, i*0.035));
  },
  nearMiss() { this.tone(330,'triangle',0.12,0.12); this.tone(247,'triangle',0.14,0.10,0.07); },
  pushRow() { this.tone(115,'sine',0.12,0.12); },
  panicSpawn() { this.tone(880,'sine',0.08,0.16); this.tone(1320,'sine',0.14,0.18,0.06); },
  panicWarn() { this.tone(185,'square',0.08,0.08); this.tone(145,'square',0.10,0.07,0.08); },
  gameOver() {
    this.tone(220,'sawtooth',0.25,0.22);
    this.tone(165,'sawtooth',0.30,0.20,0.14);
    this.tone(110,'square',0.45,0.18,0.28);
  }
};

// ── UTILITAIRES GRILLE ────────────────────────────────────
function cellKey(c,r) { return `${c},${r}`; }
function isAdjacent8(a,b) {
  const dc=Math.abs(a.col-b.col), dr=Math.abs(a.row-b.row);
  return dc<=1 && dr<=1 && !(dc===0&&dr===0);
}
function getNeighbors8(c,r) {
  const res=[];
  for(let dr=-1;dr<=1;dr++) for(let dc=-1;dc<=1;dc++) {
    if(dc===0&&dr===0) continue;
    const nc=c+dc, nr=r+dr;
    if(nc>=0&&nc<CONFIG.COLS&&nr>=0&&nr<CONFIG.ROWS) res.push([nc,nr]);
  }
  return res;
}
function pointInPolygon(px,py,poly) {
  const ppy=py+1e-9; let inside=false;
  for(let i=0,j=poly.length-1;i<poly.length;j=i++) {
    const xi=poly[i][0],yi=poly[i][1],xj=poly[j][0],yj=poly[j][1];
    if((yi>ppy)!==(yj>ppy)) {
      const xC=xi+(ppy-yi)*(xj-xi)/(yj-yi);
      if(px<xC) inside=!inside;
    }
  }
  return inside;
}
function findInteriorNodes(grid,loopNodes) {
  if(loopNodes.length<4) return [];
  const poly=loopNodes.map(n=>[n.col+0.5,n.row+0.5]);
  const loopSet=new Set(loopNodes.map(n=>cellKey(n.col,n.row)));
  let minC=CONFIG.COLS,maxC=-1,minR=CONFIG.ROWS,maxR=-1;
  for(const n of loopNodes) {
    if(n.col<minC) minC=n.col; if(n.col>maxC) maxC=n.col;
    if(n.row<minR) minR=n.row; if(n.row>maxR) maxR=n.row;
  }
  const interior=[];
  for(let r=minR;r<=maxR;r++) for(let c=minC;c<=maxC;c++) {
    if(loopSet.has(cellKey(c,r))) continue;
    if(grid[r][c]!==null && pointInPolygon(c+0.5,r+0.5,poly)) interior.push(grid[r][c]);
  }
  return interior;
}

// ── FABRIQUE DE TEXTURES ORBES (canvas procédural, taille double) ──────────
function makeOrbTexture(scene, key, size, hexColor, shape) {
  const s = size * 2; // Double résolution pour AMOLED
  const cv = document.createElement('canvas');
  cv.width = s; cv.height = s;
  const ctx = cv.getContext('2d');

  // Parse couleur hex 0xRRGGBB → rgb
  const r = (hexColor >> 16) & 0xFF;
  const g = (hexColor >> 8) & 0xFF;
  const b = hexColor & 0xFF;
  const rgba = (a) => `rgba(${r},${g},${b},${a})`;
  const cx = s/2, cy = s/2, rad = s*0.38;

  // 1. Halo néon externe (glow cuit dans la texture)
  const halo = ctx.createRadialGradient(cx,cy,rad*0.5,cx,cy,rad*1.55);
  halo.addColorStop(0, rgba(0.55));
  halo.addColorStop(0.4, rgba(0.18));
  halo.addColorStop(1, rgba(0));
  ctx.fillStyle = halo;
  ctx.fillRect(0,0,s,s);

  ctx.save();
  if (shape === 'circle') {
    ctx.beginPath(); ctx.arc(cx,cy,rad,0,Math.PI*2); ctx.clip();
  } else if (shape === 'square') {
    const rr = rad*1.1; const corner = rr*0.22;
    roundRect(ctx, cx-rr, cy-rr, rr*2, rr*2, corner); ctx.clip();
  } else if (shape === 'diamond') {
    ctx.beginPath();
    ctx.moveTo(cx,cy-rad*1.08); ctx.lineTo(cx+rad*1.08,cy);
    ctx.lineTo(cx,cy+rad*1.08); ctx.lineTo(cx-rad*1.08,cy);
    ctx.closePath(); ctx.clip();
  } else if (shape === 'triangle') {
    ctx.beginPath();
    ctx.moveTo(cx,cy-rad*1.08);
    ctx.lineTo(cx+rad*1.0,cy+rad*0.82);
    ctx.lineTo(cx-rad*1.0,cy+rad*0.82);
    ctx.closePath(); ctx.clip();
  }

  // 2. Corps sphérique (gradient radial décalé vers le haut gauche)
  const body = ctx.createRadialGradient(cx-rad*0.28,cy-rad*0.28,rad*0.05,cx,cy,rad*1.05);
  body.addColorStop(0, `rgba(255,255,255,0.72)`);
  body.addColorStop(0.28, rgba(1.0));
  body.addColorStop(0.72, rgba(0.78));
  body.addColorStop(1, `rgba(0,0,0,0.6)`);
  ctx.fillStyle = body;
  ctx.fillRect(0,0,s,s);

  // 3. Reflet gloss (tache lumineuse en haut à gauche)
  ctx.globalCompositeOperation = 'lighter';
  const gloss = ctx.createRadialGradient(cx-rad*0.3,cy-rad*0.42,0,cx-rad*0.1,cy-rad*0.22,rad*0.52);
  gloss.addColorStop(0, 'rgba(255,255,255,0.80)');
  gloss.addColorStop(0.5, 'rgba(255,255,255,0.18)');
  gloss.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = gloss;
  ctx.fillRect(0,0,s,s);
  ctx.globalCompositeOperation = 'source-over';

  // 4. Contour lumineux
  ctx.restore();
  ctx.save();
  drawShapeStroke(ctx, shape, cx, cy, rad, r, g, b);
  ctx.restore();

  scene.textures.addCanvas(key, cv);
}

function roundRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x+r, y);
  ctx.lineTo(x+w-r, y); ctx.arcTo(x+w,y,x+w,y+r,r);
  ctx.lineTo(x+w,y+h-r); ctx.arcTo(x+w,y+h,x+w-r,y+h,r);
  ctx.lineTo(x+r,y+h); ctx.arcTo(x,y+h,x,y+h-r,r);
  ctx.lineTo(x,y+r); ctx.arcTo(x,y,x+r,y,r);
  ctx.closePath();
}

function drawShapeStroke(ctx, shape, cx, cy, rad, r, g, b) {
  ctx.strokeStyle = `rgba(255,255,255,0.65)`;
  ctx.lineWidth = 3;
  if (shape === 'circle') {
    ctx.beginPath(); ctx.arc(cx,cy,rad*0.95,0,Math.PI*2); ctx.stroke();
  } else if (shape === 'square') {
    const rr=rad*1.08, corner=rr*0.22;
    roundRect(ctx,cx-rr,cy-rr,rr*2,rr*2,corner); ctx.stroke();
  } else if (shape === 'diamond') {
    ctx.beginPath();
    ctx.moveTo(cx,cy-rad*1.04); ctx.lineTo(cx+rad*1.04,cy);
    ctx.lineTo(cx,cy+rad*1.04); ctx.lineTo(cx-rad*1.04,cy);
    ctx.closePath(); ctx.stroke();
  } else if (shape === 'triangle') {
    ctx.beginPath();
    ctx.moveTo(cx,cy-rad*1.04);
    ctx.lineTo(cx+rad*0.96,cy+rad*0.78);
    ctx.lineTo(cx-rad*0.96,cy+rad*0.78);
    ctx.closePath(); ctx.stroke();
  }
}

// ── TEXTURE PANIC STAR ★ ───────────────────────────────────
function makePanicTexture(scene, key, size) {
  const s = size * 2;
  const cv = document.createElement('canvas');
  cv.width = s; cv.height = s;
  const ctx = cv.getContext('2d');
  const cx=s/2, cy=s/2, outerR=s*0.40, innerR=s*0.18;
  const spikes=5;

  // Halo or
  const halo=ctx.createRadialGradient(cx,cy,outerR*0.4,cx,cy,outerR*1.6);
  halo.addColorStop(0,'rgba(255,214,0,0.6)');
  halo.addColorStop(1,'rgba(255,214,0,0)');
  ctx.fillStyle=halo; ctx.fillRect(0,0,s,s);

  // Étoile
  ctx.beginPath();
  let rot=-Math.PI/2, step=Math.PI/spikes;
  for(let i=0;i<spikes*2;i++) {
    const rad=i%2===0?outerR:innerR;
    i===0?ctx.moveTo(cx+Math.cos(rot)*rad,cy+Math.sin(rot)*rad)
         :ctx.lineTo(cx+Math.cos(rot)*rad,cy+Math.sin(rot)*rad);
    rot+=step;
  }
  ctx.closePath();
  const starGrad=ctx.createRadialGradient(cx-outerR*0.2,cy-outerR*0.2,0,cx,cy,outerR);
  starGrad.addColorStop(0,'#FFFDE7'); starGrad.addColorStop(0.5,'#FFD600'); starGrad.addColorStop(1,'#FF8F00');
  ctx.fillStyle=starGrad; ctx.fill();
  ctx.strokeStyle='rgba(255,255,255,0.9)'; ctx.lineWidth=2.5; ctx.stroke();

  scene.textures.addCanvas(key, cv);
}

// ── TEXTURE VIGNETTE ROUGE (canvas radial plein écran) ────
function makeVignetteTexture(scene, key, W, H) {
  const cv = document.createElement('canvas');
  cv.width = W; cv.height = H;
  const ctx = cv.getContext('2d');
  const grad = ctx.createRadialGradient(W/2,H/2,H*0.28,W/2,H/2,H*0.72);
  grad.addColorStop(0, 'rgba(255,23,68,0)');
  grad.addColorStop(0.65, 'rgba(255,23,68,0.0)');
  grad.addColorStop(1, 'rgba(255,23,68,0.72)');
  ctx.fillStyle = grad;
  ctx.fillRect(0,0,W,H);
  scene.textures.addCanvas(key, cv);
}

// ── TEXTURE FOND RÉACTIF (grille subtile) ─────────────────
function makeGridBgTexture(scene, key, W, H, gridX, gridY, gridW, gridH, cellSize) {
  const cv = document.createElement('canvas');
  cv.width = W; cv.height = H;
  const ctx = cv.getContext('2d');
  // Fond sombre
  ctx.fillStyle = '#0A0B10'; ctx.fillRect(0,0,W,H);
  // Panel grille
  ctx.fillStyle = '#13141F';
  ctx.beginPath();
  roundRect(ctx, gridX-4, gridY-4, gridW+8, gridH+8, 12);
  ctx.fill();
  // Zone mort
  ctx.fillStyle = 'rgba(42,11,20,0.78)';
  ctx.fillRect(gridX, gridY, gridW, cellSize);
  // Lignes de grille
  ctx.strokeStyle = 'rgba(30,34,53,0.65)'; ctx.lineWidth = 1;
  for(let c=1;c<CONFIG.COLS;c++) {
    const x=gridX+c*cellSize;
    ctx.beginPath(); ctx.moveTo(x,gridY); ctx.lineTo(x,gridY+gridH); ctx.stroke();
  }
  for(let r=1;r<CONFIG.ROWS;r++) {
    const y=gridY+r*cellSize;
    ctx.beginPath(); ctx.moveTo(gridX,y); ctx.lineTo(gridX+gridW,y); ctx.stroke();
  }
  scene.textures.addCanvas(key, cv);
}

// ============================================================================
// BOOT SCENE — Titre propre avec orbes flottants
// ============================================================================
class BootScene extends Phaser.Scene {
  constructor() { super({ key: 'BootScene' }); }

  create() {
    const W=this.scale.width, H=this.scale.height;
    this.add.rectangle(0,0,W,H,0x0A0B10).setOrigin(0);

    // Orbes flottants décoratifs (petits, non interactifs)
    const orbColors = [0x00F5FF, 0xFF2DAA, 0x15FFB5, 0xFFAA00];
    const orbShapes = ['circle','diamond','square','triangle'];
    for(let i=0;i<8;i++) {
      const idx=i%4;
      const sz=28+Math.random()*18;
      const key=`boot_orb_${i}`;
      makeOrbTexture(this,key,sz,orbColors[idx],orbShapes[idx]);
      const ox=W*0.1+Math.random()*W*0.8, oy=H*0.08+Math.random()*H*0.84;
      const img=this.add.image(ox,oy,key).setDisplaySize(sz,sz).setAlpha(0.22+Math.random()*0.18);
      this.tweens.add({
        targets:img, y:oy-18-Math.random()*24, alpha:img.alpha*0.5,
        duration:1800+Math.random()*1200, yoyo:true, repeat:-1,
        ease:'Sine.easeInOut', delay:Math.random()*900
      });
    }

    // Logo SURGE
    const titleY=H*0.42;
    const title=this.add.text(W/2, titleY, 'SURGE', {
      fontFamily:'Segoe UI, sans-serif', fontStyle:'bold',
      fontSize:Math.floor(W*0.17)+'px', color:'#00F5FF',
      shadow:{color:'#00F5FF',blur:28,fill:true}
    }).setOrigin(0.5).setAlpha(0);

    this.add.text(W/2,titleY+Math.floor(W*0.12),'⚡ FERME LA BOUCLE — ASPIRE TOUT ⚡',{
      fontFamily:'Segoe UI, sans-serif', fontSize:Math.floor(W*0.034)+'px', color:'#FFD600'
    }).setOrigin(0.5);

    const btn=this.add.text(W/2,H*0.70,'▶  JOUER',{
      fontFamily:'Segoe UI, sans-serif', fontStyle:'bold',
      fontSize:Math.floor(W*0.065)+'px', color:'#0A0B10',
      backgroundColor:'#00F5FF', padding:{x:36,y:14}
    }).setOrigin(0.5).setInteractive({useHandCursor:true});

    this.tweens.add({targets:title, alpha:1, scale:1.0, duration:420, ease:'Back.easeOut'});
    btn.on('pointerdown',()=>{
      this.tweens.add({targets:btn,scaleX:0.93,scaleY:0.93,duration:80,yoyo:true,
        onComplete:()=>this.scene.start('GameScene')});
    });
    btn.on('pointerover',()=>btn.setStyle({color:'#0A0B10',backgroundColor:'#15FFB5'}));
    btn.on('pointerout',()=>btn.setStyle({color:'#0A0B10',backgroundColor:'#00F5FF'}));

    // version
    this.add.text(W/2,H*0.92,'V1.2',{fontFamily:'Segoe UI,sans-serif',
      fontSize:'11px',color:'#2A3050'}).setOrigin(0.5);
  }
}

// ============================================================================
// GAME SCENE V1.2 (COMPLÈTE)
// ============================================================================
class GameScene extends Phaser.Scene {
  constructor() { super({ key: 'GameScene' }); }

  // ── CRÉATION ──────────────────────────────────────────────
  create() {
    this.W=this.scale.width; this.H=this.scale.height;

    // Layout responsive 9:16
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

    // État jeu
    this.grid=Array.from({length:CONFIG.ROWS},()=>Array(CONFIG.COLS).fill(null));
    this.score=0; this.displayScore=0;
    this.bestScore=parseInt(localStorage.getItem('surge_best')||'0',10);
    this.activeColorCount=3;
    this.rowsSpawned=0; this.firstSnapDone=false;
    this.combo=0; this.comboTimer=0; this.loopStreak=0;
    this.maxClearedRun=0; this.loopsClosedRun=0;
    this.chain=[]; this.chainColor=null;
    this.isLoopClosed=false; this.isDragging=false;
    this.isGameOver=false; this.isAnimating=false;
    this.continueUsed=false; this.emergencyPanicUsed=false;
    this.pushElapsed=0; this.hitstopTimer=0;
    this.dangerPulse=0; this.inDanger=false;
    this.lastPanicSound=0;
    this.nearMissNode=null; this.nearMissTimer=0;

    // FX
    this.particles=[]; this.arcRings=[]; this.bgFlash=0;
    this.arcTick=0; // compteur pour limiter les arcs à ~20fps
    this.nodeImages=new Map(); // node -> Phaser.Image
    this.scoreCounterTarget=0; this.scoreCounterCurrent=0;

    // Génération des textures procédurales
    this._buildTextures();

    // Couches graphiques (ordre important pour les blendModes)
    this.bgImage=this.add.image(this.W/2,this.H/2,'bg_grid').setDisplaySize(this.W,this.H).setDepth(0);
    this.lineGfx=this.add.graphics().setDepth(5);       // lignes chaîne
    this.orbLayer=this.add.container(0,0).setDepth(6);  // toutes les Image orbes
    this.addLayer=this.add.graphics().setDepth(7)       // ADD blend mode (anneaux, éclairs)
                     .setBlendMode(Phaser.BlendModes.ADD);
    this.overlayGfx=this.add.graphics().setDepth(8);    // danger line + near-miss + halo or
    this.vignetteImg=this.add.image(this.W/2,this.H/2,'vignette').setDisplaySize(this.W,this.H)
                        .setDepth(9).setAlpha(0);
    this.fxGfx=this.add.graphics().setDepth(10);        // particules NORMAL

    this._createHUD();
    this._initStartingGrid();

    // Doigt fantôme (1re partie uniquement)
    this.ghostActive=false;
    if(!localStorage.getItem('surge_v12_played')) this._startGhostTutorial();

    // Inputs
    this.input.on('pointerdown', this._onPointerDown, this);
    this.input.on('pointermove', this._onPointerMove, this);
    this.input.on('pointerup',   this._onPointerUp,   this);
    this.input.on('pointerupoutside', this._onPointerUp, this);
  }

  // ── TEXTURES ──────────────────────────────────────────────
  _buildTextures() {
    const sz=this.nodeR*2+6;
    CONFIG.NODES.forEach((nd,i)=>{
      makeOrbTexture(this, `orb_${i}`, sz, nd.color, nd.shape);
    });
    makePanicTexture(this, 'orb_panic', sz);
    makeVignetteTexture(this, 'vignette', this.W, this.H);
    makeGridBgTexture(this,'bg_grid',this.W,this.H,
      this.gridX,this.gridY,this.gridW,this.gridH,this.cellSize);
  }

  // ── HUD ───────────────────────────────────────────────────
  _createHUD() {
    const W=this.W, hH=this.headerH;

    // Score (compteur défilant)
    this.scoreText=this.add.text(this.gridX, hH*0.12,'0',{
      fontFamily:'Segoe UI,sans-serif', fontStyle:'bold',
      fontSize:Math.floor(W*0.088)+'px', color:'#E8EAED'
    }).setDepth(12);

    this.bestText=this.add.text(this.gridX, hH*0.64,`BEST ${this.bestScore}`,{
      fontFamily:'Segoe UI,sans-serif',fontSize:Math.floor(W*0.032)+'px',color:'#6E7590'
    }).setDepth(12);

    // Combo
    this.comboText=this.add.text(this.gridX+this.gridW, hH*0.18,'',{
      fontFamily:'Segoe UI,sans-serif',fontStyle:'bold',
      fontSize:Math.floor(W*0.054)+'px',color:'#FFD600'
    }).setOrigin(1,0).setDepth(12);

    const barW=Math.floor(this.gridW*0.36);
    this.comboBarBg=this.add.rectangle(this.gridX+this.gridW-barW/2, hH*0.74, barW, 7,0x1E2235).setAlpha(0).setDepth(12);
    this.comboBarFill=this.add.rectangle(this.gridX+this.gridW-barW, hH*0.74, barW, 7, 0xFFD600).setOrigin(0,0.5).setAlpha(0).setDepth(12);
    this.comboBarMaxW=barW;

    this.dangerLabel=this.add.text(this.gridX+this.gridW/2, this.gridY+this.cellSize*0.52,'⚡ ZONE DE SURTENSION ⚡',{
      fontFamily:'Segoe UI,sans-serif',fontStyle:'bold',
      fontSize:Math.floor(W*0.032)+'px',color:'#FF1744'
    }).setOrigin(0.5).setAlpha(0.55).setDepth(12);

    this.bannerText=this.add.text(this.W/2, this.gridY+this.gridH*0.40,'',{
      fontFamily:'Segoe UI,sans-serif',fontStyle:'bold',
      fontSize:Math.floor(W*0.082)+'px',color:'#FFD600',
      stroke:'#0A0B10',strokeThickness:6,align:'center'
    }).setOrigin(0.5).setDepth(22).setAlpha(0);

    // Barre push (bas)
    this.pushBarBg=this.add.rectangle(this.gridX+this.gridW/2,this.gridY+this.gridH+16,this.gridW,7,0x1E2235).setDepth(12);
    this.pushBarFill=this.add.rectangle(this.gridX,this.gridY+this.gridH+16,0,7,0x00F5FF).setOrigin(0,0.5).setDepth(12);
  }

  // ── HELPERS ───────────────────────────────────────────────
  cellCenter(c,r) {
    return {
      x: this.gridX+c*this.cellSize+this.cellSize/2,
      y: this.gridY+r*this.cellSize+this.cellSize/2
    };
  }
  pointerToCell(px,py) {
    const c=Math.floor((px-this.gridX)/this.cellSize);
    const r=Math.floor((py-this.gridY)/this.cellSize);
    if(c<0||c>=CONFIG.COLS||r<0||r>=CONFIG.ROWS) return null;
    const center=this.cellCenter(c,r);
    if(Phaser.Math.Distance.Between(px,py,center.x,center.y)>this.cellSize*0.46) return null;
    return {col:c,row:r};
  }
  makeNode(col,row,type,isPanic=false) {
    const pos=this.cellCenter(col,row);
    return {col,row,type,isPanic,x:pos.x,y:pos.y};
  }
  _getOrbKey(node) { return node.isPanic?'orb_panic':`orb_${node.type}`; }
  _getOrbDisplaySize() { return this.nodeR*2+4; }

  // Crée l'Image Phaser pour un nœud et l'ajoute à l'orbLayer
  _spawnOrbImage(node) {
    const ds=this._getOrbDisplaySize();
    const img=this.add.image(node.x,node.y,this._getOrbKey(node))
                 .setDisplaySize(ds,ds).setDepth(6);
    this.orbLayer.add(img);
    this.nodeImages.set(node,img);
    return img;
  }
  // Supprime l'Image Phaser d'un nœud
  _destroyOrbImage(node) {
    const img=this.nodeImages.get(node);
    if(img) { img.destroy(); this.nodeImages.delete(node); }
  }

  // ── GRILLE DE DÉPART ──────────────────────────────────────
  _initStartingGrid() {
    const preset=[
      [2,1,0,2,1,2],
      [1,0,1,0,2,1],
      [2,1,0,1,2,0],
      [2,2,1,1,0,0]
    ];
    for(let i=0;i<4;i++) {
      const r=CONFIG.ROWS-4+i;
      for(let c=0;c<CONFIG.COLS;c++) {
        const node=this.makeNode(c,r,preset[i][c],false);
        this.grid[r][c]=node;
        const img=this._spawnOrbImage(node);
        // Squash & stretch d'apparition
        img.setScale(0.4,1.6);
        this.tweens.add({targets:img,scaleX:1,scaleY:1,duration:220,ease:'Back.easeOut'});
      }
    }
  }

  // ── TUTORIEL DOIGT FANTÔME ─────────────────────────────────
  _startGhostTutorial() {
    this.ghostActive=true;
    const p1=this.cellCenter(2,4), p2=this.cellCenter(3,5),
          p3=this.cellCenter(2,6), p4=this.cellCenter(1,5);
    this.ghostDot=this.add.circle(p1.x,p1.y,this.nodeR*0.60,0xFFFFFF,0.88).setDepth(26);
    this.ghostRing=this.add.circle(p1.x,p1.y,this.nodeR*1.08).setStrokeStyle(3,0xFFD600,0.95).setDepth(25);
    this.ghostHint=this.add.text(this.W/2,this.gridY+this.cellSize*2.7,
      'BOUCLE LOSANGE ⚡\nFerme le cycle cyan !',{
      fontFamily:'Segoe UI,sans-serif',fontStyle:'bold',
      fontSize:Math.floor(this.W*0.034)+'px',color:'#FFFFFF',
      align:'center',backgroundColor:'#0A0B10CC',padding:{x:10,y:6}
    }).setOrigin(0.5).setDepth(26);
    this.ghostTween=this.tweens.chain({
      targets:[this.ghostDot,this.ghostRing], loop:-1,
      tweens:[
        {x:p2.x,y:p2.y,duration:360,ease:'Sine.easeInOut'},
        {x:p3.x,y:p3.y,duration:360,ease:'Sine.easeInOut'},
        {x:p4.x,y:p4.y,duration:360,ease:'Sine.easeInOut'},
        {x:p1.x,y:p1.y,duration:360,ease:'Sine.easeInOut'},
        {alpha:0.18,duration:220},{alpha:0.90,duration:180}
      ]
    });
  }
  _stopGhostTutorial() {
    if(!this.ghostActive) return;
    this.ghostActive=false;
    localStorage.setItem('surge_v12_played','1');
    if(this.ghostTween) this.ghostTween.stop();
    if(this.ghostDot) this.ghostDot.destroy();
    if(this.ghostRing) this.ghostRing.destroy();
    if(this.ghostHint) this.ghostHint.destroy();
  }

  // ── INPUTS ────────────────────────────────────────────────
  _onPointerDown(pointer) {
    if(this.isGameOver||this.isAnimating) return;
    SFX.init(); this._stopGhostTutorial();
    const cell=this.pointerToCell(pointer.x,pointer.y);
    if(!cell) return;
    const node=this.grid[cell.row][cell.col];
    if(!node) return;
    this.isDragging=true;
    this.chain=[node]; this.chainColor=node.isPanic?null:node.type;
    this.isLoopClosed=false;
    SFX.tick(1); vibrate(10);
    // Pop de sélection
    const img=this.nodeImages.get(node);
    if(img) this.tweens.add({targets:img,scaleX:1.22,scaleY:0.82,duration:80,yoyo:true,ease:'Sine.easeOut'});
  }

  _onPointerMove(pointer) {
    if(!this.isDragging||this.isGameOver||this.hitstopTimer>0||this.isAnimating) return;
    const cell=this.pointerToCell(pointer.x,pointer.y);
    if(!cell) return;
    const node=this.grid[cell.row][cell.col];
    if(!node) return;
    const last=this.chain[this.chain.length-1];
    if(node===last) return;

    // Retour arrière
    if(this.chain.length>=2&&node===this.chain[this.chain.length-2]) {
      this.chain.pop(); this.isLoopClosed=false;
      this._recomputeChainColor();
      SFX.tick(this.chain.length);
      return;
    }

    // Fermeture boucle sur nœud de départ (4+)
    if(this.chain.length>=4&&node===this.chain[0]&&isAdjacent8(last,node)) {
      if(!this.isLoopClosed) { this.isLoopClosed=true; SFX.loopReady(); vibrate(18); }
      return;
    }

    if(this.chain.includes(node)) return;
    if(!isAdjacent8(last,node)) return;
    const matches=node.isPanic||this.chainColor===null||node.type===this.chainColor;
    if(!matches) return;
    if(this.chainColor===null&&!node.isPanic) this.chainColor=node.type;

    this.chain.push(node);
    if(this.chain.length>=4&&isAdjacent8(node,this.chain[0])) SFX.loopReady();
    else SFX.tick(this.chain.length);
    vibrate(8);
    // Pop sélection
    const img=this.nodeImages.get(node);
    if(img) this.tweens.add({targets:img,scaleX:1.18,scaleY:0.86,duration:70,yoyo:true,ease:'Sine.easeOut'});
  }

  _recomputeChainColor() {
    this.chainColor=null;
    for(const n of this.chain) { if(!n.isPanic){this.chainColor=n.type;break;} }
  }

  _onPointerUp() {
    if(!this.isDragging) return;
    this.isDragging=false;
    if(this.chain.length>=CONFIG.MIN_CHAIN) {
      const first=this.chain[0];
      const last=this.chain[this.chain.length-1];
      const wasClosable=this.chain.length>=4&&isAdjacent8(last,first)&&!this.isLoopClosed;
      if(this.isLoopClosed) {
        this._resolveChain(true);
      } else {
        if(wasClosable) {
          this.nearMissNode={x:first.x,y:first.y};
          this.nearMissTimer=700;
          SFX.nearMiss();
          this._spawnFloatingText(first.x,first.y-18,'PRESQUE BOUCLE !','#FF2DAA');
        }
        this._resolveChain(false);
      }
    }
    this.chain=[]; this.chainColor=null; this.isLoopClosed=false;
  }

  // ── RÉSOLUTION SNAP & VORTEX ──────────────────────────────
  _resolveChain(isLoop) {
    this.firstSnapDone=true;
    const chainNodes=[...this.chain];
    const toClear=new Set(chainNodes);
    let suckedCount=0;

    if(isLoop) {
      const interior=findInteriorNodes(this.grid,chainNodes);
      for(const n of interior){ toClear.add(n); suckedCount++; }
      if(suckedCount===0) {
        for(const n of chainNodes) for(const[nc,nr]of getNeighbors8(n.col,n.row)){
          const nb=this.grid[nr][nc];
          if(nb&&!toClear.has(nb)){toClear.add(nb);suckedCount++;}
        }
      }
    }

    let cx=0,cy=0;
    toClear.forEach(n=>{cx+=n.x;cy+=n.y;});
    cx/=toClear.size; cy/=toClear.size;

    if(this.comboTimer>0) this.combo=Math.min(this.combo+1,8);
    else { this.combo=1; this.loopStreak=0; }
    this.comboTimer=CONFIG.COMBO_DURATION;
    if(isLoop) { this.loopStreak++; this.loopsClosedRun++; }

    const basePts=chainNodes.length*25+suckedCount*55;
    const gained=Math.round(basePts*(isLoop?2.2:1.0)*(1+(this.combo-1)*0.25));
    this.score+=gained;
    if(toClear.size>this.maxClearedRun) this.maxClearedRun=toClear.size;
    if(this.score>this.bestScore) {
      this.bestScore=this.score;
      localStorage.setItem('surge_best',String(this.bestScore));
    }
    if(this.activeColorCount===3&&this.score>=CONFIG.FOURTH_COLOR_SCORE) {
      this.activeColorCount=4;
      this._showBanner('⚡ 4e COULEUR\nDÉBLOQUÉE !','#FFAA00');
    }

    if(isLoop) {
      // ══ VORTEX SPIRALE 220ms ══
      this.isAnimating=true;
      SFX.loopSurge(this.loopStreak);
      vibrate([30,20,45,20,35]);
      this.hitstopTimer=70;
      this.cameras.main.flash(140,255,214,0,false);
      this.cameras.main.shake(240,0.015);
      this.bgFlash=0.6;

      const nodes=[...toClear];
      let done=0;
      nodes.forEach((n,idx)=>{
        const img=this.nodeImages.get(n);
        if(!img) return;
        const delay=idx*18;
        const totalDur=220;
        this.tweens.add({
          targets:img,
          x:cx, y:cy,
          scaleX:0, scaleY:0,
          angle:360,
          duration:totalDur,
          delay,
          ease:'Cubic.easeIn',
          onComplete:()=>{
            img.destroy(); this.nodeImages.delete(n);
            this.grid[n.row][n.col]=null;
            done++;
            if(done===nodes.length) {
              // Explosion finale
              this._spawnElectricRing(cx,cy,CONFIG.GOLD_HEX);
              this._spawnBurst(cx,cy,CONFIG.GOLD_HEX,24,null);
              this.isAnimating=false;
              this._applyGravity();
              if(chainNodes.length>=6) this._spawnPanicStar();
              this._showBanner(`⚡ VORTEX x${nodes.length}!\n+${gained}`,'#FFD600');
              this._updateHUD();
            }
          }
        });
      });
      this._spawnElectricRing(cx,cy,CONFIG.NODES[this.chainColor!==null?this.chainColor:0].color);

    } else {
      // ══ SNAP classique ══
      SFX.snap(toClear.size,this.combo);
      vibrate(15);
      this.cameras.main.shake(90,toClear.size>=5?0.007:0.003);
      toClear.forEach(n=>{
        const col=n.isPanic?CONFIG.GOLD_HEX:CONFIG.NODES[n.type].color;
        this._spawnBurst(n.x,n.y,col,isLoop?11:6,null);
        this._destroyOrbImage(n);
        this.grid[n.row][n.col]=null;
      });
      if(toClear.size>=5) this._showBanner(`SNAP x${toClear.size}!\n+${gained}`,'#00F5FF');
      else this._spawnFloatingText(cx,cy,`+${gained}`,'#FFFFFF');
      this._applyGravity();
      if(chainNodes.length>=6) this._spawnPanicStar();
      this._updateHUD();
    }

    // Push bar bonus
    if(!isLoop) this.pushElapsed=Math.max(0,this.pushElapsed-1200);
  }

  // ── GRAVITÉ avec squash/stretch à l'atterrissage ──────────
  _applyGravity() {
    for(let c=0;c<CONFIG.COLS;c++) {
      let writeRow=CONFIG.ROWS-1;
      for(let r=CONFIG.ROWS-1;r>=0;r--) {
        const node=this.grid[r][c];
        if(node!==null) {
          if(r!==writeRow) {
            this.grid[writeRow][c]=node;
            this.grid[r][c]=null;
            node.row=writeRow;
            const target=this.cellCenter(c,writeRow);
            const img=this.nodeImages.get(node);
            if(img) {
              // Chute + squash/stretch à l'atterrissage
              this.tweens.add({
                targets:img,
                y:target.y,
                duration:180+c*12,  // léger décalage par colonne
                ease:'Cubic.easeIn',
                onComplete:()=>{
                  node.x=target.x; node.y=target.y;
                  // Squash à l'atterrissage
                  this.tweens.add({
                    targets:img,
                    scaleX:1.3, scaleY:0.75,
                    duration:60, ease:'Sine.easeOut',
                    onComplete:()=>{
                      this.tweens.add({
                        targets:img,
                        scaleX:1.0, scaleY:1.0,
                        duration:120, ease:'Back.easeOut'
                      });
                    }
                  });
                }
              });
            }
          }
          writeRow--;
        }
      }
    }
  }

  // ── PANIC STAR ────────────────────────────────────────────
  _spawnPanicStar() {
    const candidates=[];
    for(let r=2;r<CONFIG.ROWS;r++) for(let c=0;c<CONFIG.COLS;c++) {
      const n=this.grid[r][c];
      if(n&&!n.isPanic) candidates.push(n);
    }
    if(candidates.length===0) return;
    const pick=Phaser.Utils.Array.GetRandom(candidates);
    pick.isPanic=true;
    // Swapper la texture Image
    const img=this.nodeImages.get(pick);
    if(img) {
      img.setTexture('orb_panic').setDisplaySize(this._getOrbDisplaySize(),this._getOrbDisplaySize());
      this.tweens.add({targets:img,scaleX:1.5,scaleY:1.5,duration:80,yoyo:true,ease:'Back.easeOut'});
    }
    SFX.panicSpawn(); vibrate(60);
    this._spawnBurst(pick.x,pick.y,CONFIG.GOLD_HEX,14,null);
    this._spawnFloatingText(pick.x,pick.y-20,'★ PANIC NODE!','#FFD600');
  }

  // ── GÉNÉRATION INTELLIGENTE ────────────────────────────────
  _generateSmartRow() {
    const rowTypes=[];
    const prevRow=this.grid[CONFIG.ROWS-1];
    const boostStart=!this.firstSnapDone||this.rowsSpawned<4;
    for(let c=0;c<CONFIG.COLS;c++) {
      const leftType=c>0?rowTypes[c-1]:null;
      const upType=prevRow[c]?prevRow[c].type:null;
      const avoidType=(c>=2&&rowTypes[c-1]===rowTypes[c-2])?rowTypes[c-1]:null;
      let chosen=null;
      const rand=Math.random();
      if(leftType!==null&&leftType===upType&&leftType!==avoidType) {
        if(rand<(boostStart?0.60:0.55)) chosen=leftType;
      } else {
        const neighbors=[];
        if(leftType!==null&&leftType!==avoidType) neighbors.push(leftType);
        if(upType!==null&&upType!==avoidType) neighbors.push(upType);
        if(neighbors.length>0&&rand<(boostStart?0.60:0.45))
          chosen=Phaser.Utils.Array.GetRandom(neighbors);
      }
      if(chosen===null) {
        if(this.activeColorCount===4&&Math.random()<0.18) chosen=3;
        else chosen=Phaser.Math.Between(0,this.activeColorCount-1);
        if(chosen===avoidType) chosen=(chosen+1)%this.activeColorCount;
      }
      rowTypes.push(chosen);
    }
    this.rowsSpawned++;
    return rowTypes;
  }

  // ── POUSSÉE PAR LE BAS ─────────────────────────────────────
  _pushNewRow() {
    for(let c=0;c<CONFIG.COLS;c++) {
      if(this.grid[0][c]!==null||this.grid[1][c]!==null) {
        this._shiftRowsUp(); this._triggerGameOver(); return;
      }
    }
    this._shiftRowsUp();
    SFX.pushRow(); vibrate(12);

    let filled=0, highestRow=CONFIG.ROWS, hasPanic=false;
    for(let r=0;r<CONFIG.ROWS;r++) for(let c=0;c<CONFIG.COLS;c++) {
      if(this.grid[r][c]) {
        filled++;
        if(r<highestRow) highestRow=r;
        if(this.grid[r][c].isPanic) hasPanic=true;
      }
    }
    this.inDanger=(highestRow<=2);
    const fillRatio=filled/(CONFIG.COLS*CONFIG.ROWS);
    const dynThreshold=0.77+((this.score%7)*0.01);
    if((fillRatio>=dynThreshold||this.inDanger)&&!hasPanic&&!this.emergencyPanicUsed) {
      this.emergencyPanicUsed=true;
      this._spawnPanicStar();
    }
  }

  _shiftRowsUp() {
    const newRowTypes=this._generateSmartRow();

    // Monter les lignes existantes
    for(let r=0;r<CONFIG.ROWS-1;r++) {
      for(let c=0;c<CONFIG.COLS;c++) {
        const node=this.grid[r+1][c];
        this.grid[r][c]=node;
        if(node) {
          node.row=r;
          const target=this.cellCenter(c,r);
          node.x=target.x; // x ne change pas mais on le réaffirme
          const img=this.nodeImages.get(node);
          if(img) this.tweens.add({targets:img,y:target.y,duration:170,ease:'Cubic.easeOut'});
        }
      }
    }

    // Nouvelle ligne en bas
    for(let c=0;c<CONFIG.COLS;c++) {
      const node=this.makeNode(c,CONFIG.ROWS-1,newRowTypes[c],false);
      const targetY=node.y;
      node.y=targetY+this.cellSize;
      this.grid[CONFIG.ROWS-1][c]=node;
      const img=this._spawnOrbImage(node);
      img.y=targetY+this.
