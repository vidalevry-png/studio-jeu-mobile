# SURGE — System Design & Économie (Modèle : gpt-6.3-astra)

SURGE — Cycle 39 : prototype SLAM seul, comparaison directe avec V3.
Configuration injectée existante prioritaire et intangible ; JSON ci-dessus reconstitué depuis les extraits incomplets, ne pas remplacer l’injection en production.
SLAM par défaut ; V3 intacte via ?mode=v3 et sélecteur visible à l’accueil.
Objectif : survivre à 30 injections et maximiser les cascades par placement horizontal.
Grille 6×8 ; 4 rangées initiales + 30 injections = 204 pièces proposées.
Graine déterministe ; terrain et séquence identiques à chaque relance de la même grille.
Conserver la progression chromatique existante : 3 couleurs au départ, 4 dès n=6.
SLAM : pièces de couleur simples uniquement ; aucun verrou, surcharge, Gel ou obstacle.
Aucun tracé, Vortex, APPEL, pari doré, Panic ou énergie SURGE.
PURGE, FREIN, CLEAN : jauges, stocks, gestes et dock bonus inactifs ; configuration historique conservée.
Auto-bonus DOUBLE, VOLT, SHOCK : apparition et activation nulles.
Malus sectoriels, Rush, Tassement et double poussée : inactifs.
Respiration unique : horloge suspendue pendant toute résolution, sans accélération sectorielle.
NEXT : six pièces exactes alignées sous les colonnes, sans nouveau tirage à l’injection.
Glissement horizontal : rotation circulaire par crans d’une cellule, six orientations possibles.
Prévisualisation : surbrillance exclusive des pièces éliminables au premier impact.
Relâchement sur NEXT : injection immédiate de l’orientation affichée, même sans décalage.
Inactivité de 3 500 ms : injection automatique ; un cran effectif réinitialise l’inactivité, pas un maintien immobile.
Une injection maximum par rangée ; verrouillage des entrées jusqu’à stabilisation.
Poussée verticale d’une case ; conserver temporairement toutes les pièces dépassant le plafond.
Vague 1 : composantes orthogonales de ≥3 pièces identiques contenant au moins une pièce injectée.
Effacement simultané de toutes les composantes admissibles, sans double comptage.
Gravité verticale compacte ; mémoriser uniquement les identités ayant réellement descendu.
Vagues suivantes : même règle, avec au moins une pièce tombée pendant la gravité précédente.
Aucune destruction spontanée d’un groupe ancien immobile ; aucune diagonale.
Score par vague = 10 × pièces détruites × min(numéro de vague, 4) ; remise à ×1 à chaque injection.
Zéro destruction = zéro point ; aucune prime de survie ou de fin.
Animation ≈180 ms par vague ; multiplicateur et gain lisibles, impacts Street-Pop sans glow permanent.
Après stabilisation : débordement persistant = défaite ; sinon n=30 = victoire immédiate, jamais de 31e rangée.
HUD : SCORE, RUN n/30, chrono, NEXT ; consigne « ↔ GLISSE • LÂCHE POUR POUSSER ».
Référence calculée VBVRVR / BRBVBR / RBRVBR : décalage 0 = 3 rouges = 30 points.
Décalage +1 droite : 3 rouges puis 4 bleus = 30 + 80 = 110 points ; +4 droite = 0 point.
QA runtime non exécutée : références, automatisme, débordement, fin, déterminisme, V3, dock, console et réseau aux deux formats.
Gate humain non exécuté : compréhension autonome sans son en ≤3 s et envie de rejouer la même grille.
