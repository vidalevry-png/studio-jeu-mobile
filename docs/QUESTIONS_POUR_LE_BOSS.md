# Synthèse Débat Stratégie & Rythme — Cycle #36 (2026-12-23 16:32)

*(Round 1 : `gpt-6.3-astra` | Round 2 : `claude-opus-5-6` [94218 in / 30040 out] | Round 3 : `gpt-6.3-astra`)*

*(Blueprint complet aussi enregistré dans `docs/DEBATE_BLUEPRINT.md`. Détail complet R1/R2/R3 dans `docs/JOURNAL_DEBATS.md`.)*

## Arbitrage Final (Round 3)
# SURGE — Cycle #36 · Round 3
# BLUEPRINT FINAL V3 — « APPEL »

**Décision de direction : SURGE devient un puzzle offensif de prise de risque, et non plus un jeu de survie perturbé par des événements aléatoires.**

A avait raison sur la nécessité de rendre le futur visible et de créer un coût d'opportunité entre les pouvoirs. B a identifié une inversion fondamentale du gameplay que A avait manquée : **le jeu récompense davantage la facilité que la maîtrise géométrique.**

Je retiens la vision de A, les corrections structurelles de B, mais je rejette leur architecture de score respective.

| Débat | Arbitrage final |
|---|---|
| Carré 2×2 destructeur | **B gagne. Suppression de l'explosion.** |
| Prochaine rangée exacte | **Consensus.** |
| PUSH avec ×2 sur une pièce quelconque | Rejeté : condition trop permissive |
| Mise cumulative jusqu'à ×4 | Rejetée : encourage l'empilement plutôt que la préparation |
| Réserve commune | **A gagne sur le principe, B sur la rareté.** |
| Quatre pouvoirs ou deux | **B gagne. Deux pouvoirs.** |
| Sprint 90 s ou survie infinie | **Ni l'un ni l'autre : course au score sur 30 rangées.** |
| Rythme | Tempo joueur sur pression progressive et prévisible |
| Aléatoire | Conservé dans les problèmes proposés, retiré des récompenses |

## La promesse commerciale

> **Vois la prochaine ligne. Appelle-la. Encercle pour marquer double.**

C'est la mécanique qui doit vendre SURGE en dix secondes de vidéo.

---

# 1. Diagnostic racine validé

Le constat du fondateur est justifié. Il ne s'agit pas simplement d'un problème de difficulté ou de vitesse.

Les constats techniques ci-dessous s'appuient sur la lecture statique rapportée au Round 2. Je n'ai pas les fichiers sources directement accessibles dans ce round : les comportements d'exécution et les clés de configuration restent à confirmer avant production.

- **La récompense est inversée.** Un carré vide de quatre pièces peut actuellement rapporter 1 520 points contre 310 pour un véritable encerclement. Les verrous présentent une inversion comparable. Le joueur apprend donc à chercher le raccourci plutôt qu'à maîtriser le Vortex.
- **Le futur est invisible et parfois physiquement injuste.** Rangée générée au moment de son insertion, déplacement pendant le tracé, décalage potentiel entre position tactile et position visuelle : impossible de construire une intention fiable.
- **La pression est produite par trop de systèmes concurrents.** Surtension, Tassement et vague modifient essentiellement la même chose : le moment où monte la prochaine rangée. Leur superposition crée de la confusion plutôt que de la profondeur.
- **Les récompenses sont insuffisamment méritées et insuffisamment concurrentes.** Stocks indépendants, PURGE surpayée, multiplicateurs aléatoires, Panic et gestes secondaires détournent le joueur du puzzle central.
- **La progression et la configuration ne constituent pas une source de vérité fiable.** Progression par score, probabilités hostiles par case sans plafond, propriétés potentiellement inutilisées et valeurs nulles remplacées par des valeurs par défaut rendent le comportement difficile à maîtriser et à équilibrer.

**Conclusion : le premier chantier n'est pas d'ajouter une mécanique. C'est de restaurer la causalité entre intention, geste, résultat et récompense.**

---

# 2. Les quatre piliers stratégiques retenus

## Pilier 1 — La géométrie mérite la récompense

Une boucle ne devient un Vortex que si elle encercle réellement quelque chose.

La fermeture d'une boucle vide reste autorisée, mais elle ne déclenche aucun effet spécial.

**Je retire explicitement la recommandation de A de conserver intégralement le comportement actuel du Vortex.**

Nous conservons sa géométrie, pas son anomalie économique.

## Pilier 2 — Le futur est visible et exploitable

Une rangée NEXT exacte est affichée en permanence. Le joueur peut attendre son arrivée ou l'appeler immédiatement pour préparer un Vortex bonifié.

Le hasard fournit les problèmes. **Le joueur choisit quand et comment les résoudre.**

## Pilier 3 — Une ressource rare, deux dépenses concurrentes

Une réserve commune de quatre crans, alimentée exclusivement par les véritables Vortex.

Deux pouvoirs :

- **PURGE :** transformer la géométrie.
- **SURGE :** acheter du temps.

Le joueur choisit entre modifier son plateau ou préserver une opportunité.

## Pilier 4 — Une quantité de matière finie, un rythme choisi

Une partie propose 30 nouvelles rangées, après quatre rangées initiales.

L'expert ne gagne pas parce que le jeu lui distribue davantage de cadeaux. Il gagne parce qu'il transforme mieux la même quantité de matière, prend davantage de risques et réalise davantage de véritables captures.

---

## Élagage définitif

