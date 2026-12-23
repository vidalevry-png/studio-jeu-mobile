# SURGE — System Design & Économie (Modèle : gpt-6.3-astra)

SURGE v2.1 — Arcade tactile / Energy-Pop. Priorité : geste → boucle → récompense → menace.
Grille 6×8, huit directions, gravité verticale effective, poussée par le bas.
C1 corail △ ; C2 bleu □ ; C3 citron ◇ ; C4 violet ○. Formes toujours lisibles indépendamment des couleurs.
SEC-01 | 0–799 : trois couleurs, poussée 5,6→4,8 s, aucune entrave ni auto-bonus.
SEC-02 | 800–1999 : verrous 14 %, Surcharge 10 %, auto-bonus 6 %, CLEAN accessible.
C4 entre exactement à 1500 points, malgré la capacité de quatre couleurs du SEC-02.
SEC-03 | 2000–3499 : Surtension toutes les 22 s, poussée 4,3→3,7 s.
SEC-04 | 3500–4999 : Surtension toutes les 18 s, Tassement toutes les 26 s, Gel 10 %.
SEC-05+ | ≥5000 : Surtension 15 s, Tassement 20 s, double poussée toutes les 17 s, Gel 14 %.
Un verrou intact possède deux crans bleus ; fissuré, un cran orange ; libéré, aucun.
Une boucle valide déclenche VORTEX : résolution des cibles, impact sur les verrous concernés, gravité, respiration.
VORTEX dure 320 ms : pré-gel 60 ms → aspiration spiralée 180 ms → décharge 80 ms.
PURGE : trois combos → une charge, stock maximal trois ; efface la couleur choisie, +80 points par tuile retirée.
FREIN : deux Vortex → une charge, stock maximal trois ; vitesse de poussée ×0,6 pendant cinq secondes.
CLEAN : quatre crans détruits → une charge, stock maximal deux ; retire un cran par verrou, +50 points par cran, pause une seconde.
CLEAN vaporise visuellement les crans touchés, pas les tuiles ordinaires.
Chaque segment gagné vole vers sa carte ; charge, stock et durée active restent distincts.
Gestes bonus facultatifs conservés : une utilisation supplémentaire sans activation, dix secondes entre événements.
Panic et récompenses gestuelles existantes conservés ; aucun dépassement de stock.
Auto-bonus : un seul simultanément sur la grille ; probabilités par secteur, puis tirage pondéré 50/30/20.
×2 double le score six secondes ; VOLT ajoute 35 SURGE et neutralise la pénalité associée ; SHOCK nettoie un anneau sans casser les verrous intacts.
SURGE : +22 par boucle complète ; à 100, pause de poussée 3,5 s puis pénalité temporaire existante.
Respiration : réinitialisations partielles après Vortex, changement de secteur et fin de SURGE selon breathing.
Surcharge : décompte 5→0 ; pulsation accélérée dès deux crans restants.
Surtension : vitesse ×1,75 durant quatre secondes, rubans rouges/noirs exclusivement latéraux.
Tassement : alerte 800 ms incluant 500 ms de chevrons avant gravité supplémentaire et impact vertical.
Gel : sélection bloquée quatre secondes ; double poussée : deux montées séparées de 650 ms.
Reprise après publicité : suppression de trois lignes, puis résolution normale.
Charte prioritaire sur l'ancien audit : keycaps glossy, plateau encaissé, aucune bordure blanche répétitive ni halo permanent.
Art manuel : ART_BIBLE.md et art_manifest.json → deux lots de huit → revue de la planche et du rapport QA ; verrouillage dès 8,5/10, aucune régénération automatique.
Validation d'intégration : lancement manuel du développement après revue des fondateurs, depuis le dernier main.
État art : fichiers et planche non accessibles ici ; génération, présence des sprites et verrouillages non vérifiés.
Erreur connue : URL Markdown invalide dans l'ancien outil de capture ; télémétrie précédente non concluante.
Tests non exécutés : deux formats mobiles, dock, boucle, bonus, malus, reprise, performances et stabilité runtime.
