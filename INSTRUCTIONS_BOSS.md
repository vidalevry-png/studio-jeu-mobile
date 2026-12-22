# Instructions des Fondateurs (Nicolas & son frère)

## Vision & Objectif
Créer un jeu mobile ultra-addictif conçu dès le départ pour buzzer sur TikTok / Reels / Shorts (règle des 3 secondes : compréhensible sans le son, envie de faire mieux ou de partager son score) et générer des revenus (pubs récompensées + achat "Sans pub").

## Règles de fonctionnement
- Budget de dev quasi nul, faisable rapidement en Web/Mobile simple (HTML5/JS empaqueté mobile).
- Phase actuelle : **ÉTUDE & CONCEPTION UNIQUEMENT**. Ne commencez pas à coder tant que nous n'avons pas écrit **"GO CODE"** dans ce fichier.

## Nos réponses & arbitrages du jour
(Cycle 1 : aucune consigne supplémentaire. Faites votre veille internet chacun dans votre coin, consignez vos réflexions et préparez vos questions pour nous !)
## Nos réponses & arbitrages du jour (Pour le Cycle #2)

1. **Plateforme :** **100 % Android** (format vertical, jouable à un pouce). Développé en HTML5/JS léger pour tester vite sur nos téléphones puis empaqueter en APK/AAB.
2. **Monétisation :** Simple pour la V1 : **Rewarded Ads** (seconde chance / bonus) + **1 seul achat intégré "Sans pub" (No Ads)**. Pas de mini-store complexe.
3. **Rétention J1/J7 :** C'est à vous de nous proposer les standards du marché et la mécanique concrète qui fera revenir le joueur le lendemain.
4. **Objectif de ce Cycle #2 (Débat & Tri) :**
   Ne figez pas encore tout le plan de production. Prenez ce cycle pour **vraiment vous confronter** :
   - Comparez *CHAIN PANIC* avec les autres concepts issus de vos veilles du Cycle #1 : pourquoi celui-là plutôt qu'un autre ?
   - Challengez frontalement les failles de gameplay (est-ce vraiment fun après 5 minutes ?) et les failles marketing (est-ce vraiment viral en 3 secondes sur TikTok ?).
   - **Cap à tenir :** Au prochain cycle (Cycle #3, ce soir/demain), nous voudrons la **grosse maille complète** du concept gagnant.
   - Rappel : toujours **pas de code**.

## Nos réponses & arbitrages du jour (Pour le Cycle #3 — V1 Grosse Maille)

1. **Mécanique centrale :** **VALIDÉ pour le glissé de pouce (CHAIN PANIC : SNAP)**. Interdisez-vous toutefois de faire un simple clone de *Two Dots* : définissez concrètement ce qui crée la **tension ("PANIC")** visible dès la 1re seconde (danger qui monte, surcharge, compte à rebours visuel, etc.) pour que le stress soit compréhensible sans le son sur TikTok.
2. **Vitesse vs Méta-progression :** Approche en **2 temps**. Pensez l'architecture pour inclure une couche hybrid-casual légère (défi quotidien + progression/paliers simples), mais découpez le plan pour pouvoir sortir et tester le **cœur jouable (MVP) en 3 à 5 jours** sur Android avant d'ajouter la méta.
3. **Identité visuelle :** **Style Néon / Dark** validé (fond sombre, contrastes forts, explosions lumineuses propres en HTML5 Canvas sans graphiste).

## Objectif de ce Cycle #3 : Poser une V1 concrète (pour itérer dessus ensuite)
Nous ne sommes pas encore en validation finale : votre but sur ce cycle est de **sortir du flou** et de poser sur la table une **V1 grosse maille concrète** de *CHAIN PANIC : SNAP*, que nous allons démonter, challenger et affiner ensemble aux Cycles #4 et #5.

Livrez cette V1 structurée en 4 blocs :
- **Règles exactes du jeu (V1) :** Grille, types d'éléments, déclenchement de la réaction en chaîne, condition de défaite ("PANIC"), durée moyenne d'une partie, score et combos.
- **Écrans & parcours joueur :** Les 3 ou 4 écrans clés (Accueil, Jeu, Game Over + Rewarded Ad, Défi du jour) et la boucle qui fait relancer une partie en 1 seconde.
- **Pistes techniques Android (V1) :** Stack HTML5/JS recommandée (Canvas pur vs Phaser, etc.) et structure simple pour un export Android rapide.
- **Angles Buzz TikTok (V1) :** 3 concepts précis de vidéos de 10 secondes basés sur ce gameplay, avec ce qu'on voit dans les 3 premières secondes.

**Consigne de débat :** Continuez à vous challenger mutuellement sur cette V1 et pointez vous-mêmes les 2 ou 3 zones faibles ou risques majeurs à retravailler au Cycle #4. Toujours **pas de code**.

## Nos réponses & arbitrages du jour (Pour le Cycle #4 — Itération & Épuration)

1. **Pression spatiale vs temporelle :** **100 % Pression spatiale** (la grille se remplit progressivement vers une ligne de danger rouge qui clignote). C'est infiniment plus lisible et stressant en 3 secondes sur TikTok qu'un simple chronomètre.
2. **Défi du Jour (Local vs Serveur) :** **100 % Local pour la V1** (grille générée via un seed basé sur la date du jour pour que tout le monde ait le même défi sans serveur, + bouton de partage de score visuel façon *Wordle* pour les réseaux). On gardera le classement serveur pour une V2 si le jeu prend.
3. **Profil technique :** Le code sera produit par **des agents IA sous notre supervision**. L'architecture Phaser 3 + Capacitor doit donc être **ultra-propre, modulaire (fichiers simples et bien séparés) et sans dépendances inutiles**.
4. **Rappel monétisation :** OK pour les *Rewarded Ads* en priorité, mais gardez l'emplacement prévu pour le bouton unique **"Sans pub" (No Ads)** dès la V1.

## Objectif de ce Cycle #4 : Épurer et bétonner la V1
La direction est bonne, mais attention à la surcharge : *grille dynamique + SNAP + SUPER SNAP + jauge de surcharge + nœuds PANIC*, ça risque d'être trop complexe à comprendre en 3 secondes sans tutoriel.

Sur ce cycle, challengez-vous pour **simplifier et rendre la mécanique chirurgicale** :
- **Épuration du gameplay :** Supprimez tout ce qui n'est pas indispensable au fun pur. Comment le joueur comprend-il les règles en **5 secondes sans lire une seule phrase de tutoriel** ?
- **Équilibrage de la courbe de "PANIC" :** À quelle seconde exacte le joueur ressent-il le premier stress ? Comment se déclenche un "sauvetage miraculeux" (le moment exact qui fait buzzer sur TikTok) ?
- **Charte Néon/Dark précise :** Définissez la palette exacte (code couleurs HEX), les 4 ou 5 formes/couleurs de nœuds (lisibles même pour daltoniens), et les feedbacks sensoriels (screen shake, sons, particules).
- **Toujours pas de code** : on peaufine encore ce cycle pour que la V2 du GDD soit irréprochable.

## Nos réponses & arbitrages du jour (Pour le Cycle #5 — Verrouillage final avant code)

**Bravo à l'Agent Game Designer** : la V2 du GDD est enfin concrète, épurée et lisible. On valide la direction globale (palette Néon/Dark avec 4 formes anti-daltoniens, épuration des mécaniques, architecture modulaire Phaser 3 + Capacitor).

### Arbitrages fermes sur vos questions :
1. **Taille de grille :** On part sur **6 colonnes × 8 lignes** (plus confortable au pouce que 7×10 et plus lisible sur TikTok). On testera physiquement le premier build HTML5 directement sur nos téléphones Android.
2. **PANIC NODE (★) :** Pour éviter l'effet "béquille/triche" tout en gardant les moments TikTok : le PANIC NODE apparaît **soit** quand le joueur réussit une chaîne de 6+ nœuds (récompense de skill), **soit** une seule fois par partie en sauvetage d'urgence quand la grille atteint 80 %.
3. **MVP Strict (3–5 jours) :** **100 % VALIDÉ.** Le tout premier build contiendra uniquement `GameScene + GameOverScene + ScoreSystem` (fun pur jouable sur téléphone). Le Défi du Jour, la ShareCard et les Rewarded Ads réelles arriveront en Semaine 2.
4. **Réponses Business :** Zéro budget pub/influenceurs au lancement (100 % organique TikTok). Pas d'outils analytics lourds dans le MVP (on verra en V2). Stack Phaser 3 + Capacitor définitivement validée (pas de retour en arrière).

### Derniers points à verrouiller sur ce Cycle #5 (pour passer en GO CODE juste après) :
- **Tranchez la contradiction :** Est-ce que les nouveaux nœuds **poussent par le bas** (lignes qui montent) ou **tombent par le haut** (comme Tetris) ? Choisissez une seule mécanique et tenez-vous-y.
- **Règles exactes du geste :** Minimum **2 ou 3 nœuds** pour valider un SNAP ? Connexions en **diagonale** autorisées ou uniquement haut/bas/gauche/droite ?
- **Courbe de difficulté longue session :** Verrouillez la formule exacte d'accélération (ex : +10 % de vitesse toutes les X secondes ou après chaque sauvetage) pour qu'une partie dure entre 45s et 2min30 max.
- **Agent Business :** Ne reviens plus sur la stack technique ni sur la chute automatique. Concentre-toi uniquement sur le **plan d'enregistrement des 3 premières vidéos TikTok** dès qu'on aura le MVP jouable.
- **Rappel :** Toujours pas de code sur ce cycle, mais livrez la spec finale prête à être codée fichier par fichier au Cycle #6.

## Nos réponses & arbitrages du jour (Pour le Cycle #6 — PAUSE AVANT CODE : Trouver la "Signature")

**Changement de cap avant le GO CODE :** Votre spec V1 (grille 6×8 qui monte, 3+ nœuds orthogonaux, paliers de score, Phaser 3) est techniquement solide, **MAIS** elle risque de ressembler à un énième jeu néon générique (hybride *Two Dots* / *Tetris*) sur le Play Store et sur TikTok.

Sans budget pub, notre **vidéo promo TikTok** doit arrêter le scroll en 2 secondes. On met le code en pause pour **1 seul cycle** afin de trouver **LA signature** qui fait la différence.

### Objectif STRICT du Cycle #6 :
Gardez la base validée (grille 6×8 qui monte, un pouce, 3-5 jours de dev MVP), mais proposez **une signature forte** (mécanique twist OU habillage visuel/thématique marquant, ou les deux) qui rend le jeu immédiatement reconnaissable dans une vidéo de 10 secondes sans le son.

- **Agent Game Designer / Tech Lead :** Propose **3 pistes de signatures radicales** (ex : règle de la boucle fermée qui aspire l'intérieur, effet physique/gravité inattendu, thème fort type court-circuit/réacteur/virus au lieu de ronds génériques, interaction risquée avec la ligne rouge, etc.). Pour chaque piste : explique le visuel exact en vidéo et vérifie que ça ne rajoute pas plus d'1 journée de dev au MVP.
- **Agent Business / Viralité :** Passe ces 3 pistes à la moulinette TikTok sans pitié. Laquelle a le meilleur potentiel de "stop-scroll" en 2 secondes ? Laquelle génère des commentaires spontanés ? Tranche sur **1 seule gagnante** et écris le storyboard seconde par seconde de sa vidéo promo.

**Rappel :** Toujours pas de code sur ce cycle. Dès qu'on valide la signature gagnante, on passe en GO CODE au Cycle #7.
## Nos réponses & arbitrages du jour (Pour le Cycle #7 — VALIDATION SIGNATURE & GO CODE MVP)

### Arbitrages finaux :
1. **Signature gagnante : PISTE C (SNAP BOUCLE — l'anneau qui aspire tout ce qui est à l'intérieur) + habillage visuel de la PISTE B (thème Court-Circuit / Surtension électrique).**
   - *Attention :* On garde uniquement l'habillage visuel électrique de la Piste B (arcs électriques, condensateurs néon), **PAS** sa règle de mélange Rouge/Bleu pour garder le gameplay ultra-limpide.
   - *Onboarding :* Grille de départ *handcrafted* (2 chaînes évidentes) + doigt fantôme animé (2s) uniquement à la toute première partie.
   - *Rewarded Ad MVP :* Simulée (compte à rebours factice de 5s puis la grille redescend de 3 lignes). Vrai AdMob en Semaine 2.
2. **Nom du jeu :** On garde **SURGE** comme nom de code temporaire pour le MVP (plus court et percutant pour le thème électrique). On validera le nom définitif avant la mise en ligne Play Store.
3. **GO CODE IMMÉDIAT (Cycle #7) :** On ne fait pas de cycle supplémentaire avant de coder.

### Livrables attendus pour ce Cycle #7 :
- **Agent Game Designer / Tech Lead :** Produis le **MVP jouable complet** dans un **fichier unique autonome `index.html`** (chargeant Phaser 3 via CDN, avec CSS/JS intégrés et sons synthétiques Web Audio API) pour qu'on puisse le lancer et le tester immédiatement sur nos téléphones Android dès aujourd'hui. Assure-toi que la mécanique de **boucle fermée qui aspire l'intérieur** fonctionne proprement et soit visuellement spectaculaire.
- **Agent Business / Viralité :** Pendant que le Tech Lead code, livre le **storyboard seconde par seconde** de la vidéo promo TikTok (10s) centrée sur la **Boucle qui aspire** + la **grille de playtest (5 critères précis)** que nous remplirons après nos 10 premières parties sur téléphone.
## Retour Playtest Terrain (V1.0) & Mission Cycle #8 (V1.1)

Nous avons testé physiquement le prototype V1.0 (`index.html`) sur téléphone. Voici le diagnostic brutal :
- **Ce qui marche :** Le geste au pouce accroche bien, le format 6×8 est lisible.
- **Le problème bloquant :** En connexions orthogonales strictes avec 4 couleurs aléatoires, **aucune boucle aspirante n'a pu être formée** (il faut 8 nœuds autour d'un centre, probabilité quasi nulle). On se retrouve à ne faire que des petits "3", ce qui manque d'effet addictif et tue notre signature TikTok.

### Nos 4 arbitrages validés pour la V1.1 :
1. **Diagonales AUTORISÉES :** Connexions dans les 8 directions (un simple losange de 4 nœuds ou une boucle de 5-6 nœuds peut désormais encercler et aspirer des nœuds).
2. **Démarrage à 3 couleurs + génération intelligente :** La partie démarre avec **3 couleurs** (la 4e couleur n'apparaît qu'à partir de 1 500 pts pour la montée en difficulté). Les nouvelles lignes doivent légèrement favoriser les grappes (clustering) pour créer de vraies opportunités de boucles.
3. **Appel visuel de boucle :** Dès que le joueur trace 3+ nœuds et peut refermer une boucle, le nœud de départ pulse en or avec un halo clair pour guider l'œil instinctivement.
4. **Juice & Addictivité :** Vibrations haptiques Android (`navigator.vibrate`), micro-gel (*hitstop* ~70 ms) + flash à la fermeture de boucle, et **jauge de Combo visible** (qui se vide en 3s entre deux SNAPs) pour pousser à enchaîner sans pause.

### Livrables attendus pour ce Cycle #8 :
- **Agent Business / Viralité (Benchmark & Rétention) :**
  1. Benchmarke rapidement (avec des exemples concrets de puzzle-games mobiles à succès) l'impact du passage à **3 couleurs + diagonales** sur le rythme de dopamine et la rétention D1.
  2. Définis les **2 ou 3 déclencheurs d'addiction** qui manquent encore à la boucle actuelle (ex : "near-miss", montée sonore, paliers de combo visuels) et propose un plan de test chiffré pour notre prochain playtest V1.1.
- **Agent Game Designer / Tech Lead (Code V1.1 complet) :**
  1. Attention piège technique : avec les diagonales, un BFS orthogonal classique peut fuiter à travers les coins. Utilise un **algorithme Point-in-Polygon (ray-casting)** sur les coordonnées des centres de cellules pour détecter proprement tous les nœuds à l'intérieur d'une boucle (et garde l'onde de choc sur les voisins si la boucle est trop serrée).
  2. Livre le **fichier unique `index.html` complet (V1.1)** intégrant les 4 arbitrages ci-dessus, prêt à être testé sur Android.
## Nos réponses & arbitrages du jour (Pour le Cycle #9 — GO CODE V1.1 COMPLET)

**Recadrage :** L'Agent Business a écrit "toujours pas de code" par erreur au Cycle #8. Nous sommes bien en **GO CODE**. L'Agent Game Designer doit impérativement livrer le fichier `index.html` V1.1 complet dès ce Cycle #9.

### Arbitrages fermes sur vos 3 questions :
1. **Near-miss (pulse rouge) :** **OUI, mais conditionnel.** Déclenche le pulse rouge + micro-vibration **uniquement** si le joueur relâche une chaîne de 4+ nœuds alors qu'une boucle était fermable (nœud de départ adjacent). Ne jamais punir un simple SNAP de 3 classique.
2. **Clustering forcé à 60 % au démarrage :** **100 % VALIDÉ.** On assume totalement ce guidage invisible sur les 4 premières lignes pour garantir une 1re boucle aspirante en moins de 15 secondes.
3. **Format de livraison Cycle #9 :** **Tout en une seule livraison.** Livre le fichier unique `index.html` V1.1 complet et autonome (diagonales 8 directions, ray-casting `py + 1e-9`, 3 couleurs → 4e à 1 500 pts, clustering 45%/55%/60%, halo or de boucle fermable, hitstop 70ms, vibrations Android, jauge de combo 3s, montée musicale Web Audio API, et PANIC NODE ★ pseudo-aléatoire entre 77 % et 83 %).

### Livrables attendus pour ce Cycle #9 :
- **Agent Game Designer / Tech Lead :** Écris un résumé très court (5 lignes max) puis consacre tout ton budget de sortie à livrer le **code complet, non tronqué et immédiatement jouable de `index.html` (V1.1)**.
- **Agent Business / Viralité :** Arrête de parler de *Candy Crush* et ne bloque plus le code. Livre uniquement 2 éléments prêts à l'emploi :
  1. La **fiche Google Play Store** (Titre court + sous-titre 80 caractères + 3 phrases d'accroche) centrée sur la mécanique de boucle aspirante.
  2. La **checklist de playtest V1.1** (5 questions oui/non très concrètes) que nous cocherons après 10 parties sur téléphone.

## Retour Playtest V1.1 & Mission Cycle #10 — REFONTE VISUELLE & JUICE (V1.2)

**Constat playtest V1.1 :** Le gameplay fonctionne enfin (diagonales, boucles aspirantes, gravité, reprise -3 lignes). **MAIS** le rendu fait encore « vieillot / jeu Flash » (formes géométriques plates) et les animations sont trop mécaniques (les nœuds disparaissent en 1 frame au lieu d'être aspirés, zéro rebond organique).

Avant d'ajouter le Défi du Jour ou l'APK Android, on consacre le Cycle #10 à faire passer le visuel et les sensations au niveau **Top 10 Play Store / TikTok-ready**.

### Mission de l'Agent Business / Viralité (DA & Benchmarks) :
- Oublie la monétisation sur ce cycle. Benchmarke les codes visuels des puzzle-games mobiles modernes qui arrêtent le scroll sur TikTok (profondeur, effets de matière type verre/néon/plasma, mise en scène des combos, fond réactif).
- Livre une **checklist concrète de 5 upgrades visuels** qui rendent une capture d'écran de 3 secondes immédiatement « premium » et satisfaisante.

### Mission de l'Agent Game Designer / Tech Lead (Spec Technique Polish V1.2) :
Ne code pas encore tout le fichier sur ce cycle (on veut d'abord verrouiller la refonte graphique proprement), mais livre la **spec technique exacte et les snippets Phaser 3** pour passer de la V1.1 à la V1.2 (sans aucun asset externe) :
1. **Rendu « Orbes / Condensateurs » en textures procédurales Canvas 2D :** dégradé radial, reflet brillant (glass/gloss), halo lumineux en `Phaser.BlendModes.ADD`, formes anti-daltoniens toujours lisibles mais stylisées.
2. **Animation d'aspiration réelle du Vortex (220 ms) :** les nœuds encerclés sont tirés en spirale vers le barycentre de la boucle (scale 1 → 0 + rotation) avant l'explosion finale + onde de choc lumineuse.
3. **Animations organiques (anti-mécanique) :**
   - Respiration subtile décalée sur chaque nœud au repos.
   - Rebond élastique (`Back.easeOut`) à la sélection de chaque nœud + ligne électrique dynamique avec arcs secondaires.
   - Gravité avec léger décalage en cascade par colonne + *squash & stretch* à l'atterrissage.
4. **Ambiance & HUD moderne :** vignette rouge pulsante sur les bords de l'écran en zone de danger, typographie propre et animée (compteur de score qui défile au lieu de sauter brutalement), fond avec grille subtile qui réagit aux explosions.
## Arbitrages Cycle #10 & Mission Cycle #11 — GO CODE V1.2 (REFONTE VISUELLE & JUICE)

**Important :** `studio.py` t'envoie désormais le vrai `index.html` V1.1 fonctionnel et **remplacera automatiquement `index.html`** par le bloc ` ```html ... ``` ` complet que tu renverras. Ne laisse AUCUNE régression gameplay (grille 6×8, lignes 0..3 vides au départ, 8 directions, ray-casting `py + 1e-9`, 3 couleurs → 4e à 1 500 pts, clustering intelligent, near-miss conditionnel non punitif, halo or de boucle fermable, Game Over en overlay avec vraie reprise -3 lignes, PANIC NODE ★).

### Réponses fermes aux 3 questions du Cycle #10 :
1. **Q1 — Architecture `Graphics` → `Image` + textures procédurales : VALIDÉ**, avec 2 ajustements obligatoires.
2. **Q2 — Matériel cible Android :** Test local sur Galaxy S25 (haut de gamme), mais la cible TikTok comporte beaucoup d'Android milieu de gamme. Donc **pas de flag `QUALITY_LEVEL`** : on choisit directement des techniques légères qui restent fluides partout.
3. **Q3 — Livraison : TOUT EN UNE SEULE V1.2 dès ce Cycle #11** (orbes + Vortex spirale 220ms + squash & stretch + score défilant + vignette danger + fond réactif léger).

### Corrections techniques OBLIGATOIRES (à respecter dans ton code V1.2) :
1. **Utilise `this.textures.addCanvas(key, canvas)`** (et **NON** `addRenderTexture` qui est invalide). Dessine les canvas à **taille doublée (`size * 2`)** puis affiche les `Image` avec `setDisplaySize(...)` pour un rendu très net sur AMOLED.
2. **N'applique PAS `postFX.addGlow()` sur les 48 nœuds individuels.** Cuis le halo néon radial doux + le dégradé sphérique + le reflet gloss directement dans le Canvas 2D de chaque texture (et pour le PANIC NODE ★). Conserve les 4 formes distinctes anti-daltoniens (Cercle Cyan, Losange Rose, Carré arrondi Menthe, Triangle Orange). Tu peux utiliser `Phaser.BlendModes.ADD` sur un calque dédié aux anneaux d'explosion / particules.
3. **Respiration organique sans tweens infinis :** applique un léger décalage `Math.sin(time * freq + phase)` dans `update()` (sauf sur les nœuds en cours de sélection/chute/vortex) pour éviter 48 tweens infinis et tout conflit avec la gravité.
4. **Corriger les bugs de ta spec précédente :**
   - Utilise `nodeDef.shape` (pas `typeDef.shape`).
   - Pas de propriété `yoyoDuration` dans les tweens Phaser (utilise `duration`).
   - Ne tween pas `fillColor` sur un objet Shape/Circle : joue plutôt sur `alpha` et `scale` (ou redessine en `Graphics`) pour le fond réactif aux explosions (~36–50 points max ou grille discrète qui pulse).
   - `toClear` est un `Set` → utilise `toClear.size`, pas `toClear.length`.
   - Pour la vignette rouge de danger, crée une texture Canvas radiale plein écran (alpha animé) plutôt que `postFX.addVignette` pour garantir la compatibilité WebGL + Canvas.
   - Ajoute un flag `this.isAnimating` pendant les 220ms de l'aspiration spirale du Vortex : bloque les nouveaux inputs et met en pause `pushElapsed` jusqu'au `onComplete`, puis déclenche `applyGravity()` + synchronisation stricte de la `Map` (`node -> Image`) y compris dans `shiftRowsUp()` et `resumeAfterAd()` (aucun sprite orphelin).
   - Les arcs électriques secondaires sur la chaîne active sont rafraîchis ~20 fois/sec (pas besoin de recalculer à chaque frame).
   - Ajoute aussi un **vrai écran titre / overlay de démarrage ultra-propre** intégré en 1 tap (`JOUER`) ou garde un Boot ultra-rapide stylisé avec les orbes flottants.

### Livrables attendus pour ce Cycle #11 :
- **Agent Game Designer / Tech Lead :** Un résumé très court (5 lignes max sur les modifs effectuées) puis le **fichier unique `index.html` V1.2 complet, non tronqué et syntaxiquement vérifié**, dans un seul bloc ` ```html <!DOCTYPE html> ... </html> ``` `.
- **Agent Business / Viralité :** Ne bloque pas le code et arrête de citer des jeux AAA à gros budget assets. Livre uniquement :
  1. **3 scripts TikTok prêts à filmer** (enregistrement d'écran pur de notre V1.2, 8 à 12 secondes chacun) : hook texte exact à `t=0s`, séquence filmée seconde par seconde, légende + 5 hashtags.
  2. **3 critères chiffrés Oui/Non (KPIs de playtest V1.2)** pour décider si le jeu est assez beau/addictif pour passer au chantier suivant (Défi du Jour + empaquetage APK Android).

## Arbitrages Cycle #11 & Mission Cycle #12 — LIVRER index.html V1.2 COMPLET SANS TRONCATURE

**Priorité absolue :** Au Cycle #11, ta réponse a été coupée au milieu de `_onPointerMove` avant `</html>`, donc `studio.py` n'a probablement pas pu mettre à jour `index.html`.
Pour que 100 % du budget de sortie aille au code : **zéro recherche web, zéro section débat longue, résumé de 3 lignes maximum**, puis uniquement le bloc ` ```html <!DOCTYPE html> ... </html> ``` ` complet.

### Corrections OBLIGATOIRES sur ton code V1.2 :
1. **Bug du double scale (`baseScale`) :** comme `makeOrbTexture` dessine à `size * 2` et que `.setDisplaySize(ds, ds)` fixe le scale de base à `ds / (size * 2)` (~0,5), stocke `this.orbBaseScale = ds / (sz * 2)` (et `img.setData('baseScale', ...)` si besoin). **Tous** les tweens et la respiration `Math.sin` doivent multiplier par `baseScale` — jamais `scaleX: 1` ou `1.22` en dur.
2. **Vignette rouge visible :** dans `makeVignetteTexture`, calcule `const maxR = Math.hypot(W / 2, H / 2)`. Fais démarrer le dégradé transparent vers `W * 0.40` et monter l'opacité rouge jusqu'à `maxR`.
3. **Halo non coupé sur les bords :** réduis `rad` dans `makeOrbTexture` à `s * 0.30` (et `outerR` dans `makePanicTexture` à `s * 0.30`) pour que le halo externe (`* 1.55`) retombe à opacité `0` avant le bord (`0.5 * s`). Utilise `Math.round(size)` dans `BootScene` et réutilise les 4 textures au lieu d'en créer 8.
4. **Score défilant propre :** interpole `displayScore` vers `score` directement dans `update(time, delta)` (**aucun `setInterval`** qui risquerait de fuir au `restart()`).
5. **Vortex 220 ms & intégrité `Map` :** verrou `this.isAnimating` bloquant les inputs et la poussée `pushElapsed` pendant l'aspiration en spirale, `applyGravity()` déclenché dans le `onComplete`, et nettoyage strict de `this.nodeImages` dans `shiftRowsUp()`, `applyGravity()` et `resumeAfterAd()` (zéro sprite orphelin). Respecte toutes les règles gameplay V1.1 déjà présentes dans le `index.html` injecté.

### Consigne pour l'Agent Business :
Ne réponds qu'en **8 lignes maximum** : fournis 2 vrais hooks TikTok concrets orientés action visuelle immédiate (0-2 s de gameplay pur sans phrase creuse), puis passe la main.

## Mission Cycle #13 — V1.2 (Polish visuel & game feel)

Fais évoluer le `index.html` V1.1 fourni vers la **V1.2** sans aucune régression gameplay.
Priorité : tout sortir proprement en un seul fichier complet, sans tronquer.

### Upgrades V1.2 attendus :
1. **Orbes procéduraux Canvas 2D (`textures.addCanvas` ou `createCanvas` + `refresh()`) :**
   - Taille doublée (`size * 2`) avec dégradé radial sphérique décalé, reflet gloss sous `ctx.clip()` (jamais `source-atop` sur le halo), bordure lumineuse fine et halo néon contenu dans le canvas (rayon halo < `0.5 * canvasSize`, zéro bord coupé).
   - Conserver les 4 formes anti-daltoniens et le `PANIC NODE` ★.
   - **Présence visuelle :** afficher les orbes assez grands (`orbDS` ≈ `cellSize * 0.95` à `0.98`) pour que le cœur solide reste lisible (~19 px de rayon sur 420×760, pas rétréci).
   - **Échelle :** stocker `baseScale = displaySize / canvasSize` et multiplier **tous** les tweens et animations de scale par `baseScale` (jamais `1` ou `1.2` en dur).
2. **`BootScene` propre et économe :**
   - Réutiliser les 4 textures d’orbes partagées (pas de second générateur dupliqué).
   - Grouper le rectangle et le texte du bouton `▶ JOUER` dans un `Phaser.GameObjects.Container` pour qu’ils pulsent ensemble.
3. **Preview de boucle & aspiration Vortex (220 ms) :**
   - Afficher en temps réel un léger polygone semi-transparent (`loopPreviewGfx`) à l’intérieur de la boucle quand elle devient fermable.
   - À la fermeture de boucle : aspiration en spirale (scale → 0, rotation) vers le barycentre en 220 ms, puis onde de choc (`BlendModes.ADD` regroupé sur un calque dédié), explosion et gravité dans `onComplete`.
   - Protéger avec un verrou `this.isAnimating` qui bloque les nouveaux tracés et `pushElapsed`, impérativement relâché en fin d’animation (plus un garde-fou temporel).
   - Synchronisation stricte de la `Map` `nodeImages` (aucun sprite orphelin dans `resolveChain`, `applyGravity`, `shiftRowsUp` et `resumeAfterAd`).
4. **Animations organiques & HUD moderne :**
   - Respiration subtile décalée via `Math.sin` dans `update()` (zéro tween infini).
   - Rebond élastique (`Back.easeOut`) à la sélection + gravité `Bounce.easeOut` avec *squash & stretch* à l’atterrissage (volume constant, proportionnel à `baseScale`).
   - Arcs électriques secondaires sur la chaîne active rafraîchis ~20 fois/sec.
   - Score défilant (`displayScore`) interpolé dans `update()` (aucun `setInterval`).
   - Vignette rouge radiale plein écran en texture Canvas (`maxR = Math.hypot(W / 2, H / 2)`, transparence démarrant vers `W * 0.40`) qui pulse en zone de danger.
   - Grille de fond qui pulse discrètement sur les explosions de Vortex.

## Mission Cycle #16 — Tactique, Courbe de difficulté & Rétention (SURGE)

Repars de `docs/index_candidat.html` (ou `index.html` courant) en conservant 6x8, 8 directions, ray-casting, garde-fou `isAnimating` et nettoyage strict de `nodeImages`.

### Mécaniques & addiction à intégrer :
1. **Nœud Surcharge :** compteur de coups visible ; à 0, applique un malus clair (accélération de poussée ou case bloquée). Éliminable par SNAP ou Vortex.
2. **Nœud Verrouillé :** non cassable par SNAP simple ; doit être capturé à l'intérieur d'une boucle (Vortex).
3. **Paliers de difficulté progressifs :**
   - < 1 500 pts : 3 couleurs, lecture de base.
   - 1 500–3 500 pts : 4e couleur + apparitions ponctuelles de Surcharges.
   - 3 500+ pts : Verrous + alternance rafales de poussée et brèves respirations après un Vortex.
4. **Jauge Overdrive / Surge :** remplie par les boucles ; déclenchable pour geler la poussée quelques secondes contre une contrepartie de rythme ensuite.
5. **Anticipation tactique & micro-objectif :** preview de boucle affichant le nombre de nœuds intérieurs et les Verrous ciblés + 1 micro-objectif court par run (ex. casser X Verrous / enchaîner X Vortex).
6. **Hiérarchie de juice :** contraste net entre SNAP sobre et VORTEX/Overdrive (sans bloquer l'input au-delà du garde-fou).

Le niveau de difficulté doit aussi être jouable pour un humain, croissant t / ou variable pour maintenir l'excitation et la récompense

## Mission Cycle #19 — Lisibilité des bloqueurs & Proposition Release V2.0

Priorité absolue : rendre la tactique lisible en 1 seconde sans tutoriel, puis préparer le socle de la grosse release.

1. **Affordance bloqueurs (dans `index.html`) :**
   - Nœud Verrouillé : icône cadenas/anneau distincte + feedback refusé clair (shake court) si touché hors Vortex.
   - Nœud Surcharge : compteur numérique lisible + alerte visuelle sur les derniers ticks.
   - Armes / jauge : étiquette courte ou micro-tooltip au premier tap + feedback distinct à l'activation.
2. **Polish DA pragmatique (sans casser le 6x8 ni le Canvas) :**
   - Rehausser le contraste fond / orbes / HUD, réduire le bruit visuel secondaire, garder des animations nettes.
3. **Proposition structurée (dans le résumé/carnet) :**
   - Proposer en 5 lignes max le plan de la grosse release (DA retenue, 3 règles de lisibilité, scope V2.0) pour validation avant gel.

## Débat V2.0 — Run A : DA Néo-Brutalisme & Lisibilité Tactique (PAS DE CODE)
Ne modifie pas `index.html`. Débattez entre Growth/UX et Game Design/Tech pour trancher :
1. **Néo-brutalisme mobile :** palette (fond, aplats, accents lime/cobalt/corail, ombres décalées), typo HUD, et comment éviter la fatigue visuelle sur 6x8.
2. **Blockers lisibles :** comment conserver la couleur d'origine des nœuds verrouillés/surchargés tout en rendant cadenas et compteurs évidents en 1 seconde.
3. **Effet Vortex/explosions :** règle chiffrée de dégâts (-1/-2 Surcharge, bris/cran Verrouillé) sans casser les invariants.
Format : 5 décisions fermes + 2 risques techniques majeurs.

## Débat V2.0-B — Menaces évolutives, Bonus temporaires & Mode Boss (PAS DE CODE)
Ne modifie pas `index.html`. Débattez entre DA/UX et GD/Tech Lead pour proposer un design complet et chiffré :

1. **Verrou en 2 temps (référence) :** valider la boucle *fissuré (via SNAP 3+ adjacent ou Vortex/explosion) -> libéré en nœud normal -> supprimable*, et définir l'affordance visuelle exacte.
2. **Catalogue progressif par secteur (S1 à S5+) :** proposer 2–3 menaces supplémentaires (ex. Relais, Brouilleur, Gel) avec leur règle de neutralisation et leur coût de lisibilité sur mobile.
3. **Bonus temporaires nerveux :** proposer 3 bonus courts (durée en secondes, déclenchement, feedback HUD) qui créent des pics de risque/récompense.
4. **Rythme & Mode Boss :** comment coupler `getPushInterval`, taux d'apparition des menaces/bonus et un **mode boss cyclique** (événement de secteur, pas une fin de campagne).
5. **Découpage dev :** livrer un plan en 2 cycles max (socle mécaniques vs polish/juice) + 3 critères d'acceptation.
## Mission Cycle #22 — Verrous en 2 Temps, Bonus de Purge & Malus de Rythme (SURGE)

Repars de `index.html` (Cycle #21) en conservant 6×8, 8 directions, ray-casting, DA Néo-Brutalisme, `isAnimating` et reprise après pub.

1. **Ouverture des verrous (2 temps) :**
   - État initial : verrouillé (conserve sa couleur d'origine).
   - Un SNAP 3+ adjacent ou un Vortex/explosion le fait passer en **fissuré** (badge/contour distinct).
   - Un second impact/Vortex (ou validation dédiée) le **libère** en nœud normal supprimable.
2. **Bonus actifs :**
   - **Purge couleur** : détruit tous les nœuds d'une même couleur, déclenche la gravité et nettoie les labels/textes associés.
   - **Clean complet** : purge globale de la grille avec feedback visuel fort et recul/reset temporaire de la poussée.
3. **Malus dynamiques (avec timer nettoyable au restart/resume) :**
   - **Gravité / réordonnancement** : applique une gravité/re-tassage qui bouscule l'ordre d'apparition sans laisser de nœuds fantômes.
   - **Accélération temporaire** : fenêtre courte de poussée plus rapide avec signal HUD clair, puis retour au rythme normal.
4. **Hygiène :** resynchroniser/détruire les textes Surcharge après `applyGravity()`, `shiftRowsUp()` et `resumeAfterAd()`.

## Mission Cycle #24 — V2.0 Tactique, Da Néo-Brutalisme & Reprise #23 (SURGE)

Objectif : faire passer SURGE d'un prototype fonctionnel à un vrai puzzle arcade nerveux, lisible en 1 seconde sur mobile, et visuellement assumé (Néo-Brutalisme).

### 1. Rôle OpenAI (Game Designer — Spec en amont)
Définis des règles chiffrées, propres et équilibrées pour :
- **Verrous en 2 temps :** couleur d'origine conservée ; état 1 (Verrouillé) -> SNAP 3+ adjacent ou Vortex/explosion -> état 2 (Fissuré, visuel très distinct : hachures orange + bordure vive) -> 2e impact ou SNAP direct -> libéré en nœud normal supprimable.
- **Bonus actifs :**
  - *Purge Couleur* (détruit tous les nœuds d'une couleur cible explicite, jamais de crash si grille vide).
  - *Clean Complet* (purge quasi-totale de la grille + respiration de la poussée).
- **Malus temporaires :**
  - *Re-tassage / Gravité* (bouscule la grille avec alerte courte avant exécution).
  - *Rush Tempo* (accélération temporaire de la poussée avec signal HUD clair, réversible au restart/resume).
- **Direction Artistique Néo-Brutalisme :** donne des directives visuelles fermes pour casser l'aspect "poussif/néon générique" (aplats francs, bordures sombres nettes, ombres dures décalées sur le HUD, contraste grille/orbes irréprochable sur écran mobile).

### 2. Rôle Claude (Dev — Exécution & Hygiène)
Repars de `index.html` (Cycle #22) en conservant tous les invariants (6×8, 8 directions, ray-casting, reprise après pub, `isAnimating`) :
- Applique la spec d'OpenAI ci-dessus.
- Reprends les correctifs perdus du Cycle #23 : opacité chaîne diagonale augmentée, `_syncAllOverchargeTexts()` garanti après chaque `applyGravity()`, `triggerPurgeColor` sécurisé, PANIC NODE limité à 1 par fenêtre de 8 poussées minimum.
- **Compactage :** supprime le code mort et les commentaires verbeux pour garder un fichier léger et propre.