| Mécanique | Décision V3 |
|---|---|
| Grille 6×8, huit directions | **Conserver** |
| Fermeture physique du Vortex | **Conserver** |
| Ray-casting `py + 1e-9` | **Conserver** |
| Explosion des boucles vides | **Supprimer** |
| Auto-bonus ×2 | Supprimer ; fonction transférée à APPEL |
| Auto-bonus ⚡ | Supprimer |
| Auto-bonus 💥 | Supprimer |
| PURGE | Transformer en pouvoir ciblé |
| FREIN | Fusionner dans SURGE |
| CLEAN | Fusionner dans PURGE |
| SURGE | Transformer en pouvoir temporel |
| Stocks et jauges indépendantes | Supprimer |
| Panic | Supprimer |
| Gestes secondaires et ReflexPad | Supprimer |
| Atelier des gestes | Retirer du parcours principal |
| Combo temporel rémunéré | Supprimer |
| Surtension automatique | Remplacer par le risque volontaire |
| Tassement | Supprimer |
| Double poussée automatique | Supprimer |
| Gel | Supprimer ; rôle absorbé par les verrous |
| Respirations automatiques | Supprimer |
| Pénalité post-SURGE | Supprimer |
| Secteurs par score | Remplacer par progression en rangées |

Les sprites existants restent disponibles dans `assets/sprites/`. On supprime leurs fonctions parasites, pas le patrimoine artistique.

**Bilan : un geste principal, un pari, deux pouvoirs, deux menaces.**

---

# 3. Règles exactes du Blueprint V3

## 3.1. Le Vortex : rétablir la hiérarchie du skill

### Règles définitives

- Une chaîne valide relie au moins trois pièces de même couleur.
- Les huit directions restent autorisées.
- Une boucle vide est résolue comme une chaîne normale.
- Une boucle fermée contenant au moins une pièce valide strictement à l'intérieur devient un Vortex.
- Le Vortex efface son contour et les pièces libres capturées.
- Les verrous encerclés subissent deux crans de dégâts.
- Aucun effacement automatique du voisinage extérieur.
- Un Vortex rapporte exactement un cran d'énergie, hors activation de SURGE.

### Nouveau rapport effort/récompense

| Coup | Score V3 indicatif | Énergie |
|---|---:|---:|
| Chaîne de 3 | 30 | 0 |
| Carré 2×2 vide | 40 | 0 |
| Chaîne de 6 | 60 | 0 |
| Losange de 4 avec 1 proie | 90 | +1 |
| Losange de 4 avec verrou intact | 90 | +1 |
| Boucle de 8 avec 5 proies normales | 210 | +1 |
| Même boucle réussie après APPEL | **420** | +1 |

Le carré reste utile pour nettoyer une zone. Il cesse simplement d'être le meilleur coup du jeu.

### Signal visuel en une seconde

- Chaîne normale : trait électrique blanc.
- Boucle vide : fermeture blanche, sans aspiration.
- Vortex valide : intérieur coloré, contour électrique renforcé.
- Vortex bonifié : contour or et prévisualisation `×2`.

La prévisualisation doit permettre au joueur de connaître la nature du coup **avant de relâcher le pouce**.

| Débutant — 3 secondes | Hardcore — 50e partie |
|---|---|
| « Je dois entourer quelque chose. » | « Je privilégie les contours qui capturent plusieurs proies, détruisent des verrous et préparent la gravité suivante. » |

---

## 3.2. NEXT : le futur devient une partie du plateau

### Arbitrage des solutions

| Solution | Lecture immédiate | Profondeur | Coût visuel | Verdict |
|---|---|---|---|---|
| Une rangée exacte | Excellente | Élevée | Faible | **Retenue** |
| Deux rangées exactes | Moyenne | Très élevée | Élevé | Rejetée |
| Radar synthétique des menaces | Bonne | Faible | Faible | Rejeté |

### Règles

- Une seule rangée future de six pièces.
- Alignement exact avec les colonnes du plateau.
- Couleurs et menaces intégralement visibles.
- Génération immédiatement après l'insertion précédente.
- Aucune modification de la rangée déjà annoncée.
- Aucun nouveau tirage lors d'un APPEL.
- Graine locale reproductible pour les tests.
- Hauteur visuelle cible : **36 à 40 px logiques**, à adapter aux deux formats.

La génération devra prendre en compte le secteur de destination de la rangée, et non celui du plateau au moment de sa prévisualisation.

### HUD cible

```text
       12 480                 17/30

       ┌─────────────────────┐
       │                     │
       │                     │
       │     GRILLE 6×8      │
       │                     │
       │                     │
       │                     │
       └─────────────────────┘

       ━━━━━━━━━━━━━━━──── 2,1 s
 NEXT   🔴  🔵  🔵  🔒  🟢  🟣

              ◆ ◆ ◆ ◇

       [ PURGE ] [ APPEL ] [ SURGE ]
          2         ×2         3
```

**NEXT n'est pas un bouton.** Le pouce ne doit pas cacher les informations qui permettent de prendre la décision.

APPEL reçoit son propre emplacement central dans le dock.

### Signal visuel en une seconde

Les six pièces de NEXT sont légèrement désaturées. La barre de progression indique la montée à venir. Pendant la dernière seconde, le contour de NEXT devient plus intense.

Aucune fenêtre explicative n'est nécessaire pour comprendre qu'elles vont monter.

| Débutant — 3 secondes | Hardcore — 50e partie |
|---|---|
| « Voilà les prochaines pièces. » | « Je garde cet arc bleu parce que la deuxième colonne de NEXT peut fermer mon futur Vortex. » |

---

## 3.3. APPEL : la mécanique signature de SURGE

C'est ici que je tranche entre A et B.

### Pourquoi je refuse le ×2 de A

Faire participer une seule pièce de la nouvelle rangée à une chaîne quelconque est trop facile.

La mécanique récompenserait surtout la capacité à appuyer sur APPEL régulièrement.

### Pourquoi je refuse la mise ×4 de B

Une mise cumulative présente un risque de stratégie dominante :

1. Construire un Vortex déjà prêt.
2. Appeler trois rangées.
3. Encaisser immédiatement ×4.

Dans cette situation, le joueur pourrait presque ignorer les couleurs de NEXT. La densité supplémentaire pourrait même faciliter sa résolution.

