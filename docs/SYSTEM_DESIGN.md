# SURGE — System Design & Économie (Modèle : gpt-6.3-astra)

# SURGE V3 — Lot 1 · Fair Puzzle & APPEL · RUN 30
Périmètre exclusif : tester le puzzle sans pouvoirs. Aucun lot 2 ou 3 avant playtest.
Configuration : JSON de référence reconstitué depuis les extraits ; conserver les fichiers et le bloc injecté existants, sans réinjection.
Prototype V3 : règles métier isolées en JS ; CFG reste la source commune de configuration et de présentation.
PURGE, FREIN, CLEAN, jauges, stocks, gestes, Panic, auto-bonus, énergie et SURGE : inactifs, code conservé.
Rush, Tassement, Gel, double poussée, événements sectoriels et respirations historiques : inactifs.
Grille 6×8, huit directions, gravité quadratique, poussée par le bas, reprise pub −3 lignes.
RUN 30 : 4 rangées initiales + 30 rangées introduites = 24 + 180 = 204 pièces proposées.
Terrain initial et séquence déterministes à graine identique ; aucun tirage métier dépendant des animations.
NEXT : six pièces exactes, obstacles compris, alignées sur les colonnes ; insertion sans nouveau tirage.
Progression selon n = nombre de rangées introduites, jamais selon le score.
n 0–5 : 5 400 ms, 3 couleurs, aucune menace.
n 6–13 : 4 800 ms, 4 couleurs, un verrou toutes les trois rangées.
n 14–23 : 4 200 ms, 4 couleurs, cycle verrou / neutre / surcharge / neutre.
n 24–29 : 3 600 ms, 4 couleurs, deux rangées menacées sur trois.
n 30 : NEXT = FINISH ; aucune 31e rangée ; victoire à la prochaine échéance résolue.
Chaîne : ≥3 pièces libres identiques ; boucle vide = chaîne normale, sans explosion ni prime.
Vortex : boucle fermée avec proie valide strictement intérieure ; contour et captures disjoints.
Effacement du contour et des captures libres uniquement ; aucun nettoyage extérieur automatique.
Verrou intact → fissuré → libéré ; encerclé : −2 crans, plafonné aux crans restants, sans double impact.
Score : 10/tracé + 20/capture libre + 30/Vortex + 10/cran détruit + 30/surcharge capturée.
PURGE direct : 0 ; aucun bonus de survie, conversion finale ou multiplicateur historique.
Références calculées : carré vide 4 = 40 ; contour 8 + capture 1 = 130 ; même Vortex appelé = 260.
APPEL : TAP, insertion immédiate de NEXT, +1 rangée, une utilisation maximum par intervalle automatique.
Pièces appelées marquées en or par identité persistante après gravité ; aucune modification du chrono courant.
×2 sur tout le coup uniquement si vrai Vortex avec au moins une pièce appelée sur le contour.
Chaîne ou Vortex non éligible : ×1, pari conservé ; réussite : consommation unique ; poussée automatique : expiration.
APPEL interdit pendant tracé, résolution, animation, FINISH, plateau saturé ou dernières 1 200 ms hors suspension.
Horloge unique : grâce tactile ≤450 ms ; relâchement ou validation forcée du tracé légal, sinon annulation.
Résolution logique puis gravité puis poussée de 150 ms ; grâce consommée déduite du prochain intervalle.
Débordement automatique = défaite ; absence de coup seule ≠ défaite ; aucune régénération gratuite.
30e automatique : fenêtre finale de 3 600 ms ; 30e appelée : temps courant restant uniquement.
HUD Street-Pop : score, RUN n/30, chrono, NEXT, APPEL et consigne « ENCERCLER AVEC L’OR = ×2 ».
QA non exécutée : vérifier les deux formats, traces métier et console ; aucune validation revendiquée.
Gate humain sans son : compréhension en 3 s, premier Vortex, score rejoué, relance volontaire ; arrêt si intérêt insuffisant.
