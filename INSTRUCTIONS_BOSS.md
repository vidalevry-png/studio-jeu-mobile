# Mission Cycle #33 (Lot 1/2 Street-Pop) — Branchement Sprites, Dock Stickers & Vérité des Règles

## Garde-fou anti-max_tokens (OBLIGATOIRE)
- **Périmètre STRICT :** ne PAS ajouter les gros slams comic `SURTENSION!` / `COMBO ×5!` ni les nouveaux VFX de chaîne (réservés au Lot 2).
- **OpenAI (`SPEC_CLAUDE`) :** MAX **6 points courts** (1 ligne chacun), aucune exigence hors des 4 tâches ci-dessous, sans gonfler `docs/game_config.json` (passer simplement `visual.useExternalSprites: true`).
- **Claude :** uniquement des blocs `<<<SEARCH / === / >>>REPLACE` courts (max ~10 blocs, jamais de HTML complet, résumé ≤ 3 lignes).

## Invariants (NE PAS CASSER)
- `index.html` autonome (Phaser 3.60 CDN), bloc `<script id="surge-config">` géré par `studio.py` uniquement.
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), poussée par le bas, gravité quadratique + squash, Vortex 320 ms, reprise `-3 lignes`, `isAnimating` sécurisé, hooks `?qa=1` et `?qa=malus` (`window.__SURGE_SCENE__`, `window.__SURGE_RENDER_MODE__`).

## Les 4 seules tâches de ce cycle
1. **Activer les 16 sprites Street-Pop (`useExternalSprites: true`) :** vérifier que `BootScene.preload()` charge bien `assets/sprites/` (`tile_c1..c4`, `overlay_lock_intact`, `overlay_lock_fissured`, `overlay_freeze`, `node_panic`, `node_overcharge`, `bonus_double`, `bonus_volt`, `bonus_shock`, `icon_purge`, `icon_freeze_brake`, `icon_clean`, `bg_arena.jpg`) sans 404 ni erreur console, et exposer `window.__SURGE_RENDER_MODE__ = 'sprites'`.
2. **Habillage Street-Pop sobre & Dock stickers :** afficher `bg_arena.jpg` en fond (cadre acier riveté tagué), garder le plateau intérieur sombre et propre, styliser les 3 cartes du dock en **stickers inclinés légèrement** avec contours encre `#0D0D12` + ombre dure compacte, en utilisant les 3 nouvelles icônes (`crâne flamme`, `chrono givré`, `bombe de peinture`) et les plafonds de stock (`STOCK 0/3`, `0/3`, `0/2` / `TAP ×N`). Zéro troncature sur `390×700` comme `390×844`.
3. **Verrous à pastilles LED :** superposer `overlay_lock_intact` (2 LED bleues) et `overlay_lock_fissured` (1 LED orange) en laissant voir la pièce en dessous, sans dupliquer d'anciens cadenas dessinés par code.
4. **Vérité des règles (si pas déjà corrigé) :**
   - `CLEAN` (`triggerCleanAll()`) retire bien **1 cran à chaque verrou** (synchro visuelle + bonus si prévu) comme annoncé par l'UI.
   - `SURTENSION` applique `rushSpeedMult` (`×1.75`) **après** le clamp de `pushIntervalMinMs` (plancher sécurité `~1 600 ms`).
   - Calcul du secteur unifié avec borne inférieure inclusive (`>=`), cohérent sur `1999 → 2000` et dans `?qa=1` (`1500` pour `SEC-02` ou `2000` → `SEC-03`).