Ce serait spectaculaire, mais stratégiquement moins cohérent avec la promesse du futur visible.

### Décision finale : le Vortex d'APPEL

> **Appeler une ligne permet de doubler un Vortex dont le contour utilise au moins une pièce de cette ligne, avant la prochaine poussée automatique.**

Le joueur doit exploiter la matière qu'il a volontairement fait entrer.

### Règles exactes

| Paramètre | Règle V3 |
|---|---|
| Déclenchement | TAP sur APPEL |
| Insertion | Immédiate, sans nouveau tirage |
| Horloge automatique | Continue sans remise à zéro |
| Fréquence | 1 APPEL maximum par intervalle automatique |
| Récompense | ×2 sur un Vortex éligible |
| Condition | Au moins une pièce appelée sur le contour |
| Chaîne normale | Score normal, pari conservé |
| Vortex non éligible | Score normal, pari conservé |
| Expiration | Prochaine poussée automatique |
| Après réussite | Retour à ×1 |
| Dernières 1,2 s | APPEL indisponible hors suspension |
| Plateau incapable d'absorber la ligne | APPEL refusé |
| Pendant SURGE | APPEL autorisé si le quota reste disponible |
| Cumul de multiplicateurs | Impossible |

Les pièces appelées conservent leur identité après une chute gravitaire. On suit les pièces, pas leurs anciennes coordonnées.

Une PURGE ne recrée pas les pièces marquées qu'elle détruit.

### Pourquoi le risque est réel

Un APPEL :

- Ajoute six pièces.
- Ne donne pas de temps supplémentaire.
- Avance la progression de difficulté.
- Consomme une partie du budget de 30 rangées.
- Peut produire exactement zéro point supplémentaire si le joueur échoue.

Ce n'est pas un bouton bonus. C'est un pari.

### Signal visuel en une seconde

- Les six nouvelles pièces reçoivent un contour or.
- L'indication `VORTEX ×2` apparaît près de la barre de poussée.
- Si le tracé devient éligible, l'intérieur de la boucle s'illumine en or.
- À la réussite, un unique slam comic `VORTEX ×2!`.

| Débutant — 3 secondes | Hardcore — 50e partie |
|---|---|
| « J'appelle la ligne et je peux gagner double. » | « Je vérifie la colonne, la couleur, la hauteur disponible et le temps nécessaire avant d'engager six pièces supplémentaires. » |

**C'est cette mécanique, et non le nombre de pouvoirs, qui doit porter le plafond de maîtrise.**

---

## 3.4. Bonus : une économie entièrement contrôlée par le joueur

### Réserve commune

| Action | Gain |
|---|---:|
| Chaîne de 3 à 20 pièces | 0 |
| Boucle vide | 0 |
| Vortex valide | +1 |
| Vortex d'APPEL | +1 |
| Effet d'un pouvoir | 0 |
| Coup pendant SURGE | 0 |

Capacité : **4 crans**.

Départ : **0 cran**.

Tout gain au-delà de quatre est perdu.

Il n'existe ni recharge temporelle, ni recharge aléatoire, ni recette dépendante d'une couleur particulière.

**Le Vortex est la recette de fabrication de l'énergie.**

Les couleurs restent consacrées à la résolution spatiale du puzzle.

---

### PURGE — Transformer le plateau

**Coût : 2 crans.**

Interaction exclusivement à un pouce :

1. TAP sur PURGE.
2. TAP sur une pièce de la couleur désirée.
3. Suppression des pièces libres de cette couleur et retrait d'un cran aux verrous correspondants.

Un second TAP sur le bouton ou hors du plateau annule la sélection.

L'horloge continue pendant le ciblage. Une montée annule un ciblage non confirmé, sans dépense.

#### Effets

- Retire toutes les pièces libres de la couleur choisie.
- Retire un cran aux verrous de cette couleur.
- Peut éliminer une Surcharge de cette couleur.
- Ne rapporte aucun point direct.
- Ne produit aucune énergie.
- Ne provoque aucun effet en chaîne gratuit.

CLEAN est absorbé dans PURGE.

**Décision stratégique :** supprimer une couleur dominante pour survivre, ou une couleur minoritaire pour faire tomber deux pièces dans une configuration parfaite ?

---

### SURGE — Acheter une fenêtre tactique

**Coût : 3 crans.**

**Durée centrale : 2,4 secondes.**

- Suspend la montée automatique.
- Conserve la progression exacte de l'intervalle.
- Autorise les chaînes, les Vortex et APPEL.
- Ne multiplie pas les points.
- Ne recharge pas l'énergie.
- Ne modifie pas la rangée NEXT.
- Ne crée aucune pénalité lors de la reprise.
- Une activation maximum par intervalle automatique.

L'indisponibilité de fin d'intervalle d'APPEL est levée pendant SURGE tant qu'il reste au moins 1,2 s de temps jouable avant la prochaine montée, suspension comprise.

FREIN est absorbé dans SURGE.

### Pourquoi SURGE n'accorde plus automatiquement ×2

Parce que le multiplicateur doit avoir une seule origine compréhensible : **la réussite du pari APPEL**.

Un joueur ne doit jamais se demander si son ×2 vient d'un bonus aléatoire, d'un combo, d'une activation spéciale ou de sa prise de risque.

---

### Recalcul de l'économie demandé par B

B avait raison sur le défaut du modèle A.

Avec une chaîne de cinq toutes les 1,5 seconde, l'ancien projet remplissait quatre crans en six secondes. Une suspension de 3,5 secondes pouvait alors représenter :

**3,5 / (6 + 3,5) = 36,8 % du temps.**

C'était excessif.

En V3, conservons cette vitesse hypothétique de jeu, mais distinguons le taux de véritables Vortex.

