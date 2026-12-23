# SLAM 2.0 — Comparatif jouable A/B/C après cycle 41
Un seul cycle dev. Patch ciblé index.html, mutualiser SlamScene. Depuis l’accueil, proposer trois choix explicites et équivalents, liens directs ?mode=classic, ?mode=horizon, ?mode=ricochet. Garder ?mode=slam classique, ?mode=v3 et les hooks QA historiques. Préserver sprites Street-Pop, Phaser, configuration injectée et docs/game_config.json. Ne pas réécrire le jeu.

Même graine initiale, mêmes 30 arrivées, grille 6×8, barème et cascades ×4, rejouer et changer de variante à graine identique. Pour le comparatif uniquement, même chrono dans les trois modes, sans remise à zéro lors du glissé. Démarrer après démonstration, suspendre pendant résolution, garantir une seule injection même si échéance pendant le geste. Préserver le ressenti tactile et les performances.

A Classique = SLAM témoin. B HORIZON = A avec aperçu passif distinct de la rangée immédiatement après NEXT, orientation initiale, disparition à la dernière arrivée. C RICOCHET = sans aperçu HORIZON, chevrons visibles avant contact alternant gauche puis droite par injection. Animer clairement le décalage puis la chute.
### Résolution définitive proposée pour C

1. Afficher la direction avant le glissé.
2. Rotation circulaire de NEXT, injection classique.
3. Détruire les premiers groupes valides.
4. Photographier les cases détruites. Seuls leurs voisins horizontaux survivants situés du côté source peuvent entrer simultanément dans ces cases, d'une case maximum.
5. Bords fermés. Aucun transfert vers une colonne qui dépasserait la capacité après compactage ; priorité aux transferts les plus bas.
6. Appliquer la chute verticale normale.
7. Rechercher les groupes contenant une pièce effectivement déplacée, horizontalement ou verticalement.
8. Résoudre les cascades suivantes verticalement, puis contrôler le débordement sans supprimer silencieusement les excédents.

Aucune impulsion sans destruction. Une seule par injection. Chaque vague élimine au moins trois pièces : pas de boucle.

### Vérification tactique complémentaire

Recalcul manuel théorique du cycle 40 avec la nouvelle règle locale :

| Terrain `BRRBVR`, NEXT `BRBVRV` | 0 | +3 droite |
|---|---|---|
| Après destruction | `B..BVR / B.BVRV` | `B..BVR / V.VBRB` |
| Après ← | `B.B.VR / BB.VRV` | `B.B.VR / VV.BRB` |
| Après chute | `B...VR / BBBVRV` | `B...VR / VVBBRB` |
| Score classique | 30 | 30 |
| Score RICOCHET | **110** | 30 |



Tutoriel visuel de trois secondes sans texte, jouable et passable, geste fantôme sur NEXT puis lâcher et impact, rebond uniquement pour C. Hors score, ne pas consommer la graine. Sur C vérifier l’exemple pédagogique BRRVBR / RBVRBB décalé à droite d’un cran avant de l’utiliser.

QA ciblée : tester chaque mode explicitement avec ?qa=1&mode=classic, horizon et ricochet dans SlamScene, jamais extrapoler les captures GameScene à SLAM. Vérifier 390×700 et 390×844, console, sélecteur, aucun HUD tronqué, scores de référence, bords, dépassement, fin du run et rejeu. Distinguer tests exécutés et restants. Rapport court, limiter le contexte aux changements utiles. Aucun autre ajout.