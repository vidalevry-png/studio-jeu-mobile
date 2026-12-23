# Rapport Cycle #32 [MODE=dev] (2026-12-23 14:53)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #32 [MODE=dev] (2026-12-23 14:53)

**Statut build :** ✅ `index.html` mis à jour (`patch (12 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 72845 in / 23133 out | **Application :** `patch (12 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra, gpt-6.2-sol, gpt-6.2-astra, gpt-6.1-terra, gpt-6.1-sol, gpt-6-sol, gpt-6-luna, gpt-6-astra`)*

1. `BootScene.preload()` : `const useExternalSprites=Boolean(CFG.visual?.useExternalSprites===true);` conditionner tous les chargements sprites ; `window.__SURGE_RENDER_MODE__=useExternalSprites?'sprites':'procedural';` sans filtrer la console.
2. Remplacer le texte central par un bandeau supérieur opaque `#39152B`, contour `#FF4F6D`, texte `#FFF4F6` 16–18 px, compteur gras réel : `⚡ SURTENSION · POUSSÉE ×1,75 · 4s` ; même gabarit pour les quatre autres malus.
3. Éclaircir ligne et texte `ZONE DANGER` permanents ; ajouter `↑ POUSSÉE` sur la barre inférieure, sans troncature aux deux formats QA.
4. Verrous : assise sombre fine portant 2 capsules bleues si intact, 1 orange si fissuré, aucune si libéré ; préserver cadenas, symbole et fissure.
5. CLEAN : `Crans 0/4` dynamique ; SURGE : afficher `Pause poussée 3,5s`, conserver `ACTIVER` uniquement si activation réellement manuelle.
6. Première disponibilité par bonus : micro-bannière non bloquante 2,2 s, une fois par partie : `PURGE prête · Efface une couleur` / `FREIN prêt · Poussée −40% · 5s` / `CLEAN prêt · −1 cran par verrou`.

### 2. Résumé Claude (Dev)
1. Chargement des sprites conditionné (0 requête par défaut), bandeau malus en rangée haute avec compteur réel, capsules de crans sur les verrous, tips bonus 2,2 s sous le dock, bouton SURGE clarifié. 12 blocs, non testés en navigateur.
2. ⚠️ **CLEAN :** le texte imposé « −1 cran par verrou » est faux aujourd'hui, car `triggerCleanAll()` épargne les verrous sans les abîmer (équilibrage non touché). À trancher : le code ou le texte.
3. ⚠️ **SURTENSION :** « ×1,75 » est affiché comme demandé, mais `pushIntervalMinMs` plafonne l'accélération réelle à environ ×1,09 à ×1,16 selon le secteur.

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit DA & UX mobile | Cycle #32

## 0. Contrôle bloquant des captures

| Capture | Vérification | Verdict |
|---|---|---|
| `02_gameplay.png` | Grille 6 colonnes × 8 rangées, 48 emplacements, dont 24 occupés | ✅ VALIDÉ |
| `04_malus.png` | Surtension active, bandeau supérieur, multiplicateur ×1,75, durée affichée 4 s | ✅ VALIDÉ |
| `05_short_390x700.png` | Plateau, jauge SURGE, trois bonus et message inférieur intégralement visibles | ✅ VALIDÉ |
| Gameplay en action | Liaison lumineuse visible pendant le glissement | ✅ VALIDÉ |

**Aucune alerte bloquante de capture.**

Attention néanmoins : le format court est intégralement affiché grâce à une réduction globale du canvas à **323 × 700**, et non grâce à une véritable recomposition responsive. La différence est importante pour l'ergonomie tactile.

Autre anomalie à investiguer : **2 000 points affichent SEC-02 alors que le System Design impose SEC-03.**

---

# 1. Notes strictes

| Critère | Note /10 | Diagnostic |
|---|---:|---|
| Identité visuelle / écran titre | **8,8** | Signature graphique immédiatement identifiable |
| Keycaps, matière et relief | **8,9** | Excellent rendu tactile |
| Plateau et hiérarchie visuelle | **8,5** | Propre, profond, bien structuré |
| Lisibilité des symboles | **8,7** | Très bonne reconnaissance des trois familles visibles |
| Feedback pendant le glissement | **7,4** | Liaison visible, sélection encore peu matérialisée |
| Dock et ergonomie des bonus | **8,0** | Disponibilité évidente, fonctionnement partiellement explicite |
| Communication des malus | **8,3** | Surtension immédiatement compréhensible |
| Adaptation 390 × 700 | **7,2** | Tout rentre, mais tout rétrécit |
| Cohérence HUD / System Design | **7,3** | Incohérence de secteur et quelques ambiguïtés |

## **Note visuelle : 8,4/10**

## **Compréhension Bonus & Malus sans tutoriel : 7,7/10**

**Verdict : proche du niveau commercial sur le plan graphique, pas encore prêt pour une publication sans réserve.**

SURGE ne ressemble plus à un prototype amateur. La matière des pièces, l'identité chromatique et la qualité du plateau sont suffisamment distinctives pour soutenir une communication Play Store ou TikTok.

Ce qui empêche aujourd'hui de franchir franchement les 8,5/10, ce n'est plus la direction artistique. C'est la précision de la communication des règles, l'adaptation aux petits écrans et la validation des comportements réels.

---

# 2. Avant / Après — Cycle précédent vs Cycle #32

## Progrès visibles

| Élément | Avant | Cycle #32 | Verdict |
|---|---|---|---|
| ZONE DANGER | Rouge sombre presque invisible | Rose clair, contour sombre, ligne contrastée | 🟢 ++ |
| Verrou intact | Cadenas seul | Cadenas + deux crans bleus | 🟢 ++ |
| Verrou fissuré | Orange avec fissure | Orange + fissure + un cran | 🟢 ++ |
| Jauge de poussée | Barre anonyme | `↑ POUSSÉE` | 🟢 + |
| SURGE | Bouton ACTIVER ambigu | Effet et durée annoncés | 🟢 ++ |
| CLEAN | « Impacts 0/4 » | « Crans 0/4 » | 🟢 ++ |
| FREIN disponible | `TAP ×1` | `TAP ×1` + explication contextuelle | 🟢 ++ |
| Fond inférieur | Gris anthracite | Indigo cohérent avec le plateau | 🟢 + |
| Keycaps | Déjà convaincants | Qualité préservée | 🟢 = |
| Structure du dock | Trois cartes | Structure conservée | 🟢 = |

### La meilleure amélioration : les verrous

C'est exactement le type de modification qui augmente la compréhension sans ajouter de tutoriel.

Le joueur dispose désormais de trois informations simultanées :

- La couleur indique l'état.
- La fissure indique la dégradation.
- Les crans indiquent la résistance restante.

La relation avec `CLEAN — Crans 0/4` devient beaucoup plus naturelle.

**C'est une bonne correction de game design par le graphisme.**

### Deuxième réussite : le remplacement d'ACTIVER

L'ancien bouton SURGE suggérait une activation manuelle. La formulation actuelle :

> Pause poussée  
> 3,5s à 100 %

supprime une ambiguïté fonctionnelle majeure.

Je conserverais cependant un point de vigilance : la forme rectangulaire du cartouche ressemble encore légèrement à un bouton interactif.

## Régressions et limites

### 🟠 La partie basse devient très dense

On doit désormais traiter simultanément :

- La progression de la poussée.
- La progression SURGE.
- Son gain par Vortex.
- Son effet à 100 %.
- Trois jauges de bonus.
- Trois stocks.
- Une explication contextuelle.

Chaque information est justifiée individuellement. Leur accumulation devient exigeante, particulièrement sur 390 × 700.

### 🟠 Le retour contextuel remplace momentanément l'accès à l'aide

Le message `FREIN prêt · Poussée −40% · 5s` occupe l'emplacement de `COMMENT GAGNER DES BONUS`.

Le principe est bon, car il évite d'ajouter une ligne permanente. Il faudra simplement vérifier que cette substitution ne provoque ni déplacement du dock ni activation accidentelle de l'aide.

### 🟠 Le secteur reste incohérent

L'anomalie `2000 / SEC-02` était déjà présente sur la capture précédente.

Ce n'est donc pas une régression graphique du cycle #32, mais **une incohérence non résolue par rapport au design attendu**.

---

# 3. Audit Arcade Tactile / Energy-Pop

## A. Écran titre — 8,8/10

Très bonne première impression.

**Ce qui fonctionne :**

- Logo SURGE massif, incliné et immédiatement mémorisable.
- Décalage rose sur jaune acide très efficace.
- Illustration pédagogique du Vortex avec quatre pièces.
- CTA JOUER dominant, bien dimensionné pour le pouce.
- Atelier des gestes correctement subordonné.
- Explication de la mécanique en deux phrases.

Le titre promet une expérience arcade nerveuse, et le gameplay tient visuellement cette promesse.

Petit détail : `29 / ARCADE` mérite une vérification éditoriale si le nombre correspond à une version ou à un cycle. Sa signification n'est pas évidente pour le joueur.

**Recommandation : ne pas refaire l'écran titre.**

---

## B. Plateau et keycaps — 8,9/10

### Conformité à la charte

| Exigence | Observation |
|---|---|
| Fond ardoise-indigo profond | ✅ Cohérent visuellement |
| Plateau encaissé | ✅ Profondeur suffisante |
| Absence de bordure blanche répétitive | ✅ |
| Absence d'ombres dures systématiques | ✅ |
| Keycaps glossy 3D | ✅ |
| Absence de halo permanent visible | ✅ |
| Symboles distinctifs | ✅ |
| Rendu procédural effectif | ⚪ Non vérifiable sur image |
| Absence de `postFX.addGlow()` | ⚪ Non vérifiable sur image |

Le rendu des touches repose sur les bons éléments :

- Reflet supérieur fin.
- Volume inférieur plus sombre.
- Arrondis généreux.
- Face colorée lumineuse.
- Pictogramme sombre épais.
- Séparation nette entre les touches.

Les touches donnent envie d'être pressées. C'est le cœur de la direction **Arcade Tactile**.

Surtout, le plateau ne souffre plus du problème classique des jeux mobiles surchargés en contours et en halos.

**Ne pas augmenter le glossy. Ne pas ajouter de glow permanent. Ne pas épaissir les contours.**

---

## C. Palette et accessibilité daltonienne — 8,7/10

| Famille | Couleur | Forme | Lisibilité |
|---|---|---|---|
| C1 | Rose-corail | △ | Excellente |
| C2 | Bleu | □ | Excellente |
| C3 | Vert acide | ◇ | Très bonne |
| C4 | Violet | ○ | Non présent dans les captures |

La redondance couleur + forme fonctionne très bien. Même sans perception correcte des couleurs, les trois familles visibles restent identifiables.

Le carré et le losange ont une géométrie proche, mais l'écart de luminosité entre bleu et vert compense largement sur les captures fournies.

### Réserve

La quatrième famille doit encore être contrôlée en situation réelle, particulièrement :

- Violet contre bleu.
- Cercle contre symbole de verrou.
- Lisibilité du cercle pendant une sélection.
- Présence simultanée des quatre familles sur la grille.

La conformité hexadécimale exacte et l'accessibilité sous simulation de daltonisme ne peuvent pas être certifiées à partir de ces seules captures.

---

## D. Feedback de glissement — 7,4/10

La capture en action montre une liaison blanche avec une légère énergie bleue.

### Positif

- Contraste suffisant sur le plateau sombre.
- Pas de pollution lumineuse générale.
- Origine du geste identifiable.
- Effet cohérent avec l'univers électrique.

### Faiblesse

La liaison traverse visuellement une pièce rose entre son point de départ et son extrémité.

Sur cette image fixe, je distingue difficilement :

- Les pièces réellement sélectionnées.
- La liaison déjà validée.
- Le segment libre qui suit le doigt.
- La prochaine pièce éligible.

Cela ne prouve pas un défaut de détection, mais révèle une ambiguïté visuelle susceptible de devenir gênante pendant un geste rapide.

La solution n'est pas d'ajouter des particules. Il faut distinguer les états de sélection par les propriétés graphiques existantes : opacité du segment libre, épaisseur du segment validé et squash des pièces sélectionnées.

Le Vortex en trois temps, sa durée de 320 ms et la qualité de la gravité ne sont pas évaluables sur cette image fixe.

---

# 4. Audit de compréhension des bonus et malus

## Bonus

| Système | Compréhension de la recharge | Compréhension de l'effet | Note |
|---|---|---|---:|
| PURGE | Bonne | Faible sans explication | **6,7/10** |
| FREIN | Très bonne | Excellente avec le message | **9/10** |
| CLEAN | Bonne | Partielle | **7,2/10** |
| SURGE | Très bonne | Très bonne | **8,7/10** |
| Auto-bonus ×2 | Nature du multiplicateur intuitive | Durée inconnue | **7/10** |

### PURGE

`Combos 2/3` est clair.

En revanche, un nouveau joueur ne peut pas déduire que PURGE efface spécifiquement la couleur dominante et rapporte 80 points par tuile.

Le pictogramme seul ne suffit pas.

### FREIN

C'est actuellement le meilleur exemple de pédagogie du jeu :

> FREIN prêt · Poussée −40% · 5s

Le joueur comprend immédiatement :

- Ce qu'il possède.
- Ce qu'il peut utiliser.
- Ce que cela modifie.
- Pendant combien de temps.

Le cyan lumineux et le bouton `TAP ×1` attirent correctement l'attention.

### CLEAN

Le passage d'« Impacts » à « Crans » est excellent.

Toutefois, l'effet exact demeure difficile à anticiper : enlève-t-on un verrou, tous les verrous ou seulement un cran par verrou ?

La première explication contextuelle doit lever cette ambiguïté.

### Stocks : encore une faiblesse

Le système demande trois limites différentes :

- PURGE : 3.
- FREIN : 3.
- CLEAN : 2.

Or les captures montrent `STOCK 0` et `TAP ×1`, sans plafond visible.

Le stock courant est compréhensible, mais la capacité maximale reste inconnue. De plus, `TAP ×1` peut être interprété comme une instruction de geste plutôt qu'une quantité disponible.

---

## Malus — 8,3/10

### Surtension : réussite nette

La capture `04_malus.png` présente :

- Un encadrement rouge périphérique.
- Des angles d'alerte.
- Un bandeau sombre contrasté.
- Un pictogramme éclair.
- Le nom du malus.
- Son effet quantifié.
- Une durée.

> ⚡ SURTENSION · POUSSÉE ×1,75 · 4s

C'est beaucoup plus efficace qu'un simple changement de couleur ou qu'une icône isolée.

Le joueur comprend qu'il est sous pression et pourquoi.

### Deux réserves

**1. Le bandeau occupe la première rangée du plateau.**

Sur cette capture QA, elle est vide. Mais lorsque la grille sera au bord de la saturation, il existe un risque de masquer des pièces précisément au moment où elles deviennent critiques.

Ce cas doit être testé avant validation.

**2. Les deux malus locaux restent moins explicites.**

- La pièce rouge avec un éclair et le chiffre `1` évoque un décompte, mais sa conséquence exacte n'est pas évidente.
- La pièce cyan avec un astérisque et un petit losange vert évoque un état spécial, sans expliquer immédiatement le blocage de sélection.

La Surtension est démontrée visuellement. Le Gel, la Surcharge, le Tassement et la double poussée ne sont pas assez documentés par ces captures pour recevoir la même validation.

Enfin, `4s` est visible, mais une image fixe ne prouve pas que le compteur décroît réellement.

---

# 5. Ergonomie pouce et viewport court

## Comparaison des formats

Estimations issues des proportions des captures et de la télémétrie :

| Élément | 390 × 844 | 390 × 700 |
|---|---:|---:|
| Largeur effective du canvas | 390 px | 323 px |
| Largeur d'une cellule | ≈ 62 px | ≈ 51 px |
| Face visible d'une touche | ≈ 54 px | ≈ 45 px |
| Largeur d'une carte bonus | ≈ 119 px | ≈ 99 px |
| Hauteur visible du bouton TAP | ≈ 31 px | ≈ 26 px |
| Texte secondaire des objectifs | ≈ 11 px | ≈ 9 px |
| Troncature du dock | Aucune | Aucune |

## 390 × 844 — 8,5/10

Bonne composition :

- Le plateau utilise presque toute la largeur.
- Le dock reste dans la zone naturelle du pouce.
- Les gestes disposent d'un espacement suffisant.
- Les informations de score ne parasitent pas la surface jouable.

Le bouton cyan est visuellement peu haut, mais cela reste acceptable **si la carte entière constitue la zone tactile**.

La taille réelle des hitboxes demeure à vérifier.

## 390 × 700 — 7,2/10

Le dock n'est pas tronqué. C'est acquis.

Mais le canvas perd environ **17 % de sa largeur**, avec près de 33 px de marge latérale de chaque côté.

La surface disponible est donc sous-exploitée.

Les conséquences sont concrètes :

- Les faces des touches passent sous les 48 px visuels.
- Les compteurs des bonus deviennent petits.
- Les crans des verrous deviennent plus difficiles à compter.
- La zone apparente de `TAP ×1` devient trop basse pour constituer seule une cible tactile confortable.

Le pas des cellules reste proche de 51 px, ce qui peut préserver une bonne jouabilité si toute la cellule participe à la détection.

**Conclusion : absence de troncature validée, confort tactile non certifié.**

---

# 6. Top 3 correctifs prioritaires — Cycle #33

## P0 — Corriger la cohérence score / secteur

**Impact : logique de progression et fiabilité des tests QA.**

### Problème

| Score | Secteur attendu | Secteur affiché |
|---:|---|---|
| 2 000 | SEC-03 | ❌ SEC-02 |
| 3 800 | SEC-04 | ✅ SEC-04 |

À 2 000 points, le joueur devrait entrer dans le secteur introduisant la Surtension toutes les 22 secondes.

Il faut déterminer si l'erreur concerne seulement le HUD, une initialisation QA forcée ou réellement les règles de progression.

### `game_config.json`

Vérifier les seuils existants :

| Secteur | Score minimal |
|---|---:|
| SEC-03 | 2 000 |
| SEC-04 | 3 500 |
| SEC-05 | 5 000 |

### Code JS

- Vérifier l'inclusion de la borne inférieure (`>=`).
- Utiliser la même source de secteur pour le HUD et les règles de gameplay.
- Recalculer le secteur après injection du score QA.
- Vérifier l'initialisation des temporisations de malus.

### Critère d'acceptation

Tester systématiquement :

`1999 → 2000 → 3499 → 3500 → 4999 → 5000`

Le HUD et les règles actives doivent toujours correspondre.

**Responsabilité : JSON si les seuils sont incorrects ; JS si le calcul ou le scénario QA est en cause.**

---

## P1 — Remplacer le縮縮縮 масштабage global par un layout court adaptatif

**Impact : confort tactile et lisibilité sur les petits appareils.**

Le problème n'est pas la présence du dock. C'est la réduction uniforme de toute l'interface.

### Code JS — indispensable

Créer un profil de mise en page compact lorsque le rapport hauteur/largeur devient insuffisant.

Objectifs sur 390 × 700 :

- Canvas utilisant les 390 px disponibles.
- Plateau centré, dimensionné selon l'espace vertical réellement disponible.
- Face des touches visant 48 px minimum.
- Compteurs secondaires visant 11 px minimum.
- Hitboxes des bonus d'au moins 44 × 44 px, idéalement 48 × 48 px.
- Carte entière cliquable lorsqu'un bonus est disponible.
- Conservation des trois bonus sur une seule ligne.
- Bandeau de malus dans un espace ne masquant aucune pièce occupée.

Réduire prioritairement les marges verticales et les espaces morts du HUD, pas la lisibilité des pièces.

### `game_config.json` — si ces paramètres sont exposés

Centraliser les valeurs du profil compact :

- Marges haute et basse.
- Espacement du HUD.
- Hauteur du dock.
- Taille minimale des éléments tactiles.
- Taille minimale des caractères secondaires.

L'existence de ces clés n'est pas démontrée par la télémétrie. Si elles n'existent pas, leur prise en charge nécessitera du JS.

### Critère d'acceptation

Capture `390 × 700` avec dock complet, malus actif et plateau presque saturé, sans chevauchement ni réduction globale excessive.

---

## P1 — Finaliser la pédagogie des bonus sans agrandir le dock

**Impact : compréhension immédiate et utilisation effective des pouvoirs.**

Conserver les trois cartes actuelles. Ne pas introduire de nouveau panneau permanent.

### Proposition de contenu

| Bonus | Recharge | Stock vide | Disponible |
|---|---|---|---|
| PURGE | Combos 2/3 | STOCK 0/3 | TAP · 1/3 |
| FREIN | Vortex 0/2 | STOCK 0/3 | TAP · 1/3 |
| CLEAN | Crans 0/4 | STOCK 0/2 | TAP · 1/2 |

Pour la première disponibilité, privilégier des messages centrés sur l'effet principal :

| Bonus | Message proposé |
|---|---|
| PURGE | `PURGE · Efface la couleur dominante` |
| FREIN | `FREIN · Poussée −40 % pendant 5 s` |
| CLEAN | `CLEAN · −1 cran par verrou` |

Les récompenses secondaires (+80, +50, pause de 1 s) peuvent rester dans l'aide détaillée afin de ne pas surcharger les 2,2 secondes de lecture.

### `game_config.json`

Si le système le permet :

- Seuils de recharge.
- Capacités maximales.
- Durée des explications : 2 200 ms.
- Textes contextuels.
- Délai des gestes facultatifs : 10 000 ms.

### Code JS

- Affichage dynamique du stock sur sa capacité maximale.
- Déclenchement du message uniquement à la première disponibilité concernée.
- Gestion de plusieurs disponibilités simultanées sans écrasement des messages.
- Vérification de l'absence d'activation automatique.
- Activation tactile sur toute la carte disponible.

**Ne pas ajouter de nouveau VFX pour résoudre un problème de compréhension.**

---

# 7. Alertes runtime et performances

## État de la télémétrie

| Indicateur | Valeur | Diagnostic |
|---|---|---|
| `capture_ok` | `true` | 🟢 |
| `scene` | `GameScene` | 🟢 |
| `malus_scene` | `GameScene` | 🟢 |
| `has_surge_config` | `true` | 🟢 |
| Version configuration | `v2.2` | 🟢 Présente |
| Erreurs console | 0 | 🟢 |
| Canvas normal | 390 × 844 | 🟢 |
| Canvas court | 323 × 700 | 🟠 |
| Bas du canvas court | 700 / 700 | 🟢 |
| FPS estimés | 39 | 🟠 Important |
| Requêtes sprites | Non remontées | ⚪ |
| 404 sprites | Aucune signalée | ⚪ Non certifié |

## 🟠 Performance : 39 FPS

C'est le principal signal de risque technique.

| Cadence | Temps moyen par image |
|---|---:|
| 60 FPS | 16,7 ms |
| 50 FPS | 20 ms |
| **39 FPS** | **25,6 ms** |
| 30 FPS | 33,3 ms |

Pour un puzzle reposant sur un glissement continu du doigt, les performances participent directement à la sensation tactile.

À 39 FPS, un Vortex de 320 ms représente environ 12 à 13 images, contre 19 à 20 à 60 FPS.

Cela ne signifie pas que l'animation est mauvaise, mais la marge de sécurité est faible lorsque plusieurs mécanismes se superposent.

Cette estimation ne constitue toutefois pas un benchmark sur appareil physique. Elle peut également être influencée par l'environnement de capture.

### Profilage JS à effectuer avant toute optimisation graphique

Par ordre de priorité :

1. Vérifier que les textures procédurales des keycaps ne sont pas régénérées à chaque frame.
2. Vérifier que les textes du HUD ne sont actualisés que lorsque leur valeur change.
3. Contrôler les allocations pendant `pointermove`.
4. Mesurer le coût des redessins de la chaîne.
5. Contrôler les créations et destructions répétées de tweens et d'objets graphiques.
6. Profiler une grille de 48 pièces avec malus actif et résolution d'un Vortex.

Ce sont des pistes de profilage, pas des défauts démontrés par les captures.

**Ne pas dégrader la qualité des keycaps avant d'avoir identifié le coût réel.**

---

## Sprites externes : validation encore incomplète

La télémétrie confirme la présence de la configuration, mais ne prouve pas que `visual.useExternalSprites` est effectivement à `false` ni qu'aucune requête sprite n'a été émise.

La validation doit inclure :

- `visual.useExternalSprites === false` par défaut.
- Zéro requête réseau vers `assets/sprites/`.
- Zéro 404 associé.
- Aucun chargement anticipé des sprites avant vérification du flag.
- Rendu procédural fonctionnel sans dépendance aux fichiers externes.

**Zéro erreur console ne signifie pas nécessairement zéro requête réseau indésirable.**

---

# 8. Couverture réelle du System Design

| Fonctionnalité | Validation sur pièces |
|---|---|
| Grille 6 × 8 | ✅ |
| Verrou intact à deux crans | ✅ |
| Verrou fissuré à un cran | ✅ |
| Libération effective du verrou | ⚪ |
| Seuils PURGE / FREIN / CLEAN | ✅ Affichage |
| Stocks courants | ✅ Affichage |
| Plafonds de stock | ⚪ Non démontrés |
| Première disponibilité FREIN | ✅ Message visible |
| Durée exacte de 2,2 s | ⚪ |
| Première disponibilité PURGE / CLEAN | ⚪ |
| SURGE +22 % | ✅ Affichage |
| Pause SURGE 3,5 s | ✅ Affichage uniquement |
| ZONE DANGER | ✅ Visible sur les captures gameplay |
| ↑ POUSSÉE | ✅ |
| Surtension ×1,75 pendant 4 s | ✅ Affichage |
| Décompte réel des malus | ⚪ |
| Surcharge 5 → 0 | ⚪ |
| Tassement et alerte 800 ms | ⚪ |
| Gel pendant 4 s | ⚪ |
| Double poussée à 650 ms | ⚪ |
| Auto-bonus ×2 | ✅ Présence visuelle |
| Probabilités et exclusivité des auto-bonus | ⚪ |
| VOLT / SHOCK | ⚪ |
| Gestes facultatifs et Panic | ⚪ |
| Respiration et probabilités | ⚪ |
| Gravité quadratique / squash | ⚪ |
| Vortex 320 ms | ⚪ |
| Secteur à 2 000 points | ❌ Incohérence affichée |
| Absence de troncature aux deux formats | ✅ |
| Performances mobiles réelles | ⚪ |

Les éléments non démontrés ne sont pas considérés comme défectueux. Ils restent à valider par des scénarios runtime.

---

# 9. Décision de Direction Artistique

## 🟢 À verrouiller définitivement

- Logo SURGE.
- Écran titre.
- Palette graphique générale.
- Matière des keycaps.
- Contraste des pictogrammes.
- Plateau encaissé.
- Nouvelle ZONE DANGER.
- Système visuel de crans.
- Structure à trois cartes du dock.
- Principe du bandeau de malus.
- Absence de halo permanent.

## 🟠 À corriger au cycle #33

1. Cohérence score / secteur.
2. Layout court réellement adaptatif.
3. Compréhension et capacité des stocks.
4. Profilage des 39 FPS et validation dynamique des malus.

## 🔴 À ne surtout pas faire

- Refaire la DA.
- Ajouter une quatrième carte au dock.
- Ajouter des halos permanents.
- Introduire de nouveaux VFX Lot C.
- Réduire encore les caractères pour gagner de la place.
- Réintroduire des sprites obligatoires.
- Modifier les timings du Vortex pour compenser un problème de performance non diagnostiqué.

---

# Verdict final — Cycle #32

| | Note actuelle | Cible |
|---|---:|---:|
| **Qualité visuelle** | **8,4/10** | 8,8 |
| **Compréhension Bonus & Malus** | **7,7/10** | 8,5 |
| **Ergonomie viewport court** | **7,2/10** | 8,5 |
| **Certification runtime mobile** | Non acquise | Requise |

**GO pour consolidation. NO GO pour publication définitive.**

Le cycle #32 est un vrai progrès : il améliore la compréhension des règles sans casser l'identité graphique ni alourdir artificiellement le plateau.

Le prochain cycle doit être un cycle de **finition UX, de cohérence fonctionnelle et de performance**, pas un nouveau chantier artistique.

**SURGE a désormais une identité visuelle suffisamment forte. Il faut que le jeu soit aussi agréable à contrôler qu'il donne envie de le toucher.**
