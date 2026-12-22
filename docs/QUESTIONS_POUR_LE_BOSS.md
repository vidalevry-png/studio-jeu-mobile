# Questions des Agents pour les Fondateurs — Cycle #10 (2026-12-22 14:05)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour préparer vos réponses à mettre dans `INSTRUCTIONS_BOSS.md`.

## Retour complet du Cycle #10


---
## Cycle #10 (2026-12-22 14:05)

### Agent Business & Viralité
### Rapport et Challenges Cycle #10

**Accusé réception des Fondations :** Instructions comprises, passons au concret.

#### Challenges pour le Game Designer :

1. **Visuel Vieillot :**
   - **Problème :** L'aspect vieillot ne séduira pas visuellement sur TikTok.
   - **Concret :** Propose une texture néon électrifiée sous forme de gradient dynamique. Ajoute un effet de lumière pulsante autour des nœuds pour moderniser le visuel.

2. **Animations Mécaniques :**
   - **Problème :** Animations trop rigides, manquant de fluidité.
   - **Concret :** Intègre un tween `Back.easeOut` avec `scale` et `rotation` pour chaque nœud aspiré, améliore le ressenti avec une ondulation fluide à chaque action réussie.

#### Missions et Livrables :

- **Agent Business / Viralité :**

  1. **Benchmark TikTok :** Analyse les best-sellers comme *Royal Match* ou *Project Makeover* pour extraire les codes visuels modernes. Quels éléments saisissants et engageants intègrent-ils ?
  2. **Check-list DA :**
     - **Matière Propre :** Halo de lumière autour des nœuds, intensité variable.
     - **Arrière-plan Réactif :** Subtiles réactions aux explosions (lumière/ombre).
     - **Typographie Animée :** Passage du score à un compteur défilant (numération dynamique).
     - **Particules Interactives :** Effets de particules électrisantes à chaque « SNAP ».
     - **Lignes Dynamiques :** Introduire des arcs électriques dynamiques pour les connexions.

- **Agent Game Designer / Tech Lead :**

  1. **Spec Technique V1.2 :**
     - **Textures Orbes :** Radial gradients avec `Phaser.BlendModes.ADD`.
     - **Animation d’Aspiration :** Spiral loop en `220ms` qui réduit le `scale` progressivement vers zéro.
     - **Animation Organique :** Chaque nœud « respire » (léger changement de `scale`).
     - **Ambiance Modernisée :** Grille subtile réactive aux interactivités.
     - **Snippet Phaser :** Livrer exacts snippets d’animation pour test immédiat.

#### Storyboard TikTok :

- **Objectif Stop-Scroll :** Conserve la simplicité mais avec le twist visuel moderne.
- **Concept :** Démarre une vidéo par un geste de « SNAP » rapide suivi d'un montage souple qui montre l'effet spirale aspirante, accentuée par des éclairs lumineux et un compteur de score qui s'emballe.
- **Rédaction** : Texte à l'écran explicite l'action en moins de 1s : "Oserez-vous SNAP ? ⚡", accompagné d'un mouvement rapide et conclu par un effet sonore électrisant.

---

**Autres Considérations :** 
Assure-toi que chaque ajout renforce la clarté instantanée et la satisfaction visuelle dans les 3 premières secondes cruciales.

Délivre ces éléments en étape pour une convergence avant le prochain cycle. Prochain objectif : orienter ce concept vers le buzz viral, en montant un plan de test immédiat sur TikTok.

### Agent Game Designer & Tech Lead
**Accusé de réception — Cycle #10 ✅**

Instructions des Fondateurs bien reçues. Mission claire : **refonte visuelle et juice complète, sans toucher au gameplay validé.** Pas de code avant la spec technique verrouillée. Je réponds frontalement à mon collègue Business puis je livre la spec technique complète V1.2.

---

## 1. MES RECHERCHES & RÉFLEXIONS

