# Mission Cycle #27 — Vrai Néo-Brutalisme sur Fond Sombre & Déblocage Capture Gameplay (?qa=1)

## Invariants (NE PAS CASSER)
- Fichier unique `index.html` (Phaser 3.60 via CDN, zéro asset externe), format vertical mobile 390×844.
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), poussée par le bas, gravité effective, reprise après pub (-3 lignes), `isAnimating` sécurisé.
- Verrous 2 temps, malus temporaires, dock 3 Bonus Actifs par jauges visibles, auto-bonus sur la grille, Secteurs `SEC-01` → `SEC-05+`.

## Constats visuels terrain (Cycle #26)
1. **Capture bloquée sur l'écran titre :** `?qa=1` ne lance pas directement `GameScene`, donc l'audit visuel ne voit pas encore la grille, les verrous ni le dock.
2. **Piège du fond sombre en Néo-Brutalisme :** sur le fond quasi noir (`#0E0E12`), les bordures noires `3px` et les ombres noires `4px` autour du titre `SURGE`, du bouton `▶ JOUER` et des orbes sont **invisibles**. De plus, un orbe flottant passe derrière le bouton `JOUER`.

## 1. Mission OpenAI (System Design & Spec en amont)
Mets à jour `SYSTEM_DESIGN` et rédige une `SPEC_CLAUDE` chirurgicale pour :
- **Résoudre le Néo-Brutalisme sur fond sombre (impact visuel immédiat) :**
  - Définir une palette de bordures et d'ombres dures **réellement visibles** sur `#0E0E12` (ex. bordure `#F5F5F0` 3px + ombre dure décalée colorée 5px `#00F0FF` ou `#D4FF00` sur le titre/boutons/panneaux HUD/dock).
  - Transformer les orbes (écran titre + grille) : fini les ronds concentriques flous, passer sur des **jetons/tuiles Néo-Brutalistes ultra-nets** (aplat franc, forme géométrique anti-daltoniens bien tranchée, contour sombre interne + liseré clair externe lisible).
  - Sur l'écran titre, empêcher les orbes flottants de chevaucher la zone du bloc `SURGE` et du bouton `▶ JOUER`.
- **Rendre les jauges de bonus du dock compréhensibles en 1 seconde sans tutoriel :**
  - Chaque slot du dock affiche clairement : **icône + jauge visuelle + mini-label de charge** (ex. `COMBO 2/4`, `VORTEX 1/2`, `VERROU 2/4`) pour que le joueur voie immédiatement ce qui remplit chaque bouton.
- **Vérifier l'équilibre de la courbe de difficulté par secteurs (`SEC-01` → `SEC-05+`)** dans `SYSTEM_DESIGN` (plancher `3 200 ms`, respiration post-Vortex, taux de spawn des auto-bonus sur la grille).

## 2. Mission Claude (Dev — Exécution & Hook `?qa=1` infaillible)
- Implémente toute la spec visuelle et UX ci-dessus dans `index.html`.
- **Hook `?qa=1` obligatoire :**
  - Exposer `window.__SURGE_SCENE__ = 'BootScene'` dans `BootScene.create()` et `window.__SURGE_SCENE__ = 'GameScene'` dans `GameScene.create()`.
  - Si `window.location.search.includes('qa=1')`, **court-circuiter immédiatement `BootScene`** (`this.scene.start('GameScene')`) et peupler la grille de démonstration représentative (grille 6×8 avec 1 verrou intact, 1 verrou fissuré orange, 1 nœud Surcharge, 1 orbe auto-bonus `×2`, HUD en `SEC-02`, 1 slot dock à 50 %, 1 slot dock PRÊT `×1`). Ne jamais court-circuiter `BootScene` sans `?qa=1`.
