# Mission Cycle #25 — Bonus Hybrides (Actifs Stackables + Auto) & Polish Néo-Brutalisme

## Contexte & Invariants (NE PAS CASSER)
- Jeu mobile vertical Android **SURGE** (fichier unique `index.html`, Phaser 3.60 via CDN, zéro asset externe).
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), poussée par le bas, gravité effective, reprise après pub (-3 lignes), `isAnimating` sécurisé.
- Verrous en 2 temps (couleur d'origine conservée : Verrouillé → Fissuré orange → Libéré) + malus temporaires (Re-tassage, Rush Tempo).

## Objectif Cycle #25 : Dynamique de Bonus Hybrides
Nous voulons créer deux rythmes complémentaires dans la partie : la gestion de crise au choix (**Actifs**) et la nervosité immédiate (**Auto**).

### 1. Rôle OpenAI (Game Designer — Spec en amont)
Définis des règles chiffrées et équilibrées pour :
- **Bonus ACTIFS (stackables dans un dock compact en bas sous la grille — 3 slots max, ne doit PAS rétrécir la grille 6×8) :**
  - **Purge Couleur** (détruit tous les nœuds d'une couleur cible) — stackable (`×1`, `×2`…).
  - **Clean Complet** (vide la grille + 1s de respiration) — rare, stackable.
  - **Frein Thermique** (ralentit la poussée de 40 % pendant 5s) — stackable.
  - Précise comment le joueur gagne ces charges (ex. gros Vortex, chaînes 6+, ou capture d'un nœud bonus dédié) et comment il les déclenche en 1 tap au pouce.
- **Bonus AUTO-DÉCLENCHÉS (effet immédiat sans bouton) :**
  - **Onde de choc** (fissure instantanément les verrous adjacents ou détruit 1 ligne).
  - **Survoltage** (pendant 5s, chaque SNAP compte double sur les compteurs/verrous).
  - **Score ×2** (fenêtre courte de 6s avec feedback visuel clair).
- **Polish visuel (suite audit Cycle #24) :**
  - Bouton `JOUER` plus grand, ultra-lisible (`#FFFFFF`, bordure noire épaisse, ombre dure décalée Néo-Brutaliste).
  - Casser l'aspect « néon trop simple » : bordures sombres franches, aplats nets, zéro gradient mou.

### 2. Rôle Claude (Dev — Exécution propre)
- Implémente la spec ci-dessus dans `index.html` sans régression.
- Garantir le reset propre des stacks de bonus, des timers (Frein, Survoltage, Score ×2) et des textes HUD lors de `scene.restart()` et `resumeAfterAd()`.
- Garder un code compact et propre (pas de code mort).
