# SURGE — System Design & Économie (Modèle : gpt-6.3-astra)

SLAM 2.1 — Cycle #43 unique : réduire le délai entre intention et conséquence, pas le temps de réflexion.
Diagnostic Astra : verrouillage pendant la résolution, jusqu’à 510 ms nominaux pour un premier impact RICOCHET avec impulsion et chute.
Réglage : montée 90 ms, destruction 70 ms, impulsion 180 ms, chute 70 ms ; aucun délai décoratif supplémentaire.
Gain théorique : premier impact complet A/B 330→230 ms ; C 510→410 ms ; vague verticale suivante 180→140 ms.
Risque : accélérer indistinctement rendrait le rebond illisible ; conserver ses 180 ms et anticiper la manipulation suivante.
Grille 6×8 ; 30 arrivées ; graine commune A/B/C ; aucune modification du générateur ni de la distribution.
Tutoriel fantôme 3 s maximum, hors score et graine ; premier toucher transmis immédiatement au contrôle réel.
NEXT : six pièces exactes, suivi horizontal continu, rotation circulaire par crans, orientation engagée visible.
Prévisualisation exclusive des groupes éliminables au premier impact ; aucun calcul prédictif des cascades affiché.
Chrono 3 500 ms inchangé après démo ; aucun reset au toucher, au glissé ou au maintien.
Échéance pendant glissé : une injection de l’orientation affichée ; relâchement tardif neutralisé.
Résolution : chrono suspendu ; préparation du prochain décalage autorisée, jamais d’injection mise en attente.
Stabilisation : nouvelle période complète ; reprise après pause avec temps restant et sans geste résiduel.
A CLASSIQUE : poussée et gravité verticales historiques ; NEXT seul.
B HORIZON : A + NEXT+1 passif, orientation initiale fixe, absent à la dernière arrivée.
C RICOCHET : NEXT seul ; chevrons ← aux arrivées impaires, → aux paires.
Vague 1 : composantes orthogonales monochromes ≥3 contenant une pièce injectée, destruction simultanée.
C : une impulsion après destruction initiale ; voisins survivants côté source vers les cellules détruites, une case maximum.
Transferts simultanés, bords fermés, capacité finale ≤8, départs retenus déduits, priorité aux transferts les plus bas.
Impulsion distincte avant gravité ; vague 2 sur identités réellement déplacées ; vagues suivantes verticales uniquement.
Score = 10 × pièces détruites × min(vague,4) ; multiplicateur réinitialisé à chaque injection ; aucune prime.
Excédents conservés pendant résolution ; débordement persistant = défaite, sinon victoire immédiate à 30/30.
Revanche : même mode et même graine en un geste ; écart au précédent record personnel uniquement pour cette paire.
Nouvelle grille : choix distinct ; aucune monnaie, récompense forcée ou modification du barème.
Street-Pop : sprites partagés, contours encre, impacts courts, multiplicateur au contact, aucun glow permanent.
SLAM : aucun secteur, jauge, bonus, malus, dock, Vortex ou SURGE.
V3 uniquement : PURGE = 3 combos, stock 3 ; FREIN = 2 Vortex, stock 3, vitesse ×0,6 pendant 5 s.
V3 uniquement : CLEAN dès SEC-02, 4 charges de verrou, stock 2, respiration 1 s ; gestes facultatifs espacés de 10 s.
V3 uniquement : DOUBLE 6 s, VOLT 5 s, SHOCK 1 ligne ; apparition sectorielle 0/6/10/10/14 %.
V3 uniquement : verrous et surcharge SEC-02 ; Surtension SEC-03 ; Tassement et Gel SEC-04 ; double poussée SEC-05+.
V3 uniquement : respiration Vortex ≥5 pièces, recharge 45 %, transition 60 %, SURGE 3,5 s.
Playtest futur : délai du premier coup, coups volontaires en 30 s, scores sur cinq essais, taux de revanche spontanée.
Configuration : préfixe JSON reconstitué depuis le gabarit fourni ; conserver l’injection V3 existante sur main.
Validation : calculs temporels théoriques uniquement ; aucun patch appliqué ni test runtime exécuté, fichiers complets indisponibles.
Les captures GameScene documentent exclusivement V3 ; aucune conclusion visuelle ou de performance sur SLAM.
