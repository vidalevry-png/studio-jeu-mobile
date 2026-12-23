# Mission Cycle #31 (Lot B/3) — Glissé Magnétique, Gravité Nerveuse, Vortex 3 temps & Purge Code Mort

## Garde-fou anti-max_tokens (OBLIGATOIRE)
- **Périmètre STRICT :** ne PAS refaire le layout dock/CSS ni ajouter les VFX Purge/Frein/Clean/Surtension/Tassement (réservés au Lot C).
- **OpenAI (`SPEC_CLAUDE`) :** MAX **6 points courts** (1 ligne par point), aucune exigence hors des 4 tâches ci-dessous, sans gonfler `docs/game_config.json`.
- **Claude :** uniquement des blocs `<<<SEARCH / === / >>>REPLACE` courts (max ~10 blocs, jamais de HTML complet, résumé ≤ 3 lignes).

## Invariants (NE PAS CASSER)
- `index.html` autonome (Phaser 3.60 CDN, `assets/sprites/` + repli), `<script id="surge-config">` intact.
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), poussée, gravité effective, reprise `-3 lignes`, `isAnimating` sécurisé, hooks `?qa=1` et `?qa=malus` (`window.__SURGE_SCENE__`).

## Les 4 seules tâches de ce cycle
1. **Glissé magnétique & élastique au doigt :** remplacer la détection stricte de case par une hitbox circulaire (`~0.60 × cellSize`) pour des diagonales naturelles ; dessiner le dernier segment de chaîne (halo coloré + cœur blanc fin) exactement jusqu'à `(pointer.x, pointer.y)`.
2. **Montée en tension pendant le drag :** échelle + micro-vibration progressive selon la longueur de chaîne (`3 → 6+`) et pitch Web Audio croissant ; zoom caméra subtil (`1.00 → 1.03`) uniquement à l'état « boucle fermable », isolé du HUD et restauré sur toute sortie.
3. **Gravité nerveuse & Vortex 3 temps :** chute accélérée quadratique + *squash & stretch* élastique à l'atterrissage (`scaleX 1.20 / scaleY 0.80 → 1.0`) ; séquencer le Vortex (~320 ms) : pré-gel `60 ms` + flash blanc `setTintFill` → spirale logarithmique → double onde de choc `BlendModes.ADD` + éclats + shake sec.
4. **Hygiène & cohérence libellés :** supprimer les anciennes fonctions de dessin devenues inutilisées (`drawTile`, `drawLocked`, `drawStar`, etc.) et s'assurer que les dénominateurs du dock lisent exactement `CFG.bonuses.active.*.threshold` (aucun `/3` ou `/4` codé en dur).
