# SURGE — System Design & Économie (Modèle : gpt-6.3-astra)

SLAM 2.0 — Cycle 41 — Comparatif A/B/C à économie strictement identique.
Configuration injectée prioritaire et intangible ; JSON reconstitué depuis les extraits, ne pas remplacer la configuration de production.
Accueil : A CLASSIQUE, B HORIZON, C RICOCHET, trois choix équivalents ; V3 historique accessible séparément.
Objectif : survivre à 30 injections et maximiser le score par placement horizontal.
Grille 6×8 ; 4 rangées initiales + 30 arrivées = 204 pièces proposées.
Même graine, même terrain, mêmes 30 rangées pré-générées ; rejeu et changement de variante sans nouveau tirage.
Progression commune : 3 couleurs au départ, 4 dès l’arrivée n°6.
SLAM : pièces simples uniquement ; aucun verrou, Gel, surcharge, Vortex, APPEL, Panic ou SURGE.
PURGE, FREIN, CLEAN, gestes, dock, auto-bonus et malus désactivés dans les trois variantes.
V3 uniquement : PURGE = 3 combos, stock 3 ; FREIN = 2 Vortex, stock 3, vitesse ×0,6 pendant 5 s.
V3 uniquement : CLEAN dès SEC-02, 4 charges de verrou, stock 2, respiration 1 s.
V3 uniquement : DOUBLE 6 s, VOLT 5 s, SHOCK 1 ligne ; apparition sectorielle 0/6/10/10/14 %.
V3 uniquement : verrous et surcharge SEC-02 ; Surtension SEC-03 ; Tassement et Gel SEC-04 ; double poussée SEC-05+.
V3 uniquement : respiration Vortex ≥5 pièces, recharge temporelle 45 %, transition 60 %, SURGE 3,5 s.
Comparatif A/B/C : 3 500 ms par arrivée après démonstration ; aucun reset pendant glissé ou maintien.
Échéance pendant le geste : injecter une fois l’orientation affichée, neutraliser le relâchement tardif.
Horloge suspendue pendant toute résolution ; nouvelle période complète à stabilisation ; aucune accélération.
NEXT : six pièces exactes sous les colonnes ; rotation circulaire par crans ; lâcher = injection immédiate.
Prévisualisation commune : surbrillance exclusive des groupes éliminables au premier impact.
A CLASSIQUE : poussée et gravité verticales historiques, aucune information supplémentaire.
B HORIZON : A + aperçu passif distinct de NEXT+1, orientation initiale fixe, absent lorsque NEXT est la 30e arrivée.
C RICOCHET : aucun aperçu supplémentaire ; chevrons visibles avant contact, ← aux injections impaires, → aux paires.
Vague 1 : élimination simultanée des composantes orthogonales monochromes ≥3 contenant une pièce injectée.
C uniquement : après destruction initiale, photographier les cellules détruites ; une impulsion maximum par injection.
Seuls les voisins horizontaux survivants côté source entrent simultanément dans ces cellules, déplacement maximal d’une case.
Bords fermés ; capacité finale ≤8 par colonne réceptrice, départs retenus déduits ; priorité aux transferts les plus bas.
Animer séparément impulsion puis gravité ; aucune impulsion sans destruction ; aucun transfert en chaîne.
Vague 2 : groupes contenant une identité réellement déplacée horizontalement ou verticalement ; vagues suivantes verticales uniquement.
Score par vague = 10 × pièces détruites × min(vague, 4) ; retour ×1 par injection ; aucune prime.
Conserver les excédents pendant résolution ; débordement persistant = défaite, sinon victoire immédiate à 30/30.
Tutoriel fantôme 3 s sans texte, jouable et passable, hors score et graine ; rebond uniquement en C.
Vérification théorique C : BRRVBR / RBVRBB +1 → BRBVRB ; après impulsion et chute B...BR / BBVVRB ; 30 + 60 = 90, exemple valide.
Références théoriques : classique historique 30/110/0 ; BRRBVR / BRBVRV à 0 et +3 : A/B = 30/30, C = 110/30.
Street-Pop conservé : sprites, contours encre, impacts courts, aucun glow permanent ; HUD intégral aux deux formats.
QA runtime non exécutée : trois variantes dans SlamScene, chronométrage, scores, bords, débordement, fin, rejeu, console, réseau et performances.
