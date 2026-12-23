# Mission Cycle #32 — Zéro 404, Lisibilité Malus & Verrous/Bonus Auto-explicatifs (DA FIGÉE)

## Garde-fou anti-max_tokens (OBLIGATOIRE)
- **Ne PAS refaire les keycaps, le plateau indigo, l'écran titre, la géométrie du dock ni l'équilibrage.**
- **Ne PAS encore ajouter les gros VFX Lot C** (éclairs Purge, vague Frein, laser Clean, rubans tilePosition, chevrons Tassement) sur ce cycle.
- **OpenAI (`SPEC_CLAUDE`) :** MAX **6 points courts** (1 ligne chacun), aucune exigence hors des 4 tâches ci-dessous, sans gonfler `docs/game_config.json`.
- **Claude :** uniquement des blocs `<<<SEARCH / === / >>>REPLACE` courts (max ~10 blocs, jamais de HTML complet, résumé ≤ 3 lignes).

## Invariants (NE PAS CASSER)
- `index.html` autonome (Phaser 3.60 CDN), `<script id="surge-config">` intact.
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), poussée, gravité quadratique + squash, Vortex 320 ms, reprise `-3 lignes`, `isAnimating` sécurisé, hooks `?qa=1` et `?qa=malus` (`window.__SURGE_SCENE__`).

## Les 4 seules tâches de ce cycle
1. **Éliminer les 48 erreurs 404 sans masquer la console :** conditionner le chargement des fichiers `assets/sprites/` dans `BootScene.preload()` à `Boolean(CFG.visual?.useExternalSprites === true)` (par défaut `false` → utilise directement le fallback keycap procédural existant noté 8,8/10, 0 requête 404). Exposer `window.__SURGE_RENDER_MODE__ = useExternalSprites ? 'sprites' : 'procedural'`. *(OpenAI : ajouter `"useExternalSprites": false` dans `visual` si utile, sans toucher aux autres clés.)*
2. **Malus & zone de danger lisibles en 1 seconde :** remplacer le texte `SURTENSION 4s` rouge sombre au centre par un **bandeau compact à fort contraste** en haut du plateau (fond `#39152B` opaque, contour `#FF4F6D`, texte `#FFF4F6` 16–18 px + compteur gras) affichant **nom + effet + durée** (`⚡ SURTENSION · POUSSÉE ×1,75 · 4s`, et même gabarit pour `SURCHARGE · N`, `↓ TASSEMENT IMMINENT`, `❄ TUILE GELÉE`, `↑↑ DOUBLE POUSSÉE`). Éclaircir la ligne/mention permanente **`ZONE DANGER`** et ajouter un mini-libellé discret (ex. `↑ POUSSÉE`) sur la fine barre sous la grille.
3. **Crans de résistance sur les verrous :** afficher clairement **2 petites capsules bleues** sur le verrou intact et **1 capsule orange** sur le verrou fissuré (en plus du cadenas/fissure), sur une fine assise sombre, sans masquer le symbole couleur ni la fissure.
4. **Clarté bonus sans changer la taille du dock :** renommer **`Impacts 0/4`** en **`Crans 0/4`** sur `CLEAN` ; afficher une **micro-bannière contextuelle non bloquante** (~2,2 s) à la première disponibilité de chaque bonus (`PURGE prête · Efface une couleur`, `FREIN prêt · Poussée −40% · 5s`, `CLEAN prêt · −1 cran par verrou`) ; clarifier la cohérence du bouton **`ACTIVER`** de `SURGE` avec sa règle réelle (`Pause poussée 3,5s`).
