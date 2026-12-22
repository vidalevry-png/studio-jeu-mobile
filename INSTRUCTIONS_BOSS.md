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