| Fréquence des Vortex parmi les coups | Temps pour obtenir 3 crans | Part théorique du temps sous SURGE |
|---|---:|---:|
| 10 % | 45 s | 5,1 % |
| 20 % | 22,5 s | 9,6 % |
| 25 % | 18 s | 11,8 % |
| 33 % | ≈ 13,6 s | ≈ 15 % |
| 50 % | 9 s | 21,1 % |

Hypothèse maximaliste : toutes les ressources sont dépensées dans SURGE dès que possible, sans PURGE.

La cible initiale pour un joueur expérimenté est une suspension effective de **8 à 18 % du temps**, à vérifier par les traces locales.

C'est nettement plus sain que 37 %, mais cela ne prouve pas encore que le taux réel de Vortex sera suffisant.

### Coûts d'opportunité

| Situation | Décision |
|---|---|
| Réserve à 2, plateau presque plein | PURGE maintenant ou attendre le troisième cran ? |
| Réserve à 3, NEXT parfaite | SURGE puis APPEL pour sécuriser le Vortex ×2 |
| Réserve à 4, deux couleurs gênantes | Deux PURGE successives possibles |
| Réserve à 4, danger temporel | SURGE, puis conservation d'un cran |
| Plateau propre et réserve pleine | Dépenser pour continuer à produire de l'énergie ou conserver une assurance ? |

| Pouvoir | Débutant — 3 secondes | Hardcore — 50e partie |
|---|---|---|
| PURGE | « J'efface cette couleur. » | « Je sacrifie des points potentiels pour reconstruire une géométrie plus rentable. » |
| SURGE | « J'arrête la montée. » | « Je fige l'échéance pour préparer un APPEL, mais je renonce à l'énergie des Vortex pendant cette fenêtre. » |

---

## 3.5. Contre-jeu définitif des malus

**Deux véritables familles de menaces suffisent.**

### A. Verrou — Problème géométrique

Un verrou conserve sa couleur et possède deux crans.

| Action | Effet |
|---|---:|
| Chaîne valide adjacente dans les huit directions | −1 cran |
| Contour de Vortex adjacent | −1 cran |
| Verrou strictement encerclé | −2 crans |
| PURGE de sa couleur | −1 cran |
| Autre couleur supprimée par PURGE | Aucun |

Un même verrou ne reçoit qu'un impact par résolution. L'encerclement prévaut sur l'adjacence.

À zéro cran, la pièce retrouve sa couleur jouable et reste sur le plateau.

**Signal visuel :**

- Deux crans : cadenas plein.
- Un cran : cadenas fissuré.
- Zéro : éclat `CRACK!`, puis pièce libre.

Le joueur peut choisir entre plusieurs petits coups ou une réponse géométrique immédiatement décisive.

---

### B. Surcharge — Menace convertible

Je retiens la mèche proposée par B, mais pas son explosion de voisinage pouvant supprimer une grande partie du plateau.

Nous venons de supprimer cette anomalie sur le carré. Inutile de la réintroduire ailleurs avant d'avoir démontré sa nécessité.

#### Règles

- Une Surcharge possède une couleur et **trois crans de mèche**.
- Chaque nouvelle rangée introduite après son apparition retire un cran.
- Les APPEL volontaires font également avancer cette mèche.
- À zéro, la Surcharge devient un verrou intact.
- Aucun changement caché du temps de poussée.

| Résolution | Récompense |
|---|---|
| Chaîne incluant la Surcharge | Désamorçage et valeur normale de la pièce |
| Surcharge strictement encerclée | Valeur de capture et bonus de 30 points |
| PURGE de sa couleur | Suppression sans récompense |
| Mèche arrivée à zéro | Transformation en verrou à deux crans |

Une Surcharge devient donc une cible intéressante pour un expert.

L'appeler volontairement peut être rentable. Mais appeler d'autres rangées trop vite peut également provoquer sa transformation avant sa résolution.

**C'est une interaction émergente entre danger et tempo, sans nouvelle jauge.**

---

### C. Surtension — Remplacement fonctionnel

La Surtension automatique disparaît.

Sa fonction dramatique est reprise par APPEL :

- Le joueur provoque volontairement une accélération.
- Il sait exactement ce qui va arriver.
- Il peut en tirer une récompense.
- Il peut décider de ne pas prendre ce risque.

### D. Tassement — Suppression

Le Round 2 a établi qu'il s'agit essentiellement d'une poussée anticipée, et non d'une déformation stratégique particulière.

Il n'a plus de rôle distinct.

### E. Gel — Suppression

Le blocage temporaire indépendant du joueur est supprimé.

L'obstacle spatial est déjà couvert par les verrous, qui disposent d'un contre-jeu actif et visible.

### Synthèse

| Menace | Débutant — 3 secondes | Hardcore — 50e partie |
|---|---|---|
| Verrou | « Joue à côté ou entoure-le. » | Détruire plusieurs crans avec une seule géométrie |
| Surcharge | « Attrape-la avant zéro. » | La conserver pour une capture bonifiée avant le prochain APPEL |
| Surtension | « C'est moi qui fais monter. » | Choisir le moment où la pression augmente |
| Tassement | Supprimé | Aucune perturbation parasite |
| Gel | Supprimé | Toute immobilisation possède désormais une réponse déterministe |

---

# 4. Architecture de rythme : décision finale

## 4.1. Comparaison des trois architectures

| Critère | Vagues automatiques | Tempo joueur | Contrats de secteurs |
|---|---:|---:|---:|
| Agence stratégique | 3/5 | **5/5** | 3/5 |
| Compréhension immédiate | 4/5 | **5/5** | 3/5 |
| Plafond de maîtrise | 4/5 | **5/5** | 4/5 |
| Potentiel TikTok | 5/5 | **5/5** | 3/5 |
| Rejouabilité | 4/5 | **5/5** | 4/5 |
| Simplicité de production | 4/5 | **4/5** | 3/5 |
| **Total prévisionnel** | **24/30** | **29/30** | **20/30** |