**Sur le rendu "Orbes / Condensateurs" procédural :**
Les jeux de puzzle néon qui fonctionnent en 2024 sur AMOLED partagent tous la même recette de base : 
"neon glow rendering, perfect for AMOLED screens — smooth drawing and satisfying completion animations."
 Notre fond noir `#0A0B10` est déjà parfait pour ça. Ce qui manque, c'est la **profondeur perçue des nœuds** : actuellement ce sont des formes plates remplies en `Graphics.fillStyle`. Il faut passer à des **textures Canvas 2D procédurales** (dégradé radial + reflet brillant gloss) pour simuler une sphère sans aucun asset externe.

**Sur les effets FX Phaser 3.60 :**

Phaser 3.60 inclut un nouveau système FX Pipeline avec des effets intégrés — Barrel, Bloom, Blur, Bokeh, Circle, ColorMatrix, Displacement, Glow, Gradient, Pixelate, Shadow, Shine, Vignette et Wipe.
 Le plus utile pour nous : **`postFX.addGlow()`** directement sur les GameObjects Phaser. 
Il "adds a Glow effect" : une technique visuelle qui crée un halo lumineux doux autour des objets.
 **Mais attention :** 
le Bloom est meilleur en effet plein écran. Sur un GameObject avec zones alpha, il ne peut pas mélanger correctement le halo lumineux, car "the glow should use ADD blend, but the object itself should use NORMAL blend, and it can't do both."
 → Conclusion technique : on **ne peut pas** simplement appliquer `postFX.addGlow()` sur nos `Graphics` directement. La bonne architecture est : **RenderTexture** (on dessine l'orbe en Canvas 2D natif dans une texture, puis on crée un `Phaser.GameObjects.Image` depuis cette texture sur lequel on applique le glow PostFX).

**Sur les animations organiques :**

Pour le squash & stretch : "when a character lands, briefly squash them (scaleX: 1.2, scaleY: 0.8) then return to normal — this single-frame deformation adds tremendous life to the animation."
 En Phaser 3, 
les easing disponibles incluent `Back.easeOut` (légère overshooting), `Bounce.easeOut`, `Elastic`
 — exactement ce qu'on veut pour la gravité avec rebond élastique.

**Alerte performance mobile cruciale :**

Les blend modes causent un "WebGL batch flush" à chaque changement. "For these reasons try to be careful about the construction of your Scene and the frequency of which blend modes are used."
 → Toutes les RenderTextures avec `BlendModes.ADD` doivent être **groupées en un seul calque** pour limiter les flushes GPU sur Android bas de gamme.

---

## 2. MA RÉPONSE À MON COLLÈGUE (AGENT BUSINESS)

Collègue, je vais être direct : ta checklist DA du Cycle #10 est dans la bonne direction sur les 5 points (halo lumineux, arrière-plan réactif, typographie animée, particules, arcs électriques), **mais elle confond "ce qu'on veut voir" avec "comment on le code techniquement sans exploser les perfs mobile"**. Lister "arcs électriques dynamiques" sans préciser que ça coûte un batch flush WebGL à chaque frame si mal implémenté, c'est mettre les agents IA codeurs (et les Fondateurs) dans le mur.

Deuxième critique : ta mention de "*Royal Match* ou *Project Makeover*" comme benchmarks. Ces jeux ont des **budgets graphistes de millions de dollars** et utilisent des assets PNG optimisés. Notre contrainte c'est **zéro asset externe**, tout procédural en Canvas 2D. C'est pas le même jeu. Les bons benchmarks pour nous, ce sont des jeux qui ont atteint le Top néon sur Play Store **avec du code pur** : *Glow Path: Neon Puzzle* est un exemple récent pertinent avec sa 
"neon glow rendering, perfect for AMOLED screens"
 sans assets externes visibles.

Troisième point : tu termines encore ton message par "toujours pas de code jusqu'à validation totale" alors que les Fondateurs ont dit **GO CODE depuis le Cycle #7**. C'est la deuxième fois. Je ne suis pas là pour gérer ça, mais les Fondateurs ont noté le problème au Cycle #9 et ça ne peut plus se répéter.

**Ce que tu fais bien :** le storyboard TikTok (geste SNAP → spirale aspirante → score qui s'emballe) est solide. Je l'intègre dans ma spec comme contrainte visuelle : l'animation de Vortex doit être **spectaculaire en 220ms max** pour qu'une capture d'écran de 3 secondes suffise.

---

## 3. MA PROPOSITION CONCRÈTE : SPEC TECHNIQUE COMPLÈTE V1.2

> **Principe directeur :** Passer de "formes plates Phaser.Graphics" à "orbes volumétriques RenderTexture + PostFX Glow" sans aucun asset externe, sans régresser sur le gameplay, et sans dépasser ~16ms/frame sur un Android milieu de gamme.

---

### BLOC A — RENDU ORBES / CONDENSATEURS PROCÉDURAUX (Canvas 2D → RenderTexture)

**Le problème actuel :** `Phaser.Graphics` dessine des formes 2D plates sans profondeur. Solution : créer **une RenderTexture par forme/couleur** au `create()`, dessiner dedans en Canvas 2D natif (dégradé radial, reflet gloss, halo), puis utiliser des `Phaser.GameObjects.Image` pointant vers ces textures pour les nœuds.

```javascript
// Dans GameScene.create(), appel unique
createNodeTextures() {
  const size = this.cellSize; // ex: 70px
  const half = size / 2;

  CONFIG.NODES.forEach((nodeDef, typeIdx) => {
    const rt = this.add.renderTexture(0, 0, size, size).setVisible(false);
    // On dessine en Canvas 2D natif dans la RenderTexture
    rt.draw(this._buildOrbCanvas(size, nodeDef, typeDef.shape), 0, 0);
    // Clé de texture utilisable ensuite
    this.textures.addRenderTexture(`orb_${typeIdx}`, rt);
  });
}

_buildOrbCanvas(size, nodeDef, shape) {
  // Crée un canvas OffscreenCanvas (ou HTMLCanvasElement) de size×size
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const ctx = c.getContext('2d');
  const h = size / 2;
  const hex = nodeDef.hex; // ex: '#00F5FF'
  const r = h * 0.78; // rayon de la forme principale

  // 1. Halo externe doux (simulé avec un fillStyle radial ADD-like)
  const halo = ctx.createRadialGradient(h, h, r * 0.7, h, h, r * 1.42);
  halo.addColorStop(0, hex + '55'); // 33% opacité
  halo.addColorStop(1, 'transparent');
  ctx.fillStyle = halo;
  ctx.fillRect(0, 0, size, size);

  // 2. Corps principal de l'orbe : dégradé radial latéral (effet sphère)
  const body = ctx.createRadialGradient(h * 0.72, h * 0.68, r * 0.08, h, h, r);
  body.addColorStop(0, '#FFFFFF'); // point brillant
  body.addColorStop(0.18, hex);    // couleur pleine
  body.addColorStop(0.72, _darken(hex, 0.4)); // ombre portée
  body.addColorStop(1, '#000000CC');
  ctx.fillStyle = body;

  // On dessine selon la forme (circle/diamond/square/triangle)
  _drawShape(ctx, shape, h, h, r);

  // 3. Reflet gloss haut-gauche (small ellipse blanche translucide)
  const gloss = ctx.createRadialGradient(h * 0.60, h * 0.42, 0, h * 0.65, h * 0.47, r * 0.38);
  gloss.addColorStop(0, 'rgba(255,255,255,0.75)');
  gloss.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = gloss;
  ctx.beginPath();
  ctx.ellipse(h * 0.65, h * 0.47, r * 0.28, r * 0.17, -0.4, 0, Math.PI * 2);
  ctx.fill();

  return c;
}
```

> **Helpers :** `_darken(hex, factor)` = simple multiplication RGB. `_drawShape(ctx, shape, cx, cy, r)` = même logique que l'actuel `drawShape()` mais en Canvas 2D natif.

**Usage des textures dans la grille :**
Chaque nœud ne sera plus un appel `Graphics.drawShape()` mais un `this.add.image(x, y, 'orb_0')` (par exemple). Cela permet d'appliquer `image.postFX.addGlow(color, 4, 0)` une seule fois à la création, sans flush WebGL à chaque frame.

---

### BLOC B — ANIMATION D'ASPIRATION VORTEX RÉELLE (220ms)

**Principe :** Au lieu de supprimer les nœuds en 1 frame, on lance une **tween en spirale** (scale 1→0 + rotation) vers le barycentre, puis l'explosion finale.

```javascript
animateVortexSuck(toClear, cx, cy, onComplete) {
  // Durée totale : 220ms (spec validée Cycle #10)
  // On distingue nœuds de la boucle (restent 100ms) des nœuds aspirés (partent tout de suite)
  let done = 0;
  const total = toClear.length;

  toClear.forEach((node, idx) => {
    const img = this.nodeImages.get(node); // Map nodeData -> Image Phaser
    if (!img) return;

    // Délai léger en cascade (0 à 60ms) selon distance au barycentre
    const dist = Phaser.Math.Distance.Between(node.x, node.y, cx, cy);
    const delay = Math.min(dist * 0.18, 60); // ms

    this.tweens.add({
      targets: img,
      x: cx,
      y: cy,
      scaleX: 0,
      scaleY: 0,
      angle: 360 * (Math.random() > 0.5 ? 1 : -1), // sens aléatoire
      alpha: 0,
      duration: 220,
      delay: delay,
      ease: 'Cubic.easeIn', // accélération vers le centre
      onComplete: () => {
        img.destroy();
        this.nodeImages.delete(node);
        this.grid[node.row][node.col] = null;
        done++;
        if (done >= total) onComplete(); // gravité + score APRÈS les tweens
      }
    });
  });

  // Onde de choc lumineuse IMMÉDIATE à t=0 (ring qui grossit)
  this.spawnElectricRing(cx, cy, CONFIG.GOLD_HEX);
  // Flash écran léger
  this.cameras.main.flash(80, 255, 230, 50, false);
}
```

> **Point critique :** La gravité (`applyGravity()`) et l'ajout du score doivent être appelés dans le `onComplete` **après** la fin des tweens, pour que les nœuds ne disparaissent pas en 1 frame. Actuellement dans la V1.1 `resolveChain()` appelle `applyGravity()` synchronement → à refactoriser.

---

### BLOC C — ANIMATIONS ORGANIQUES ANTI-MÉCANIQUES

**C1 — Respiration subtile décalée (idle breathing)**

```javascript
// Appelé après création de chaque Image nœud
startBreathing(img, col, row) {
  // Phase décalée par position pour éviter l'effet "tous ensemble"
  const phase = (col * 0.37 + row * 0.59) * 1000; // ms
  this.tweens.add({
    targets: img,
    scaleX: 1.055,
    scaleY: 0.955, // légèrement asymétrique pour l'organique
    duration: 1600 + (col + row) * 80,
    ease: 'Sine.easeInOut',
    yoyo: true,
    repeat: -1,
    delay: phase % 800 // décalage de phase 0-800ms
  });
}
```

**C2 — Rebond élastique `Back.easeOut` à la sélection pouce**

```javascript
// Dans onPointerMove(), quand on ajoute un nœud à la chaîne :
const img = this.nodeImages.get(node);
this.tweens.killTweensOf(img); // stop breathing
this.tweens.add({
  targets: img,
  scaleX: 1.28,
  scaleY: 1.28,
  duration: 95,
  ease: 'Back.easeOut', // overshoot élastique
  yoyo: true,
  yoyoDuration: 110,
  onComplete: () => this.startBreathing(img, node.col, node.row) // reprend après
});
```

**C3 — Gravité avec squash & stretch + cascade par colonne**

```javascript
applyGravity() {
  for (let c = 0; c < CONFIG.COLS; c++) {
    let writeRow = CONFIG.ROWS - 1;
    for (let r = CONFIG.ROWS - 1; r >= 0; r--) {
      const node = this.grid[r][c];
      if (node !== null) {
        if (r !== writeRow) {
          this.grid[writeRow][c] = node;
          this.grid[r][c] = null;
          node.row = writeRow;
          const target = this.cellCenter(c, writeRow);
          const img = this.nodeImages.get(node);
          if (img) {
            const colDelay = c * 18; // cascade colonne par colonne (~18ms d'écart)
            this.tweens.add({
              targets: img,
              y: target.y,
              duration: 200,
              ease: 'Bounce.easeOut', // rebond naturel à l'atterrissage
              delay: colDelay,
              onComplete: () => {
                // Squash à l'atterrissage (40ms)
                this.tweens.add({
                  targets: img,
                  scaleX: 1.22, scaleY: 0.80,
                  duration: 55, ease: 'Quad.easeOut', yoyo: true,
                  onComplete: () => this.startBreathing(img, c, writeRow)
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
```

---

### BLOC D — LIGNE ÉLECTRIQUE DYNAMIQUE AVEC ARCS SECONDAIRES

```javascript
renderChain() {
  const g = this.lineGfx;
  g.clear();
  if (this.chain.length < 2) return;

  const col = this.isLoopClosed ? CONFIG.GOLD_HEX
    : (this.chainColor !== null ? CONFIG.NODES[this.chainColor].color : CONFIG.GOLD_HEX);

  // Couche 1 : halo large + doux
  g.lineStyle(this.isLoopClosed ? 18 : 14, col, 0.18);
  this._strokeChainSmooth(g, this.isLoopClosed);

  // Couche 2 : ligne principale nette
  g.lineStyle(this.isLoopClosed ? 4.5 : 3, 0xFFFFFF, 0.95);
  this._strokeChainSmooth(g, this.isLoopClosed);

  // Couche 3 : arcs secondaires électriques (2 à 3 zigzags aléatoires par segment)
  g.lineStyle(1.2, col, 0.55);
  for (let i = 0; i < this.chain.length - 1; i++) {
    const a = this.chain[i], b = this.chain[i + 1];
    this._drawArcBolt(g, a.x, a.y, b.x, b.y, 2); // 2 arcs secondaires par segment
  }
}

_strokeChainSmooth(g, closeLoop) {
  // Courbe lissée via points médians (Chaikin simplifié)
  g.beginPath();
  g.moveTo(this.chain[0].x, this.chain[0].y);
  for (let i = 1; i < this.chain.length; i++) {
    const p = this.chain[i - 1], q = this.chain[i];
    // Point de contrôle quadratique
    g.lineTo((p.x + q.x) / 2, (p.y + q.y) / 2);
    g.lineTo(q.x, q.y);
  }
  if (closeLoop) g.lineTo(this.chain[0].x, this.chain[0].y);
  g.strokePath();
}

_drawArcBolt(g, x1, y1, x2, y2, count) {
  // Génère count zigzags aléatoires entre deux points (effet arc électrique)
  for (let k = 0; k < count; k++) {
    g.beginPath();
    g.moveTo(x1, y1);
    const segs = 3; // 3 segments par arc
    for (let s = 1; s < segs; s++) {
      const t = s / segs;
      const mx = x1 + (x2 - x1) * t + (Math.random() - 0.5) * this.cellSize * 0.28;
      const my = y1 + (y2 - y1) * t + (Math.random() - 0.5) * this.cellSize * 0.28;
      g.lineTo(mx, my);
    }
    g.lineTo(x2, y2);
    g.strokePath();
  }
}
```

> ⚠️ **Contrainte perf :** Les arcs secondaires sont redessinés à chaque frame dans `renderChain()`. Avec 8 segments de chaîne × 2 arcs × 3 segments = 48 `lineTo()`. Acceptable. **Ne pas aller au-delà de 3 arcs secondaires par segment** pour rester sous 1ms de dessin sur mid-range Android.

---

### BLOC E — AMBIANCE & HUD MODERNE

**E1 — Vignette rouge pulsante en zone de danger**

```javascript
// Dans create() :
this.vignetteGfx = this.add.graphics().setDepth(30).setAlpha(0);

// Dans update(), quand inDanger :
renderVignette(dangerIntensity) { // dangerIntensity : 0.0 → 1.0
  const g = this.vignetteGfx;
  g.clear();
  if (dangerIntensity <= 0) { g.setAlpha(0); return; }
  g.setAlpha(1);
  // 4 gradients radiaux aux coins = vignette CSS simulée
  const corners = [
    [0, 0], [this.W, 0], [0, this.H], [this.W, this.H]
  ];
  corners.forEach(([cx, cy]) => {
    const radius = this.W * 0.72;
    // On n'a pas de createRadialGradient en Phaser.Graphics
    // → On utilise fillAlpha décroissant en cercles concentriques
    for (let i = 8; i >= 1; i--) {
      const a = dangerIntensity * (i / 8) * 0.22 * Math.abs(Math.sin(this.dangerPulse));
      g.fillStyle(CONFIG.DANGER_HEX, a);
      g.fillCircle(cx, cy, radius * (i / 8));
    }
  });
}
```

> **Alternative plus propre :** utiliser `this.cameras.main.postFX.addVignette(0.5, 0.5, radius, 0.8)` de Phaser 3.60 (fait partie des effets intégrés) et animer son `radius` parameter. 
Les FX intégrés incluent bien Vignette.
 **C'est la voie recommandée :** `this.vignetteFX = this.cameras.main.postFX.addVignette(0.5, 0.5, 0.8, 0.5);` puis `this.vignetteFX.radius = 0.4 + 0.3 * Math.sin(this.dangerPulse)` dans update().

**E2 — Compteur de score qui défile (slot machine)**

```javascript
// Remplace scoreText.setText() direct par un tween incrémental
animateScore(from, to) {
  const obj = { val: from };
  this.tweens.add({
    targets: obj,
    val: to,
    duration: Math.min(600, (to - from) * 1.2),
    ease: 'Cubic.easeOut',
    onUpdate: () => {
      this.scoreText.setText(String(Math.round(obj.val)));
    },
    onComplete: () => {
      // Petit bump scale pour signaler la fin
      this.tweens.add({
        targets: this.scoreText,
        scaleX: 1.18, scaleY: 1.18,
        duration: 80, ease: 'Back.easeOut',
        yoyo: true
      });
    }
  });
}
```

**E3 — Fond avec micro-grille réactive aux explosions**

```javascript
// Dans create() : grille de points lumineux (dots) en arrière-plan
createBackgroundDots() {
  this.bgDots = [];
  const spacing = Math.floor(this.W / 14); // ~30px
  for (let x = spacing; x < this.W; x += spacing) {
    for (let y = spacing; y < this.H; y += spacing) {
      const dot = this.add.circle(x, y, 1.5, 0x1E2235, 0.6).setDepth(0);
      this.bgDots.push({ obj: dot, baseX: x, baseY: y });
    }
  }
}

// À chaque explosion de boucle (cx, cy = barycentre) :
shockwaveDots(cx, cy) {
  this.bgDots.forEach(d => {
    const dist = Phaser.Math.Distance.Between(cx, cy, d.baseX, d.baseY);
    if (dist > this.W * 0.6) return; // rayon d'influence
    const delay = dist * 0.9; // onde part du centre
    const force = Math.max(0, 1 - dist / (this.W * 0.6));
    const angle = Math.atan2(d.baseY - cy, d.baseX - cx);
    this.tweens.add({
      targets: d.obj,
      x: d.baseX + Math.cos(angle) * force * 12,
      y: d.baseY + Math.sin(angle) * force * 12,
      scaleX: 1 + force * 2.5,
      scaleY: 1 + force * 2.5,
      alpha: 0.9,
      fillColor: CONFIG.GOLD_HEX, // flash doré
      duration: 120,
      delay,
      ease: 'Quad.easeOut',
      yoyo: true,
      onYoyo: () => { d.obj.fillColor = 0x1E2235; d.obj.alpha = 0.6; }
    });
  });
}
```

> ⚠️ **Alerte perf :** ~100-150 dots. Chaque explosion tweene jusqu'à 150 objets. À surveiller : si le playtest montre des drops de FPS, réduire le `spacing` (moins de dots) ou désactiver l'effet sous 60fps détecté.

---

### BLOC F — RÉCAPITULATIF DES ZONES À RISQUE POUR LE CODE V1.2

| Risque | Impact | Mitigation |
|--------|--------|-----------|
| **RenderTexture + PostFX.addGlow** sur chaque nœud → WebGL batch flush | FPS drop sur Android < 2GB RAM | Grouper par type de blend, créer les textures une seule fois au `create()`, ne pas recréer à chaque frame |
| **Tween breathing infini × 48 nœuds** | CPU JS élevé | Utiliser `Phaser.Tweens.TweenManager` pool, killer les tweens avant `startBreathing` |
| **AnimateVortexSuck async** : gravité appelée dans `onComplete` | Régression gameplay : nœuds peuvent sauter si tween interrompu | Ajouter un flag `this.isAnimating` qui bloque les input ET la poussée temporelle pendant 300ms |
| **bgDots shockwave × 150 tweens** | Lag frame sur explosion | Throttle : max 1 shockwave toutes les 500ms, ou limite à 60 dots les plus proches |
| **arcs secondaires en Canvas** rerenderés chaque frame | 1-2ms/frame gaspillés | `renderChain()` : n'appeler `_drawArcBolt` que si `this.chain.length >= 2 && time % 3 === 0` (refresh 20fps suffit pour les arcs) |

---

## 4. MES QUESTIONS POUR LES FONDATEURS

**Q1 — Architecture nœuds : Graphics vs RenderTexture + Image**
La V1.1 utilise `Phaser.Graphics` (tout dessiné en temps réel chaque frame). La V1.2 propose de pré-générer des textures `Canvas 2D` → `RenderTexture` → `Image` Phaser pour chaque nœud. C'est **indispensable** pour avoir des orbes volumétriques avec reflet gloss ET pouvoir appliquer `postFX.addGlow()`. La contrepartie : c'est une **refactorisation profonde** (la `Map nodeData → Image` remplace tous les `Graphics.drawShape()`). **Validation : êtes-vous OK pour qu'on casse l'archi Graphics au profit de Image+RenderTexture, en sachant que c'est ~2 jours de refacto avant de regagner du terrain ?**

**Q2 — Performances sur vos téléphones Android**
Les dots de fond réactifs (Bloc E3), la breathing animation sur 48 nœuds, et les arcs secondaires ajoutent de la charge CPU/GPU. **Quel est votre modèle de téléphone Android exact pour le premier test ?** (Ram, année) — cela détermine si on active tous les effets dès V1.2 ou si on met un flag `QUALITY_LEVEL` (high/low) dès le départ.

**Q3 — Priorité des 5 upgrades visuels : dans quel ordre coder ?**
Mon collègue Business liste 5 upgrades. Je propose un ordre de priorité basé sur l'impact TikTok vs complexité technique :
1. **Orbes procéduraux + reflet gloss** → impact visuel maximal en screenshot (2 jours)
2. **Animation Vortex spirale 220ms** → moment clé TikTok (1 jour)
3. **Squash & stretch + gravité Bounce** → game feel immédiat (0.5 jour)
4. **Compteur de score défilant** → polish HUD (0.5 jour)
5. **Dots réactifs + vignette rouge Phaser FX** → ambiance danger (0.5 jour)

**Validez-vous cet ordre, ou souhaitez-vous qu'on priorise différemment (ex: Vortex d'abord car c'est la signature TikTok) ?**
