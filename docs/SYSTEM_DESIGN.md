# SURGE — System Design & Économie (Modèle : gpt-6.3-astra)

# SURGE v2.1 — Arcade Tactile / Energy-Pop — Cycle 31B
Grille 6×8, huit directions, économie inchangée.
C1 rose △ ; C2 bleu □ ; C3 citron ◇ ; C4 violet ○ dès 1500 points.
SEC-01 | 0–799 : trois couleurs, poussée 5,6→4,8 s, aucun malus.
SEC-02 | 800–1999 : verrous 14 %, surcharge 10 %, auto-bonus 6 %, CLEAN accessible.
SEC-03 | 2000–3499 : Surtension toutes les 22 s, poussée 4,3→3,7 s.
SEC-04 | 3500–4999 : Surtension 18 s, Tassement 26 s, Gel 10 %.
SEC-05+ | ≥5000 : Surtension 15 s, Tassement 26 s, Gel 14 %, double poussée 17 s.
Verrou intact : deux crans bleus ; fissuré : un cran orange ; libéré : aucun.
Boucle valide → Vortex → progression des jauges concernées → respiration.
PURGE : 3 combos → 1 utilisation ; stock 3 ; couleur dominante supprimée, +80 points/tuile.
FREIN : 2 Vortex → 1 utilisation ; stock 3 ; vitesse de poussée ×0,6 pendant 5 s.
CLEAN : 4 crans détruits → 1 utilisation ; stock 2 ; −1 cran/verrou, +50 points/cran, pause 1 s.
Jauge complète → +1 utilisation sans activation automatique ; dénominateur issu du seuil configuré.
Gestes facultatifs : +1 utilisation disponible, délai 10 s, stock plafonné.
Panic conserve sa récompense FREIN.
Auto-bonus : un seul simultanément ; apparition par secteur 0/6/8/10/14 %.
Tirage conditionnel : ×2 50 %, VOLT 30 %, SHOCK 20 %.
×2 double le score 6 s ; VOLT ajoute 35 SURGE ; SHOCK nettoie un anneau sans casser les verrous intacts.
SURGE : +22 par boucle ; à 100, pause de poussée pendant 3,5 s.
Respiration : réinitialisation partielle après Vortex 45 %, changement de secteur 60 %, fin de SURGE 25 %.
Surcharge : décompte 5→0 ; Surtension : vitesse ×1,75 pendant 4 s.
Tassement : alerte 800 ms ; Gel : sélection bloquée 4 s.
Double poussée : deux montées espacées de 650 ms.
Glissé : rayon magnétique 60 % de la cellule ; segment lumineux jusqu’au doigt.
Tension : progression de 3 à 6 nœuds, échelle maximale ×1,08, vibration maximale 1,5 px.
Pitch : +1 demi-ton par ajout, plafond +12 ; zoom plateau ×1,03 uniquement si fermeture possible.
Gravité : accélération quadratique, chute plafonnée à 240 ms, réception ×1,20/×0,80 puis restitution.
Vortex 320 ms : pré-gel blanc 60 ms → spirale logarithmique 170 ms → impact double 90 ms.
Sprites glossy prioritaires, repli procédural conservé ; aucun halo permanent sur les tuiles.
Dock, CSS, progression économique et autres VFX inchangés.
Validation runtime et performances mobiles non certifiées.