Ces notes sont des arbitrages de conception, pas des résultats utilisateurs.

## Verdict : tempo joueur exclusivement

La progression par rangées n'est pas une seconde architecture de rythme. Elle constitue simplement la courbe de pression de base.

Il n'y aura :

- Ni assaut automatique indépendant.
- Ni phase de répit imposée.
- Ni contrat obligatoire.
- Ni modification soudaine de la vitesse.

La respiration est produite par le joueur lorsqu'il réussit un bon nettoyage, libère suffisamment de place ou choisit de dépenser SURGE.

---

## 4.2. Pourquoi je refuse à la fois le Sprint 90 et la survie infinie

### Le défaut du Sprint 90

À proximité de la fin, l'espace vital perd progressivement sa valeur.

Un joueur peut être incité à appeler une rangée supplémentaire sans avoir à assumer les conséquences à long terme.

De plus, le jeu risque de couper brutalement une excellente séquence.

### Le défaut de la survie infinie

Elle ne garantit pas naturellement une durée maximale de trois minutes.

Un expert capable de maintenir son débit de destruction au-dessus du débit entrant peut prolonger une partie bien au-delà du format recherché.

Elle favorise également la comparaison par durée plutôt que par efficacité.

### La solution V3 : **RUN 30**

- Départ : quatre rangées occupées, soit 24 pièces.
- 30 rangées supplémentaires.
- 180 pièces introduites pendant le run.
- **204 pièces proposées au total.**
- Défaite si une montée automatique provoque un débordement.
- Victoire de parcours après résolution de la fenêtre suivant la dernière arrivée.
- Objectif principal : le meilleur score.

Une fois la trentième ligne introduite, NEXT affiche `FINISH`. L'échéance suivante termine la partie sans introduire de rangée supplémentaire.

Si la trentième ligne est appelée volontairement, le joueur conserve uniquement le temps restant dans l'intervalle en cours.

Aucun bonus de survie artificiel. Aucune conversion automatique des pièces restantes en points.

**Chaque joueur dispose du même budget de matière. L'excellence consiste à mieux le transformer.**

---

## 4.3. Courbe de pression V3

| Rangées déjà introduites | Intervalle automatique | Couleurs | Distribution des menaces |
|---|---:|---:|---|
| 0–5 | 5,4 s | 3 | Aucune |
| 6–13 | 4,8 s | 4 | 1 verrou toutes les 3 rangées |
| 14–23 | 4,2 s | 4 | Alternance verrou / neutre / surcharge / neutre |
| 24–29 | 3,6 s | 4 | 2 rangées menacées sur 3 |
| 30 | Fenêtre finale de 3,6 s si arrivée automatique | — | FINISH |

La durée d'un intervalle est fixée à son ouverture. Un changement de secteur provoqué par APPEL ne raccourcit jamais rétroactivement l'intervalle en cours.

Maximum : **une nouvelle menace par rangée** pour le premier prototype.

La position de cette menace reste variable, avec une distribution contrôlée pour éviter sa répétition excessive dans une même colonne.

### Pourquoi un seul obstacle maximum ?

Parce que la correction du carré 2×2 retire une quantité importante de destruction gratuite.

Nous ne devons pas simultanément :

- Réduire fortement le débit de nettoyage.
- Ajouter des rangées volontaires.
- Maintenir les 2,8 cases hostiles moyennes rapportées pour le dernier secteur actuel.

Ce serait une erreur de balance majeure.

---

## 4.4. Vérification du rythme théorique

### Sans aucun APPEL ni SURGE

| Segment | Calcul | Temps |
|---|---|---:|
| 6 premières rangées | 6 × 5,4 s | 32,4 s |
| 8 suivantes | 8 × 4,8 s | 38,4 s |
| 10 suivantes | 10 × 4,2 s | 42 s |
| 6 dernières | 6 × 3,6 s | 21,6 s |
| Fenêtre finale | 3,6 s | 3,6 s |
| **Total** | | **138 s** |

Soit **2 min 18 s**.

### Avec un APPEL à chaque intervalle

Le joueur fait entrer deux rangées par intervalle.

Durée théorique minimale sur ce déroulement, sans suspension : environ **70,8 secondes**.

### Avec usage de SURGE

Chaque activation ajoute 2,4 secondes de temps de jeu potentiel.

| Profil hypothétique | Durée indicative d'un run terminé |
|---|---:|
| Prudent, aucun APPEL | 138–155 s |
| Intermédiaire, quelques APPEL | 105–135 s |
| Expert offensif | 75–105 s |

Les éliminations anticipées restent possibles, notamment chez les débutants. Ces durées sont des hypothèses de conception, pas des médianes constatées.

Le format respecte ainsi naturellement la cible commerciale de 60 secondes à trois minutes, sans chronomètre global supplémentaire.

---

## 4.5. La boucle de tension et de respiration

```text
     OBSERVER NEXT
           ↓
    PRÉPARER LE PLATEAU
           ↓
    ATTENDRE OU APPELER ?
           ↓
       PRENDRE LE RISQUE
           ↓
      FERMER LE VORTEX
           ↓
  SCORE + ESPACE + ÉNERGIE
           ↓
     RESPIRATION MÉRITÉE
           ↓
        NOUVEAU PLAN
```

Le rythme n'est plus une alternance de minuteries indépendantes.

Il devient une alternance de décisions.

| Débutant — 3 secondes | Hardcore — 50e partie |
|---|---|
| « Il faut faire de la place avant que ça monte. » | « Je peux sacrifier du temps de préparation pour augmenter la valeur de mes captures et terminer le run plus efficacement. » |

---

# 5. Économie chiffrée de référence

Les valeurs suivantes constituent la **matrice de départ V3**, destinée à être transcrite dans `game_config.json` après autorisation.

Ce ne sont ni des propriétés confirmées du JSON actuel ni des valeurs déjà validées par playtest.

