# Mission Cycle #26 — Bonus Lisibles par Jauges, Difficulté par Secteurs & Mode QA (?qa=1)

## Invariants (NE PAS CASSER)
- Fichier unique `index.html` (Phaser 3.60 via CDN, zéro asset externe), format vertical mobile.
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), poussée par le bas, gravité effective, reprise après pub (-3 lignes), `isAnimating` sécurisé, verrous 2 temps.

## Problème terrain à résoudre en priorité
Aujourd'hui, le joueur ne comprend pas comment les bonus apparaissent (trop de déclencheurs cachés). On passe à une règle absolue : **ZÉRO règle cachée, 100 % cause → effet visible en 1 seconde sans tutoriel**.

## 1. Mission OpenAI (System Design & Spec en amont)
Conçois dans `SYSTEM_DESIGN` et précise dans `SPEC_CLAUDE` :
- **Bonus ACTIFS (dock 3 slots en bas sous la grille) chargés par jauges visibles :**
  - Chaque bouton du dock affiche sa **jauge qui se remplit physiquement de bas en haut** (`ex. 2/4`) + une **particule lumineuse vole** de l'action du joueur jusqu'au bouton chargé :
    1. **Purge Couleur** : chargé par les **Combos enchaînés** (ex. 4 SNAPs sous jauge combo → +1 charge stackable).
    2. **Frein Thermique** : chargé par les **Boucles / Vortex** (ex. 2 Vortex → +1 charge stackable).
    3. **Clean Complet** : chargé par les **Verrous fissurés/libérés** (ou gros paliers d'énergie → +1 charge rare stackable).
- **Bonus AUTO-DÉCLENCHÉS (matérialisés sur la grille, zéro trigger caché) :**
  - Les bonus auto (**`×2` Score 6s**, **`⚡` Survoltage 5s**, **`💥` Onde de choc**) apparaissent directement comme **nœuds spéciaux clairement badgés sur la grille**. Dès qu'un joueur intègre cet orbe dans un SNAP ou un Vortex, l'effet démarre instantanément avec feedback HUD clair.
- **Difficulté Incrémentale par Secteurs (`SEC-01` → `SEC-05+` affiché dans le HUD) :**
  - Formule mathématique `getPushInterval(score)` avec **plancher humain** (~3 000–3 200 ms hors Rush Tempo) pour des parties nerveuses de 45s à 2min30.
  - **S1 (0–1 500) :** 3 couleurs, zéro menace.
  - **S2 (1 500–3 500) :** 4e couleur + Verrous 2 temps + Surcharges + premiers auto-bonus.
  - **S3 (3 500–6 500) :** Rush Tempo ponctuel + rythme plus soutenu.
  - **S4+ (6 500+) :** Re-tassage gravité + vagues de pression cycliques.
  - **Respiration post-Vortex :** un gros Vortex (5+ nœuds aspirés) ou un changement de secteur accorde un recul partiel du timer de poussée.
- **Correctifs Néo-Brutalistes obligatoires (audit Vision #25) :**
  - Bordures noires `3px` nettes sur titre, boutons, HUD et dock.
  - `shadowOffset` dur à `4px` (zéro flou) sur textes clés et boutons.
  - Bouton `JOUER` fond `#FF0040`, texte `#FFFFFF`, bordure `#000000 3px`.

## 2. Mission Claude (Dev — Exécution & Hook `?qa=1`)
- Implémente toute la spec ci-dessus dans `index.html` avec reset propre de tous les timers/jauges/secteurs sur `scene.restart()` et `resumeAfterAd()`.
- **Hook QA visuel (`?qa=1`) :** uniquement si `window.location.search.includes('qa=1')`, au démarrage d'une partie, force l'affichage représentatif sur la grille (1 verrou intact, 1 verrou fissuré orange, 1 orbe auto-bonus `×2` visible, HUD en `SEC-02`, 1 bouton dock rempli à 50 % et 1 bouton dock prêt `×1`) afin que l'audit visuel voie réellement toutes les mécaniques. Ne jamais activer ce mode sans `?qa=1`.
