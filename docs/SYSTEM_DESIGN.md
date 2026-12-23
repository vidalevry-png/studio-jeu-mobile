# SURGE — System Design & Économie (Modèle : gpt-6.3-astra)

# SURGE — Street-Pop / Cel-Shading — Cycle 34, Lot 2/2
Grille 6×8, huit directions, poussée par le bas ; économie inchangée.
Secteur unique HUD/gameplay/QA : minScore inclus, maxScore exclu.
SEC-01 | 0–799 : 3 couleurs, poussée 5,6→4,8 s, aucun malus.
SEC-02 | 800–1999 : 4 couleurs, poussée 4,9→4,2 s, verrous 14 %, surcharge 10 %.
SEC-03 | 2000–3499 : poussée 4,3→3,7 s, Surtension toutes les 22 s.
SEC-04 | 3500–4999 : poussée 3,8→3,3 s, Surtension 18 s, Tassement 26 s, Gel 10 %.
SEC-05+ | ≥5000 : poussée 3,5→3,2 s, Surtension 15 s, Tassement 26 s, Gel 14 %, double poussée 17 s.
Verrou intact : 2 LED bleues → fissuré : 1 LED orange → libéré : aucune.
PURGE : 3 combos → 1 utilisation ; stock 3 ; couleur dominante effacée, +80 points/tuile.
FREIN : 2 Vortex → 1 utilisation ; stock 3 ; vitesse de poussée −40 % pendant 5 s.
CLEAN dès SEC-02 : 4 crans détruits → 1 utilisation ; stock 2.
CLEAN : nettoyage existant + retrait simultané de 1 cran par verrou ; +50 points/cran ; pause 1 s.
Chaque jauge remplie ajoute 1 utilisation sans activation automatique.
Dock : charge et stock distincts ; activation manuelle TAP ×N.
Première disponibilité : explication non bloquante pendant 2,2 s.
Gestes facultatifs : +1 utilisation, délai 10 s, stock plafonné ; Panic conserve FREIN.
Auto-bonus : un seul simultanément ; apparition par secteur 0/6/8/10/14 %.
Tirage conditionnel : ×2 50 %, VOLT 30 %, SHOCK 20 %.
×2 double le score 6 s ; VOLT ajoute 35 SURGE ; SHOCK nettoie un anneau sans casser les verrous intacts.
SURGE : +22 par boucle ; à 100, pause de poussée pendant 3,5 s.
Respiration : Vortex ≥5 nœuds 45 %, changement de secteur 60 %, fin de SURGE 25 %.
Surcharge : décompte visible 5→0 ; Surtension : vitesse ×1,75 pendant 4 s.
Surtension : intervalle sectoriel déjà borné ÷1,75 ; plancher technique 1 600 ms.
Surtension : impact comic 400 ms puis bandeau compact, filigrane 4→1 et rubans danger.
Tassement : alerte 800 ms avant gravité supplémentaire ; Gel : sélection bloquée 4 s.
Double poussée : deux montées espacées de 650 ms.
Chaîne : arc électrique progressif ; callout COMBO dès 4 pièces validées.
Feedback : CRACK! par impact de verrou ; VORTEX ×N! par boucle résolue.
Signatures : PURGE électrique, FREIN cyan, CLEAN graffiti lime.
Effets non bloquants, sans modification du scoring, des jauges ni des temporisations métier.
Gravité quadratique, squash, Vortex 320 ms et reprise −3 lignes conservés.
Sprites externes et dock stickers inchangés ; aucun glow permanent.
QA : 1500/1999 = SEC-02 ; 2000 = SEC-03 ; 3800 = SEC-04 avec malus visible.
Cibles : 390×700 et 390×844 sans troncature, zéro erreur console et zéro 404.