## 5.1. Paramètres de rythme

| Paramètre conceptuel | Valeur centrale | Plage de balance |
|---|---:|---:|
| Rangées initiales | 4 | 4–5 |
| Rangées du run | 30 | 28–32 |
| Intervalle initial | 5 400 ms | 5 000–5 800 |
| Intervalle secteur 2 | 4 800 ms | 4 500–5 000 |
| Intervalle secteur 3 | 4 200 ms | 3 900–4 500 |
| Intervalle final | 3 600 ms | 3 200–3 800 |
| APPEL par intervalle | 1 | Fixe |
| Fermeture APPEL | 1 200 ms | 1 000–1 500 |
| Grâce de tracé | 450 ms | 300–600 |
| Animation de montée | 150 ms | 120–180 |

## 5.2. Paramètres économiques

| Paramètre conceptuel | Valeur centrale | Plage de balance |
|---|---:|---:|
| Capacité énergétique | 4 | 4–5 |
| Gain par vrai Vortex | 1 | Fixe |
| Gain par chaîne | 0 | Fixe |
| Coût PURGE | 2 | 2–3 |
| Coût SURGE | 3 | 3–4 |
| Durée SURGE | 2 400 ms | 2 000–3 000 |
| Multiplicateur APPEL | ×2 | ×1,5–×2 |
| Score direct des pouvoirs | 0 | Fixe |
| Multiplicateurs cumulables | Non | Fixe |

## 5.3. Paramètres de score

| Action | Points |
|---|---:|
| Pièce du tracé effacée | 10 |
| Pièce libre strictement capturée | 20 |
| Fermeture d'un vrai Vortex | 30 |
| Cran de verrou détruit manuellement | 10 |
| Surcharge encerclée | +30 en plus de sa valeur de capture |
| Effet direct de PURGE | 0 |
| Résolution éligible à APPEL | ×2 sur le total du coup |

Une pièce ne compte jamais simultanément comme pièce du tracé et comme capture intérieure.

### Exemple de coup expert

Le joueur prépare un Vortex utilisant une pièce appelée.

Il réalise :

- 8 pièces sur le contour : 80 points.
- 4 pièces normales capturées : 80 points.
- 1 Surcharge capturée : 20 + 30 points.
- 1 verrou intact détruit : 20 points.
- Fermeture de Vortex : 30 points.

Total : **260 points**.

Avec APPEL : **520 points**.

Le joueur obtient également un cran d'énergie s'il n'est pas sous SURGE.

Le spectateur voit le contour doré, la capture et le multiplicateur. Il n'a pas besoin de connaître le détail du barème pour comprendre la performance.

---

# 6. Contrat d'équité tactile

La justice de l'interaction est non négociable. Un puzzle stratégique perd toute crédibilité si le plateau se déplace sous le doigt.

## Priorités de résolution

| Situation | Comportement V3 |
|---|---|
| Échéance automatique pendant un tracé | Grâce maximale de 450 ms |
| Relâchement pendant la grâce | Résolution du tracé puis montée |
| Grâce dépassée | Validation du tracé légal courant, sinon annulation, puis montée |
| Temps de grâce consommé | Déduit de l'intervalle automatique suivant |
| APPEL pendant une résolution | Refusé |
| Action pendant le déplacement visuel des pièces | Pas de ciblage sur des coordonnées obsolètes |
| Tap sur un pouvoir pendant une animation | Une intention maximum mémorisée, puis revalidation |
| Réserve insuffisante | Aucune dépense, bouton visiblement indisponible |
| Aucune chaîne légale | Analyse du plateau, NEXT inchangée et APPEL disponible selon ses conditions |

Le cas du plateau sans chaîne légale doit être traité comme un risque de conception important, pas masqué par un mélange aléatoire.

Si une prochaine rangée peut entrer, le joueur conserve cette possibilité de récupération. Si aucune ligne ne peut entrer et qu'aucune PURGE ne permet de créer une réponse, le blocage est une défaite à l'échéance.

**Toute fréquence significative de défaites sans coup légal imposera une correction du générateur avant validation de V3.**

## Ergonomie verticale

- Trois vrais boutons : PURGE, APPEL, SURGE.
- Minimum **48 px rendus** de zone tactile effective.
- Aucune zone d'aide superposée aux boutons de combat.
- Aucun geste long entre le dock et le sommet du plateau.
- Aucune obligation d'utiliser deux doigts.
- Aucune interaction demandée pendant une animation bloquante.
- Formats obligatoires : 390×700 et 390×844.

L'aide est déplacée vers le menu de pause ou un écran dédié.

---

# 7. TikTok, rétention J7 et potentiel commercial

## 7.1. Le clip signature de dix secondes

| Temps | Action | Lecture sans son |
|---:|---|---|
| 0–1 s | Plateau presque plein, cadenas visible | Danger |
| 1–2 s | NEXT contient la pièce nécessaire | Opportunité |
| 2–3 s | Activation SURGE | Le temps s'arrête |
| 3–4 s | TAP APPEL, rangée dorée introduite | Prise de risque |
| 4–5 s | Tracé électrique autour du cadenas | Préparation |
| 5–6 s | Fermeture du Vortex | Explosion |
| 6–7 s | `VORTEX ×2!` et destruction du verrou | Récompense |
| 7–9 s | Chute des pièces et deuxième connexion | Maîtrise |
| 9–10 s | Plateau libéré et nouveau record | Soulagement |

C'est une histoire complète.

**Un joueur en difficulté provoque lui-même un danger supplémentaire pour réaliser un coup spectaculaire et retourner la situation.**

C'est beaucoup plus vendable qu'une explosion déclenchée par un jeton tombé au hasard.

---

## 7.2. Discipline artistique et performance

La direction Street-Pop / Cel-Shading reste intégralement conservée.

