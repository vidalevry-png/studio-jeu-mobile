# Mission Cycle #33 — Alignement Règles/UI ("Vérité des règles") & Finitions Dock

## Garde-fou anti-max_tokens (OBLIGATOIRE)
- **Ne PAS toucher à la DA, aux keycaps, à l'écran titre (hors libellé dev), aux gros VFX Lot C ni au profil responsive `390×700`.**
- **OpenAI (`SPEC_CLAUDE`) :** MAX **5 points courts** (1 ligne chacun), sans ajouter de chantier hors des 4 tâches ci-dessous ni gonfler `docs/game_config.json`.
- **Claude :** uniquement des blocs `<<<SEARCH / === / >>>REPLACE` courts (max ~8 blocs, jamais de HTML complet, résumé ≤ 3 lignes).

## Invariants (NE PAS CASSER)
- `index.html` autonome (Phaser 3.60 CDN), `useExternalSprites: false`, `<script id="surge-config">` intact.
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), gravité quadratique + squash, Vortex 320 ms, reprise `-3 lignes`, `isAnimating` sécurisé, `error_count: 0`, hooks `?qa=1` et `?qa=malus`.

## Les 4 seules tâches de ce cycle
1. **`CLEAN` applique réellement ce qu'il affiche :** dans `triggerCleanAll()`, retirer **1 cran à chaque verrou** (intact → fissuré → libéré, synchro visuelle des capsules/cadenas et bonus de points si prévu dans `CFG`), en conservant son effet existant et la pause de respiration.
2. **`SURTENSION` accélère réellement :** appliquer `rushSpeedMult` (`×1.75`) **après** le clamp de `pushIntervalMinMs` (avec un plancher technique de sécurité ~`1 600 ms` pour éviter tout excès), afin que l'accélération ressentie corresponde au bandeau `×1,75`.
3. **Cohérence score / secteur :** utiliser une borne inférieure inclusive (`>=`) dans la fonction unique de calcul du secteur (utilisée à la fois par le HUD et le gameplay) et recalculer le secteur depuis le score dans `?qa=1` (ajuster `qa1.score` à `1500` si le showcase doit montrer `SEC-02`, ou afficher `SEC-03` à `2000`).
4. **Détails mineurs UI :** afficher le plafond des stocks sur le dock (`STOCK 0/3`, `0/3`, `0/2` et `TAP · 1/3` / `1/2`), et vérifier/retirer le texte dev `29 / ARCADE` sur l'écran titre s'il correspond à un ancien numéro de cycle.
