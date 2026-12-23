# Mission Cycle #28 — Câblage SURGE_CONFIG, Bonus & Malus Limpides et Charte Néo-Brutaliste

## Invariants (NE PAS CASSER)
- Fichier unique `index.html` (Phaser 3.60 via CDN, zéro asset externe), format mobile 390×844.
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), poussée par le bas, gravité effective, reprise après pub (-3 lignes), `isAnimating` sécurisé.
- Verrous 2 temps, PANIC NODE, dock 3 Bonus Actifs, auto-bonus sur grille, Secteurs `SEC-01` → `SEC-05+`.

## Objectif Cycle #28 : Rendre Bonus & Malus évidents + Brancher `window.SURGE_CONFIG`
Deux problèmes terrain prioritaires : on ne comprend toujours pas comment débloquer les bonus, et on ne voit presque pas les malus en début de partie. En parallèle, on branche `window.SURGE_CONFIG` (généré par OpenAI et injecté par `studio.py`) pour que les prochains équilibrages consomment 0 token Claude.

### 1. Mission OpenAI (Config JSON + Spec technique concise)
- Génère `GAME_CONFIG_JSON` complet et équilibré :
  - Palette daltoniens stricte (`#FF4D4D`, `#2D7BFF`, `#C8FF00`, `#B84DFF`), bordures `#F5F5F0` 3px, ombres dures décalées, lignes internes `#2A2A33` 2px, zéro glow.
  - Paliers nerveux pour voir la variété vite : `SEC-01` (0–800), `SEC-02` (800–2000 : Verrous + Surcharge `5→0`), `SEC-03` (2000–3500 : Rush Tempo + red stripes), `SEC-04` (3500–5000 : Re-tassage + Gel), `SEC-05+` (5000+ : vagues).
  - Bonus actifs à 1re charge rapide : Purge (**3 combos**), Frein (**2 Vortex**), Clean (grisé/verrouillé avec mention `SEC-02` tant qu'on est en `SEC-01`, puis **4 verrous** dès `SEC-02`).
- Dans `SPEC_CLAUDE`, ne détaille que les changements de logique et rendu JS (pas de duplication du JSON).

### 2. Mission Claude (Câblage `SURGE_CONFIG` + Lisibilité 1 seconde)
- Lire palette, tailles HUD, seuils de secteurs, taux de spawn, bonus et malus depuis `window.SURGE_CONFIG` (avec fallback sûr si une clé manque). Ne pas créer/modifier manuellement `<script id="surge-config">`.
- **Bonus évidents sans tutoriel :**
  - Des **particules lumineuses volent** physiquement du SNAP / Vortex / Verrou vers la jauge du bouton correspondant dans le dock (avec rebond court à l'arrivée).
  - Aligner `CLEAN` sur `VERROU 0/4` (fini le `0/3`). En `SEC-01`, afficher la carte en état verrouillé clair (`SEC-02`) plutôt que morte à `0`.
  - Intégrer `TAP ×N` **dans** la carte du dock (fini le sticker flottant). Hauteur carte ~115–125 px. Au tout premier déblocage d'une charge, faire pulser le bouton avec un court signal `TAP !` (1,2 s).
  - Auto-bonus (`×2`, `⚡`, `💥`) : toujours posés en tuile ultra-distincte sur la grille, avec bandeau franc en haut à l'activation.
- **Malus visibles et nerveux :**
  - Annonce courte (bandeau brutaliste 0,8 s + secousse légère) à chaque changement de secteur, `Rush Tempo` (bords d'écran striés rouge `#FF0040` + bandeau `SURTENSION 4s`), `Re-tassage` (alerte `TASSEMENT` puis chute forcée), et `Gel` (tuile visuellement distincte du cadenas).
- **HUD & Néo-Brutalisme :**
  - Supprimer tout glow/blur restant. Afficher le **SCORE actuel** en grand `#F5F5F0` à côté du badge `SEC-XX`. Textes secondaires en `#F5F5F0` ~75 % alpha (`14–16px`).
  - Clarifier le rôle et le remplissage de la jauge `SURGE` (Overdrive).
- **Hooks QA (auto-start `GameScene` + `window.__SURGE_SCENE__`) :**
  - `?qa=1` : grille `SEC-02` (`score=2000` visible), 1 verrou intact (`2`), 1 verrou fissuré orange (`1`), 1 seule tuile auto-bonus `×2`, dock `COMBO 2/3`, `FREIN` prêt `TAP ×1`, `VERROU 0/4`.
  - `?qa=malus` : grille `SEC-04` (`score=3800`), malus `Rush Tempo` maintenu visuellement actif (bords rouges striés + bandeau `SURTENSION 4s`), 1 nœud `Surcharge` à `1`, 1 tuile `Gel` visible (afin que l'audit capture `04_malus.png` en pleine alerte).