| Signal | Traitement |
|---|---|
| Vortex réalisable | Intérieur coloré |
| Pièce appelée | Contour or |
| Vortex bonifié | Contour or renforcé |
| Verrou endommagé | Fissure immédiatement visible |
| Surcharge | Trois marques de mèche |
| SURGE actif | Barre temporelle figée, accent électrique |
| Danger imminent | Progression de NEXT intensifiée |

Un seul slam majeur simultané.

Durée indicative des slams : **250 à 350 ms**.

Retour à une visibilité complète du plateau : **moins de 450 ms**.

### Performance

Objectif Android milieu de gamme : **60 FPS**, soit un budget de 16,67 ms par image.

La mesure de 38 FPS évoquée précédemment doit être reproduite sur un appareil physique avant toute conclusion.

Priorités de profilage :

1. Rendu supplémentaire de la caméra du plateau.
2. Création répétée des objets texte.
3. Allocations pendant les résolutions.
4. Coût des effets de fermeture du Vortex.
5. Synchronisation entre animation et entrée tactile.

Aucun shader plein écran supplémentaire. NEXT réutilise six sprites. Les effets doivent privilégier les textures et animations déjà disponibles.

---

## 7.3. Pourquoi cette V3 peut améliorer la rétention

La rétention J7 ne sera pas obtenue en ajoutant immédiatement des coffres, des missions quotidiennes ou des monnaies.

Elle doit d'abord venir de trois pensées après une défaite :

- « J'aurais dû garder cette pièce. »
- « J'ai appelé la ligne trop tôt. »
- « J'aurais dû utiliser PURGE au lieu de garder SURGE. »

Ce sont des erreurs que le joueur peut identifier et corriger lors de la partie suivante.

### Boucle de rejouabilité minimale

Fin de run :

- Score.
- Record personnel.
- Nombre de Vortex.
- APPEL réussis / tentés.
- Bouton `REJOUER`.

Pas de tunnel de progression supplémentaire en V3.

Les graines reproductibles permettent ultérieurement des défis quotidiens locaux, sans serveur V1.

### Ligne rouge commerciale

Aucun achat d'énergie, aucun pouvoir payant, aucune modification commerciale de NEXT.

La crédibilité d'un jeu de score hardcore dépend directement de l'équité des runs.

Les revenus pourront ensuite être recherchés via les cosmétiques et des formats publicitaires hors partie, sans casser la causalité du puzzle. Ce chantier est explicitement hors du périmètre V3.

---

# 8. Critères de validation — Ce qui peut tuer le Blueprint

Les chiffres proposés ne valent rien si les comportements attendus ne sont pas observés.

## KPI de playtest

| Indicateur | Cible initiale |
|---|---:|
| Compréhension spontanée de NEXT après 3 s | ≥ 80 % |
| Compréhension du principe APPEL après une démonstration de 10 s | ≥ 80 % |
| Première utilisation d'APPEL avant 30 s | ≥ 60 % des nouveaux joueurs |
| Réussite des APPEL débutants | 25–50 % |
| Réussite des APPEL experts | 60–85 % |
| Première partie médiane | 55–85 s |
| Runs terminés par des joueurs expérimentés | 60–85 % |
| Temps passé sous SURGE chez les experts | 8–18 % |
| Écart de score expert/débutant sur mêmes graines | ≥ ×2 |
| Concentration des dépenses sur un seul pouvoir | < 70 % des crans dépensés |
| Divergence entre NEXT et arrivée | 0 |
| Déplacement involontaire du plateau sous le doigt | 0 |
| Défaites sans réponse légale sur les scénarios QA | 0 |

Ces seuils sont des objectifs de validation, non des performances acquises.

## Les cinq signaux d'échec

1. **APPEL systématique domine APPEL réfléchi.**  
   Le risque est trop faible ou la condition du ×2 trop facile.

2. **Les experts ignorent APPEL.**  
   Le bonus ne rémunère pas suffisamment la perte de temps de préparation.

3. **Les véritables Vortex sont trop rares.**  
   Les pouvoirs deviennent inaccessibles et l'identité principale du jeu disparaît.

4. **PURGE ou SURGE absorbe presque toute l'économie.**  
   Il n'existe pas de véritable coût d'opportunité.

5. **Les joueurs attribuent encore leurs défaites au système plutôt qu'à leurs décisions.**  
   Le contrat d'équité n'est pas respecté.

Dans ces cinq cas, nous ajustons les règles existantes. **Aucune nouvelle mécanique ne sera introduite pour masquer le problème.**

### Protocole minimum

- 10 graines reproductibles.
- 8 à 12 nouveaux joueurs.
- 4 à 6 joueurs expérimentés.
- Comparaison entre trois comportements : aucun APPEL, APPEL systématique, APPEL préparé.
- Traces locales des résolutions, dépenses, montées et causes de défaite.
- Observation de la première partie, de la cinquième et de sessions ultérieures.

La rétention J7 devra ensuite être mesurée auprès d'une cohorte réelle revenant plusieurs jours après sa découverte du jeu. Les playtests courts ne permettent pas de la déduire.

---

# 9. Plan strict d'implémentation

**Cycle #36 : débat uniquement. Aucune modification de code ou de configuration n'est effectuée.**

Après autorisation de Nicolas : une passe `balance`, puis trois lots `dev` maximum.

---

## Passe 0 — `balance` · 0 token Claude

### Objectif : isoler le bruit actuel avant de reconstruire le gameplay

Travail manuel par Nicolas sur une copie de configuration destinée aux essais, sans génération de code ni appel Claude.

| Paramètre actuel à vérifier | Valeur d'essai |
|---|---:|
| Probabilité des auto-bonus | 0 |
| Probabilité de Gel | 0 |
| Probabilité de Surcharge actuelle | 0 |
| Surtension automatique | Désactivée |
| Tassement | Désactivé |
| Double poussée | Désactivée |
| Probabilité de verrou par case | 0 / 6 % / 8 % / 9 % / 10 % |
| Intervalles des cinq secteurs actuels | 5 400 / 4 800 / 4 200 / 3 600 / 3 600 ms |
| Seuil de quatrième couleur | 800 points, provisoirement |
| Score direct des pouvoirs | Minimum effectivement accepté |

