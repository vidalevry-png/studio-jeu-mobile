# Mission Cycle #29 (Lot A/3) — Fix Dock Web, Touch Fluidité & Sprites (périmètre STRICT)

## Garde-fou anti-max_tokens (OBLIGATOIRE)
- **Ne PAS traiter la physique de gravité, les nouveaux VFX Vortex/Purge/Frein/Clean/Surtension/Tassement ni l'instrumentation QA avancée sur ce cycle** (réservés aux Lots B et C).
- **OpenAI (`SPEC_CLAUDE`) :** MAX **6 points courts** (1 ligne par point). N'ajoute AUCUNE exigence hors des 4 tâches ci-dessous. Conserve les clés existantes de `docs/game_config.json` sans les gonfler.
- **Claude :** UNIQUEMENT des blocs `<<<SEARCH / === / >>>REPLACE` courts et ciblés (max ~8–10 blocs, **jamais** le fichier HTML complet, résumé ≤ 3 lignes, aucune dissertation en fin de réponse).

## Invariants (NE PAS CASSER)
- `index.html` unique en entrée (Phaser 3.60 CDN), bloc `<script id="surge-config">` intact.
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), poussée par le bas, gravité effective, reprise `-3 lignes`, `isAnimating` sécurisé, hooks `?qa=1` et `?qa=malus` (`window.__SURGE_SCENE__`).

## Les 4 seules tâches de ce cycle
1. **Viewport & verrou tactile CSS :** `100dvh` (+ fallback `100vh`), `overflow: hidden`, `env(safe-area-inset-*)`, `touch-action: none; overscroll-behavior: none; user-select: none; -webkit-user-select: none;`, `Scale.FIT` centré et DPR plafonné à `Math.min(window.devicePixelRatio || 1, 2)`.
2. **Fix troncature du dock bonus :** recalculer `cellSize` et les positions Y dynamiquement à partir de la hauteur utile **après** réservation du HUD haut et du dock bas (aucune coordonnée Y absolue rigide ; zéro coupure sur `390×700` comme `390×844`). Contraindre icône, jauge, compteur et `TAP ×N` à l'intérieur des 3 cartes.
3. **Direction visuelle propre (sans wireframe) :** fond `bg_arena` (ou dégradé statique `#0B1020 → #121933`), plateau encaissé `#0E1426`, suppression des contours blancs `3 px` et ombres dures répétés sur les 48 tuiles. Dock compact translucide qui s'illumine franchement quand prêt.
4. **Chargement sprites `assets/sprites/` + repli léger :** charger en `BootScene.preload()` les sprites présents (`tile_c1..c4`, `overlay_lock_intact`, `overlay_lock_fissured`, `overlay_freeze`, `node_panic`, `node_overcharge`, `bonus_double`, `bonus_volt`, `bonus_shock`, `icon_purge`, `icon_freeze_brake`, `icon_clean`, `bg_arena.jpg`) avec interception silencieuse d'erreur (`loaderror`) et repli procédural keycap biseauté simple (pas de `postFX.addGlow()`).
