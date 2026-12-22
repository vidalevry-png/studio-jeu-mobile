# SURGE — System Design & Économie (Modèle : gpt-5.2)

1) Grille 6×8, 8 directions (ray-cast `py+1e-9`), poussée par le bas, gravité effective, reprise post-pub = -3 lignes (clamp 0..8), `isAnimating` = verrou global.  
2) Couleurs actives: S1=3, S2+=4 (déblocage à score ≥1500). Palette daltoniens: C1 #FF4D4D, C2 #2D7BFF, C3 #C8FF00, C4 #B84DFF.  
3) Verrous 2 temps: `lockedCrans=2` (intact), `1` (fissuré = orange #FF9900), `0` (libéré). Vortex enlève 1 cran.  
4) Push interval (ms): `I = clamp(3200, 5200 - floor(score/700)*120 + overdrivePenalty, 5200)`; Frein actif: `I = floor(I/0.60)` (+66%).  
5) Respiration: après Vortex réussi `nextPushDelay += 0.35*I`; changement de secteur `nextPushDelay += 0.50*I`; fin Overdrive `nextPushDelay += 0.25*I`.  
6) Overdrive (jauge 0..100): +22 par boucle complète (push). À 100: activation = gèle la poussée 3500ms, puis pénalité `overdrivePenalty=+1400ms` pendant 3500ms.  
7) Bonus Actifs (dock, max stack=3):  
8) PURGE (🎨): jauge combo `0..4`; +1 par combo; à 4 => +1 charge (stack) et jauge reset; usage 1 charge = supprime une couleur choisie (pts +80 par tuile purge).  
9) FREIN (❄): jauge vortex `0..2`; +1 par Vortex; à 2 => +1 charge; usage 1 charge = Frein 5000ms (facteur 0.40).  
10) CLEAN (✨): jauge verrou `0..4`; +1 par cran de verrou détruit; à 4 => +1 charge; usage 1 charge = détruit 1 cran sur tous verrous (pts +50 par cran détruit).  
11) Auto-bonus sur la grille (1 tuile spéciale max simultanée): spawn à la génération d’une nouvelle ligne, si aucune tuile spéciale présente.  
12) Taux spawn par secteur: S1 0%, S2 6%, S3 8%, S4 10%, S5+ 12%. Répartition: ×2 score 50%, ⚡ survoltage 30%, 💥 onde 20%.  
13) Effets auto-bonus (activés par SNAP/Vortex): ×2 score 6s; ⚡ survoltage 5s (OverdriveGauge +35 immédiat + pas de pénalité); 💥 onde = détruit anneau 8-voisins (pas de verrous intacts, seulement fissurables).  
14) Secteurs (score): SEC-01 [0..1499], SEC-02 [1500..3499], SEC-03 [3500..6499], SEC-04 [6500..9999], SEC-05+ [10000+].  
15) Pression par secteurs: S2 introduit 1 verrou (8% des spawns), S3 12%, S4 16% + retassage gravité (1 tick extra), S5+ 18% + vagues (2 pushes rapprochés mais I jamais <3200).