**Condition préalable :** vérifier que la configuration est injectée, que les propriétés sont réellement consommées et qu'une valeur nulle désactive effectivement la mécanique.

Si un réglage n'est pas accessible par configuration, il reste inchangé jusqu'au premier lot dev. On ne prétend pas l'avoir testé.

Cette passe ne peut pas reproduire la V3 : elle doit uniquement mesurer l'effet du retrait des perturbations actuellement configurables.

### Livrable

- Comparaison de cinq runs actuels et cinq runs allégés.
- Liste des paramètres réellement opérationnels.
- Ressenti de Nicolas sur le rythme, la lisibilité et les causes de défaite.
- Matrice V3 centrale figée pour le prototype.

**Coût Claude : 0 token.**

---

## Lot dev 1 — `V3 · Fair Puzzle & APPEL`

**Priorité absolue : prouver que le puzzle est intéressant sans les pouvoirs.**

| # | Tâche |
|---:|---|
| 1 | Unifier les lectures de configuration et désactiver les événements parasites, anciens bonus, gestes et pouvoirs dans le prototype |
| 2 | Corriger le Vortex : proie obligatoire, suppression de l'explosion vide, dégâts déterministes des verrous et nouveau barème |
| 3 | Installer la génération déterministe et la rangée NEXT exacte |
| 4 | Installer RUN 30, la progression par rangées, l'horloge unique et la résolution hors déplacement tactile |
| 5 | Installer APPEL, le marquage des pièces, le Vortex ×2 et ses protections |
| 6 | Adapter le HUD minimal et vérifier débordement, fin de run, absence de coup et priorités de résolution |

**6 tâches.**

### Gate de sortie obligatoire

- Un carré vide ne provoque plus d'explosion.
- NEXT correspond toujours à la rangée introduite.
- Le plateau ne monte plus sous un tracé actif.
- Le ×2 exige réellement une capture utilisant la ligne appelée.
- Un joueur peut comprendre et rechercher volontairement cette combinaison.

**Si le jeu n'est pas déjà plus intéressant à ce stade, arrêt du chantier.**

Les pouvoirs ne doivent pas servir à sauver un cœur de gameplay insuffisant.

---

## Lot dev 2 — `V3 · Power & Counterplay`

| # | Tâche |
|---:|---|
| 1 | Installer la réserve commune de quatre crans alimentée par les vrais Vortex |
| 2 | Installer PURGE ciblée en deux taps et son interaction avec les verrous |
| 3 | Installer SURGE temporel, sa compatibilité avec APPEL et les protections contre la recharge |
| 4 | Installer la Surcharge à trois rangées et sa conversion en verrou |
| 5 | Finaliser le dock à trois boutons et les signaux visuels de ciblage, de pari et de menace |
| 6 | Supprimer définitivement les anciens systèmes, leurs clés mortes et actualiser le guide de jeu |

**6 tâches.**

### Gate de sortie obligatoire

- Deux pouvoirs réellement concurrents.
- Aucune récompense aléatoire.
- Aucun multiplicateur cumulable.
- Aucune recharge récursive.
- Aucune menace sans contre-jeu explicite.
- Aucune divergence entre la règle affichée et la règle exécutée.

---

## Lot dev 3 — `V3 · Proof, Feel & Performance`

| # | Tâche |
|---:|---|
| 1 | Instrumenter localement les graines, APPEL, Vortex, dépenses, blocages et causes de défaite |
| 2 | Exécuter les scénarios QA sur 10 graines et comparer les trois stratégies d'APPEL |
| 3 | Valider les formats 390×700 et 390×844, l'ergonomie à un pouce et les zones tactiles |
| 4 | Hiérarchiser les slams Street-Pop et finaliser les signaux muets de gameplay |
| 5 | Profiler sur Android physique et corriger les coûts de rendu effectivement identifiés |
| 6 | Réaliser les tests utilisateurs, les clips silencieux de dix secondes et le bilan de balance |

**6 tâches.**

### Gate de sortie obligatoire

- Cible de 60 FPS vérifiée sur l'appareil Android de référence.
- Aucune régression du ray-casting.
- Aucune arrivée différente de NEXT.
- Aucune stratégie dominante évidente.
- Compréhension démontrée du pari APPEL.
- Validation humaine de la sensation de maîtrise.

**Pas de quatrième lot de fonctionnalités avant ce bilan.**

---

# 10. Les trois arbitrages humains pour Nicolas

Les choix techniques intermédiaires sont tranchés. Je ne remonte que les trois décisions qui modifient réellement l'identité commerciale du jeu.

## Arbitrage 1 — Acceptes-tu de rendre le Vortex plus exigeant ?

**A.** Conserver l'explosion spectaculaire du carré 2×2 vide.  
**B.** Exiger une véritable capture pour obtenir un Vortex.

### Ma recommandation : B — indispensable.

C'est le sacrifice le plus important du cycle.

Le jeu paraîtra potentiellement moins généreux pendant les premières secondes, mais son apprentissage retrouvera une logique.

Sans cette correction, NEXT et APPEL risquent simplement de devenir des outils de fabrication de carrés faciles.

---

## Arbitrage 2 — Acceptes-tu le passage de quatre pouvoirs à deux ?

**A.** Conserver PURGE, FREIN, CLEAN et SURGE indépendants.  
**B.** PURGE ciblée et SURGE temporel, alimentés par une réserve commune.

### Ma recommandation : B — sans réserve.

Le gain est triple :

- Moins de HUD.
- Moins de règles.
- Davantage de décisions économiques.

C'est
