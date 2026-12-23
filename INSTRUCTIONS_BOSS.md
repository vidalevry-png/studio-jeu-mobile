# Mission Cycle #34 (Lot 2/2 Street-Pop) — Slams Comic, Événements Nerveux & Chaînes Électriques

## Garde-fou anti-max_tokens (OBLIGATOIRE)
- **Ne PAS re-modifier le chargement des sprites, le dock stickers ni l'équilibrage des secteurs.**
- **OpenAI (`SPEC_CLAUDE`) :** MAX **6 points courts** (1 ligne chacun), sans gonfler `docs/game_config.json`.
- **Claude :** uniquement des blocs `<<<SEARCH / === / >>>REPLACE` courts (max ~10 blocs, jamais de HTML complet, résumé ≤ 3 lignes).

## Invariants (NE PAS CASSER)
- `index.html` autonome (Phaser 3.60 CDN), `useExternalSprites: true`, `error_count: 0`, `<script id="surge-config">` intact.
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), gravité quadratique + squash, Vortex 320 ms, reprise `-3 lignes`, `isAnimating` sécurisé, hooks `?qa=1` et `?qa=malus`.

## Les 4 seules tâches de ce cycle
1. **Slam comic `SURTENSION! ×1.75` (sans bloquer la grille) :** au déclenchement de `SURTENSION`, micro-hitstop (~80 ms) + **gros bandeau diagonal jaune/rouge comic** qui claque `0,35–0,45 s` avec secousse sèche, puis se replie en petit bandeau haut + **décompte géant translucide (`4… 3… 2… 1`) en filigrane DERRIÈRE les pièces** + rubans danger diagonaux défilants sur les bords. *(En mode `?qa=malus`, garder le bandeau compact + le décompte filigrane + bords actifs bien visibles.)*
2. **Callouts Street-Pop courts sur les actions fortes :** pop-ups inclinés en typo épaisse contour noir `#0D0D12` qui rebondissent et s'effacent vite (`~0,5–0,7 s`) : `COMBO ×5!` (chaîne 4+), `CRACK!` (verrou fissuré/brisé), `PURGE!`, `CLEAN!`, `FREEZE!`, `VORTEX ×N!`. Zéro phrase longue.
3. **Chaîne électrique expressive :** remplacer la ligne lisse par un **arc électrique en zigzag** (`BlendModes.ADD` léger + cœur blanc) reliant les pièces sélectionnées + échelle/micro-vibration progressive sur les tuiles accrochées (distinction claire entre tuiles validées et segment libre vers le doigt).
4. **Signature Bonus & Shake :** flash blanc rapide + micro-screen-shake sur les Vortex et bris de verrous (`CRACK!`), éclairs en cascade rapides sur `PURGE`, balayage cyan descendant/ascendant sur `FREIN` et flash/balayage graffiti lime sur `CLEAN`.
