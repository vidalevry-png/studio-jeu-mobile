# Rapport Cycle #31 [MODE=dev] (2026-12-23 14:38)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #31 [MODE=dev] (2026-12-23 14:38)

**Statut build :** ✅ `index.html` mis à jour (`patch (11 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 75587 in / 31864 out | **Application :** `patch (11 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra-healthcare, gpt-6.3-astra, gpt-6.2-sol-healthcare, gpt-6.2-sol, gpt-6.2-astra-healthcare, gpt-6.2-astra, gpt-6.1-terra-healthcare, gpt-6.1-terra`)*

- `CFG.visual.drag` : remplacer le test de case par le centre admissible le plus proche dans le rayon circulaire ; conserver voisinage, retour arrière et fermeture.
- Tracer le segment terminal jusqu’à `pointer.x/y` compensé du zoom, halo couleur ADD et cœur blanc ; interpoler échelle, vibration et pitch Web Audio selon la chaîne.
- Zoom caméra plateau seul via `CFG.visual.drag.loopZoom` si boucle fermable ; restaurer zoom, positions et échelles sur toute sortie, HUD fixe.
- `CFG.visual.gravity` : chute quadratique selon distance réelle, squash puis restitution élastique aux échelles initiales ; sécuriser la libération de `isAnimating`.
- `CFG.visual.vortex` : pré-gel `setTintFill` → spirale logarithmique → doubles ondes ADD, éclats et shake ; nettoyer teintes et effets avant gravité.
- Supprimer `drawTile`, `drawLocked`, `drawStar` et autres dessins sans appel en préservant le fallback ; dock initial et actualisé via `CFG.bonuses.active.*.threshold` (`frein` → `freeze`).

### 2. Résumé Claude (Dev)
Glissé : aimantation au centre admissible le plus proche (rayon 0,60), segment terminal jusqu'au doigt, tension et pitch selon la chaîne. Le zoom passe par une caméra limitée à la grille, donc le HUD reste fixe.
Gravité quadratique avec squash, sans conflit avec la poussée. Vortex de 320 ms en 3 temps ; son shake sec remplace l'ancien shake de 240 ms.
Dessins morts supprimés. Les dénominateurs du dock lisaient déjà `CFG.bonuses.active.*.threshold`, seul le « 4 impacts » en dur a été corrigé. Patch non exécuté : à valider avec `?qa=1` et `?qa=malus`.

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit DA & UX Mobile · Cycle #31

**Verdict : le saut qualitatif est majeur. SURGE ressemble enfin à un vrai jeu mobile arcade, et non plus à un prototype habillé.** La refonte des tuiles est particulièrement réussie. En revanche, la pédagogie des mécaniques spéciales et la stabilité runtime empêchent encore une validation Play Store.

---

## 0. Contrôle préalable des captures

| Contrôle | Résultat | Constat |
|---|---|---|
| `02_gameplay.png` — grille 6×8 | ✅ VALIDÉ | 6 colonnes, 8 rangées, 48 emplacements distincts. |
| Remplissage du plateau | ✅ VALIDÉ | 4 rangées occupées, 4 disponibles, zone de danger incluse. |
| `04_malus.png` — malus actif | ✅ VALIDÉ | SEC-04, score 3800, cadre rouge périphérique et inscription « SURTENSION 4s ». |
| Gameplay en action | ✅ VALIDÉ | Segment lumineux jusqu'au doigt effectivement visible. |
| Présence du dock | ✅ VALIDÉ | Les trois bonus et la jauge SURGE sont intégralement visibles en 390×844. |
| Affichage 390×700 | ⚠️ PARTIEL | Canvas contenu dans le viewport selon télémétrie, mais aucune capture courte pour certifier la lisibilité. |

**Aucune alerte bloquante concernant la nature des captures.**

En revanche, il existe une **alerte bloquante runtime** concernant les 48 erreurs remontées et un problème sérieux de lisibilité du malus.

---

# 1. Notation stricte

| Critère | Cycle précédent | Cycle #31 | Évolution |
|---|---:|---:|---:|
| Identité visuelle gameplay | 5,4 | **8,4** | +3,0 |
| Qualité et relief des tuiles | 4,8 | **8,8** | +4,0 |
| Lisibilité du plateau | 5,5 | **8,5** | +3,0 |
| Hiérarchie HUD | 4,7 | **8,1** | +3,4 |
| Dock et ergonomie tactile | 5,2 | **7,9** | +2,7 |
| Compréhension des bonus | 4,1 | **6,8** | +2,7 |
| Compréhension des malus | — | **4,8** | Non comparable |
| Feedback du glissé, sur capture | — | **6,7** | Non comparable |
| Écran titre | — | **8,3** | Non comparable |

### Notes principales

| | Note |
|---|---:|
| **NOTE VISUELLE GLOBALE** | **8,2/10** |
| **COMPRÉHENSION BONUS & MALUS SANS TUTO** | **6,0/10** |
| **Préparation à la publication** | **NON VALIDÉE** |

Le gameplay statique approche réellement le seuil commercial de 8,5. Ce n'est plus la direction artistique fondamentale qui pose problème : c'est la transmission de l'information pendant la partie.

---

# 2. Verdict Avant / Après

## 🟢 Progrès majeurs

### A. Les tuiles : la meilleure décision de ce cycle

**Avant :**
- Contours blancs épais répétés.
- Multiplication des bordures internes.
- Ombres dures et décalées.
- Aspect autocollant ou bouton HTML rétro.
- Beaucoup de bruit visuel pour peu d'information.

**Maintenant :**
- Reflet spéculaire supérieur.
- Flanc inférieur coloré donnant une vraie épaisseur.
- Coins arrondis cohérents.
- Pictogrammes centraux foncés, larges et immédiatement identifiables.
- Séparation naturelle par le fond sombre.

Le résultat évoque des **touches physiques en résine brillante**. C'est exactement le vocabulaire visuel attendu pour de l'Arcade Tactile.

**Ne pas revenir sur cette direction.**

### B. Le plateau respire enfin

L'ancienne version enfermait la grille dans un cadre blanc avec une seconde bordure jaune décalée. Ce cadre attirait presque autant l'œil que les pièces.

La nouvelle version possède :
- Un fond indigo cohérent.
- Un plateau encaissé discret.
- Des alvéoles vides arrondies.
- Une meilleure exploitation de la largeur.
- Une séparation nettement plus propre entre jeu et interface.

Le regard se dirige immédiatement vers les combinaisons possibles.

### C. Le HUD devient exploitable

Le remplacement de l'ancien objectif presque invisible « Ferme 3 boucles » par :

**VORTEX 0/3**  
◇ ◇ ◇

est une excellente décision.

L'objectif est central, quantifié et renforcé par une représentation graphique. Le score est enfin dominant et le secteur est clairement isolé.

### D. Le dock a changé de catégorie

Avant, le dock semblait comprimé sous le plateau, avec des éléments visiblement superposés autour des jauges.

Maintenant :
- Les trois cartes sont individualisées.
- Les couleurs fonctionnelles sont cohérentes.
- Les jauges sont segmentées.
- Les stocks sont explicités.
- FREIN disponible ressort immédiatement.
- La jauge SURGE possède son propre espace.

La différence entre disponible et indisponible est particulièrement réussie.

### E. L'écran titre possède une vraie signature

Très bon travail sur :
- Le logo jaune acide avec décalage rose.
- La démonstration graphique de fermeture d'une boucle.
- Le CTA « JOUER » largement dominant.
- La hiérarchie entre partie et atelier.
- La cohérence des tuiles entre titre et gameplay.

La consigne :

> Relie 3 jetons de même couleur.  
> À partir de 4, reviens au premier.

est courte, concrète et accompagnée d'un exemple.

C'est une bonne pédagogie visuelle.

---

## 🔴 Régressions et faiblesses résiduelles

### A. Les crans des verrous ont disparu visuellement

C'est la plus grosse incohérence entre le System Design et les captures.

Sur le plateau actuel :

- Verrou intact : cadenas noir sur fond bleu.
- Verrou fissuré : cadenas noir sur fond orange avec fissure blanche.

La différence d'état est visible, **mais pas la quantité de résistance restante**.

Le cahier des charges demande :

| État | Attendu | Observé |
|---|---|---|
| Intact | Deux crans bleus | Cadenas bleu sans crans distincts |
| Fissuré | Un cran orange | Cadenas orange fissuré |
| Libéré | Aucun cran | Non vérifiable |

On comprend qu'un verrou est abîmé. On ne sait pas qu'il possède deux points de résistance au départ.

C'est également ce qui rend la progression CLEAN difficile à comprendre.

### B. La zone de danger est trop sombre

Le texte « ZONE DANGER » est presque absorbé par son fond violet foncé.

La ligne rouge de séparation est elle aussi trop discrète.

Le précédent plateau était visuellement beaucoup plus mauvais, mais sa ligne rouge matérialisait plus franchement la limite dangereuse.

**La nouvelle version gagne en élégance et perd en communication du danger.**

### C. La jauge fine sous le plateau reste mystérieuse

Une barre horizontale très fine est visible immédiatement sous la grille.

Elle ne possède ni libellé, ni pictogramme, ni indication temporelle identifiable sur ces captures.

S'il s'agit de la progression vers la prochaine poussée, c'est une information stratégique majeure qui ressemble aujourd'hui à un séparateur graphique.

### D. Le glissé ne donne pas encore assez de puissance

La capture en action montre bien un trait bleu-blanc reliant une tuile au doigt.

Mais :
- Le segment est assez fin.
- La tuile d'origine ne paraît pas beaucoup plus engagée que ses voisines.
- Le point terminal manque de personnalité.
- Le trait traverse visuellement une tuile rose sans rendre immédiatement évident qu'elle ne fait pas partie de la chaîne.

La connexion est visible, mais elle ne donne pas encore cette impression de **courant électrique sous tension** attendue.

Une capture fixe ne permet toutefois pas de juger la progression de tension, les vibrations ou le Vortex animé.

---

# 3. Audit Arcade Tactile & ergonomie pouce

## 3.1 Respect de la charte non négociable

| Exigence | Statut | Analyse |
|---|---|---|
| Fond ardoise-indigo profond | ✅ | Direction chromatique respectée visuellement. |
| Plateau encaissé | ✅ | Excellent progrès. |
| Absence de contours blancs massifs | ✅ | Défaut précédent supprimé. |
| Keycaps 3D glossy | ✅ Visuel | Rendu très convaincant. |
| Chargement effectif des sprites | ⚠️ | Impossible de distinguer avec certitude sprites et fallback. |
| Absence de halo permanent | ✅ Visuel | Pas de pollution lumineuse permanente évidente. |
| ADD réservé aux actions | ⚠️ | Impossible de contrôler le BlendMode depuis une capture. |
| Palette accessible | ✅ Partiel | Trois couples couleur-forme visibles et convaincants. |
| Quatrième couleur violette | ⚠️ | Absente des captures. |
| HUD sans troncature 390×844 | ✅ | Aucun débordement manifeste. |
| HUD sans troncature 390×700 | ⚠️ | Non certifié visuellement. |

---

## 3.2 Relief des tuiles : 8,8/10

Le relief est désormais construit correctement :

1. Accroche lumineuse en haut.
2. Surface principale saturée.
3. Léger modelé sur les bords.
4. Semelle inférieure plus sombre.
5. Symbole foncé au centre.

La lumière vient globalement de la même direction sur toutes les pièces.

Le plus important : **les tuiles donnent envie d'être touchées.**

### À préserver impérativement

- Pas de contour blanc périphérique supplémentaire.
- Pas de glow permanent.
- Pas d'augmentation globale de la saturation.
- Pas de texture complexe dans les symboles.
- Pas de retour aux ombres noires décalées.

Le prochain gain qualitatif doit venir du mouvement, pas d'une nouvelle refonte statique.

---

## 3.3 Contraste et lecture à 48 px

Sur la capture actuelle, ramenée à ses dimensions logiques :

| Élément | Dimension approximative |
|---|---:|
| Pas de grille | 62 px |
| Largeur visuelle d'une tuile | 54 px |
| Espacement entre tuiles | 8 px |
| Taille des symboles principaux | 22–27 px |
| Largeur d'une carte bonus | 120 px |
| Hauteur d'une carte bonus | 105 px |

Ces dimensions sont très confortables en 390×844.

Les triangles, carrés et losanges restent très facilement discernables à petite taille.

### Attention au format court

La télémétrie annonce :

```text
Viewport : 390 × 700
Canvas   : 323 × 700
```

Le facteur de réduction est donc approximativement de **0,828** par rapport à la capture principale.

| Élément | 390×844 | 390×700 estimé |
|---|---:|---:|
| Tuile visible | 54 px | 45 px |
| Pas de grille | 62 px | 51 px |
| Carte bonus | 120 px | 99 px |
| Texte secondaire de jauge | ~11 px | ~9 px |

Les zones de jeu restent potentiellement acceptables grâce au pas de grille. En revanche, les petits textes deviennent préoccupants.

**Un canvas qui rentre dans le viewport n'est pas nécessairement une interface lisible.**

---

## 3.4 Palette anti-daltoniens : 8,5/10 sur les couleurs visibles

| Couleur attendue | Symbole | Résultat |
|---|---|---|
| C1 `#FF4F6D` | △ | ✅ Très lisible |
| C2 `#3B82FF` | □ | ✅ Très lisible |
| C3 `#B8FF2E` | ◇ | ✅ Excellent contraste |
| C4 `#A855F7` | ○ | ⚠️ Non observable |

L'association systématique couleur + forme est la bonne solution.

Même lorsque les couleurs deviennent difficiles à distinguer, la géométrie conserve l'information.

Le rendu glossy modifie naturellement la luminosité des couleurs : les captures ne permettent pas de certifier les valeurs hexadécimales sources.

### Point faible : les tuiles spéciales

Le vocabulaire graphique des tuiles normales est supérieur à celui des tuiles spéciales.

- Le multiplicateur blanc ×2 est excellent.
- Le cadenas est compréhensible.
- Le cadenas fissuré est compréhensible comme état dégradé.
- Le symbole cyan en forme d'astérisque est ambigu.
- La tuile avec compteur rouge et badge éclair est chargée en informations concurrentes.

Le joueur identifie mieux les familles normales que les états exceptionnels. Or ce sont précisément ces derniers qui exigent une décision rapide.

---

## 3.5 Ergonomie pouce et dock : 7,9/10

### Ce qui fonctionne

- Dock dans la zone basse accessible.
- Trois grandes surfaces distinctes.
- FREIN actif immédiatement visible en cyan.
- Stocks indisponibles correctement désaturés.
- Pas de bouton critique dans les angles supérieurs.
- Séparation suffisante entre les tuiles basses et les bonus.

### Ce qui reste problématique

**1. « TAP ×1 » n'explique pas l'effet.**

On comprend qu'une utilisation est disponible. On ne sait pas ce qu'elle produit.

**2. « Impacts 0/4 » est trop générique.**

Impacts de quoi ? Destruction de tuiles ? Combos ? Vortex ? Verrous ?

**3. Le bouton ACTIVER de SURGE est peu explicite.**

Le système indique :

> À 100, pause de poussée pendant 3,5 s.

La présence d'un bouton ACTIVER suggère une activation manuelle. Les captures ne permettent pas de savoir si ce fonctionnement est intentionnel.

Il faut lever cette ambiguïté entre règle et interface.

**4. Le lien d'aide inférieur est proche du bord.**

« COMMENT GAGNER DES BONUS » est visible, mais sa proximité avec le bas de l'écran impose de vérifier la safe area et la hauteur réelle de sa zone interactive.

---

# 4. Compréhension Bonus & Malus sans tutoriel

## 4.1 Bonus

| Mécanique | Compréhension | Diagnostic |
|---|---:|---|
| PURGE | 6/10 | Progression claire, effet réel inconnu. |
| FREIN | 8/10 | Nom et disponibilité efficaces, durée et intensité absentes. |
| CLEAN | 4,5/10 | Relation avec les crans de verrou insuffisante. |
| SURGE | 6,5/10 | Recharge comprise, récompense finale peu explicite. |
| ×2 | 9/10 | Multiplicateur immédiatement compris, durée inconnue. |
| VOLT | — | Non identifiable avec certitude. |
| SHOCK | — | Non identifiable avec certitude. |
| Gestes facultatifs | 5/10 | Existence suggérée par l'écran titre, fonctionnement non démontré. |

### Très bonne nouvelle : les dénominateurs visibles sont corrigés

| Bonus | Ancien affichage | Actuel | Attendu |
|---|---|---|---|
| PURGE | 2/4 | **2/3** | 3 combos |
| FREIN | 0/2 | **0/2** | 2 Vortex |
| CLEAN | 0/3 | **0/4** | 4 crans |
| SURGE | Peu lisible | **+22 % par Vortex** | +22 |

C'est une réelle progression de cohérence entre interface et System Design.

En revanche, ces captures ne prouvent pas que les dénominateurs sont effectivement lus depuis la configuration, ni que les récompenses sont correctement créditées.

---

## 4.2 Malus : le principal échec UX du cycle

### SURTENSION — 4,5/10

La capture malus présente :

- Un cadre rouge périphérique.
- Des chevrons diagonaux dans les coins.
- Une inscription centrale « SURTENSION 4s ».
- Une tuile avec un compteur et un badge éclair.
- Une tuile cyan spéciale.

Le joueur comprend qu'un événement négatif se produit.

**Il ne comprend pas suffisamment lequel, ni sa conséquence.**

Le texte central rouge sombre sur indigo est beaucoup trop peu contrasté. Sur un téléphone en extérieur ou avec une luminosité réduite, il risque de disparaître presque entièrement.

Le cadre rouge est plus visible que l'information qu'il est censé accompagner.

### Ce que le joueur devrait comprendre en moins d'une seconde

```text
⚡ SURTENSION          4 s
   POUSSÉE ×1,75
```

Actuellement, il doit déjà connaître la mécanique pour interpréter l'alerte.

### Autres malus

| Malus | Ce que la capture permet de valider |
|---|---|
| Surcharge | Compteur spécial potentiellement visible, identification incertaine. |
| Surtension | État actif confirmé visuellement. |
| Tassement | Non observable. |
| Gel | Tuile cyan potentiellement associée, blocage de sélection non vérifiable. |
| Double poussée | Non observable. |

Il serait incorrect de valider les durées, les fréquences ou les effets fonctionnels depuis ces seules images.

---

# 5. TOP 3 correctifs prioritaires — Cycle #32

## P0 — Corriger les erreurs de chargement et certifier les sprites

**Impact : stabilité, performances, conformité graphique.**

**Responsabilité : CODE JS + fichiers assets.**

Les 48 erreurs console sont incompatibles avec une validation de production.

Le rapprochement entre 48 erreurs et 48 cellules est suffisamment suspect pour justifier une investigation, mais **ne démontre pas que les sprites sont responsables**.

### Intervention demandée

1. Journaliser chaque URL exacte qui retourne une 404.
2. Identifier les requêtes dupliquées.
3. Vérifier les chemins relatifs vers `assets/sprites/`.
4. Vérifier la casse réelle des noms de fichiers.
5. Centraliser le chargement des textures.
6. Réutiliser les textures chargées plutôt que relancer des requêtes par cellule.
7. Conserver un fallback procédural mis en cache lorsqu'un sprite est réellement absent.
8. Exposer le mode de rendu effectivement utilisé dans la télémétrie QA.

### Télémétrie cible proposée

```json
{
  "error_count": 0,
  "http_404_count": 0,
  "tile_render_mode": "sprites",
  "missing_sprite_keys": [],
  "loaded_sprite_count": 4
}
```

Le dernier compteur est à adapter au manifeste réel des sprites de couleurs.

**Ne pas masquer les erreurs console pour obtenir artificiellement zéro.**

| Réglable via `game_config.json` | Non, sauf chemins déjà externalisés |
|---|---|
| Code JS nécessaire | Oui |
| Assets à vérifier | Oui |
| Critère de validation | Zéro 404 et mode de rendu identifié |

---

## P1 — Transformer les malus en informations tactiques immédiatement lisibles

**Impact : compréhension, sentiment de justice, rétention.**

**Responsabilité : CODE JS UI/VFX.**

Ne pas modifier les fréquences ou les durées pour l'instant. Le problème observé est d'abord graphique.

### Remplacer le texte fantôme central par un bandeau compact

Position recommandée : dans la zone supérieure du plateau, sans recouvrir les tuiles utiles ni le HUD.

Exemple cible :

```text
┌──────────────────────────────┐
│ ⚡ SURTENSION    ×1,75   4 s │
└──────────────────────────────┘
```

| Propriété | Cible recommandée |
|---|---|
| Fond | `#39152B` à forte opacité |
| Contour | `#FF4F6D` |
| Texte principal | `#FFF4F6` |
| Accent danger | `#FF728B` |
| Taille principale | 16–18 px logiques |
| Compteur | 20–22 px, gras |
| Hauteur | 36–42 px |
| Marge latérale | 12–16 px |
| Contraste texte/fond | ≥ 4,5:1 |
| Animation d'entrée | 120–160 ms |

### Déclinaison par malus

| Malus | Message recommandé |
|---|---|
| Surcharge | `⚡ SURCHARGE · 5` |
| Surtension | `⚡ POUSSÉE ×1,75 · 4 s` |
| Tassement | `↓ TASSEMENT IMMINENT` |
| Gel | `❄ TUILE GELÉE · 4 s` |
| Double poussée | `↑↑ DOUBLE POUSSÉE` |

Le cadre périphérique actuel peut rester comme renforcement émotionnel, mais doit éviter les collisions avec le score dans les coins.

La zone de danger permanente doit aussi gagner en contraste, sans devenir une alerte clignotante permanente.

| Réglable via `game_config.json` | Durées et multiplicateurs uniquement si déjà exposés |
|---|---|
| Code JS nécessaire | Oui : composition, contraste, ancrage et animation |
| Équilibrage à modifier | Aucun à ce stade |
| Critère de validation | Nom, conséquence et durée identifiables en une seconde |

---

## P1 — Rendre les verrous et les bonus auto-explicatifs sans refaire le dock

**Impact : profondeur perçue et compréhension sans tutoriel.**

**Responsabilité : CODE JS UI + lecture de la configuration existante.**

### A. Ajouter les véritables crans de résistance

Sur chaque verrou :

```text
Intact          Fissuré          Libéré

   🔒              🔒               ◇
  ▰ ▰              ▰
```

Recommandations :
- Deux petites capsules bleues sur le verrou intact.
- Une capsule orange sur le verrou fissuré.
- Aucun indicateur une fois libéré.
- Capsules contrastées sur une petite assise sombre.
- Largeur d'environ 9–11 px par cran sur la résolution logique actuelle.

La fissure existante doit rester : elle renforce la lecture sans dépendre uniquement de la couleur.

### B. Corriger le vocabulaire du dock

Sans modifier sa géométrie :

| Actuel | Recommandé |
|---|---|
| PURGE — Combos 2/3 | PURGE — Combos 2/3 |
| FREIN — Vortex 0/2 | FREIN — Vortex 0/2 |
| CLEAN — Impacts 0/4 | **CLEAN — Crans 0/4** |
| SURGE — +22 % PAR VORTEX | Conserver |
| TAP ×1 | Conserver si l'effet est expliqué à proximité ou contextuellement |

### C. Ajouter une micro-explication contextuelle

À la première disponibilité d'un bonus, afficher brièvement une explication non bloquante :

```text
PURGE prête · Efface la couleur dominante
```

```text
FREIN prêt · Poussée −40 % pendant 5 s
```

```text
CLEAN prêt · Retire 1 cran par verrou
```

Pour SURGE :

```text
SURGE · Pause de poussée 3,5 s
```

Pas de popup modale. Pas de tutoriel obligatoire. Pas d'élargissement du dock.

| Réglable via `game_config.json` | Seuils, stocks, durées et coefficients déjà configurables |
|---|---|
| Code JS nécessaire | Oui : crans, textes et événements contextuels |
| Progression économique | Inchangée |
| Critère de validation | Relation verrou → cran → CLEAN compréhensible sans aide |

---

# 6. Alertes runtime et performances

## 🔴 BLOQUANT — 48 erreurs console

```text
error_count: 48
Failed to load resource: 404 (File not found)
```

Le jeu est graphiquement fonctionnel malgré les erreurs.

Cela peut indiquer notamment :
- Des assets optionnels absents.
- Des chemins invalides.
- Un chargement répété.
- Une utilisation du fallback.
- Des ressources indépendantes des tuiles.

Les extraits fournis ne contiennent pas les URL. Il est donc impossible d'attribuer précisément ces erreurs à un système.

**Un rendu réussi ne disculpe pas le pipeline de chargement.**

---

## 🟢 Configuration SURGE détectée

```text
has_surge_config: true
surge_config_version: v2.1
```

Signal positif.

Les seuils de bonus visibles sont cohérents avec les valeurs attendues :

- PURGE : 3.
- FREIN : 2.
- CLEAN : 4.
- SURGE : +22.

Mais la présence de la configuration ne suffit pas à prouver que toutes les branches du gameplay la consomment.

### Contrôles runtime encore nécessaires

| Test | Attendu |
|---|---|
| Troisième combo | +1 PURGE sans activation automatique |
| Deuxième Vortex | +1 FREIN |
| Quatrième cran détruit | +1 CLEAN |
| Stock maximal PURGE | 3 |
| Stock maximal FREIN | 3 |
| Stock maximal CLEAN | 2 |
| Activation FREIN | Vitesse ×0,6 pendant 5 s |
| Activation CLEAN | −1 cran/verrou, +50/cran, pause 1 s |
| SURGE à 100 | Pause de poussée 3,5 s selon la règle d'activation retenue |
| Auto-bonus simultanés | Maximum 1 |
| Double poussée | Deux montées espacées de 650 ms |
| Vortex | Séquence complète de 320 ms |

Les captures ne certifient aucun de ces comportements temporels.

---

## 🟠 Performance — 48 FPS estimés

| Mesure | Valeur |
|---|---:|
| FPS estimés | 48 |
| Temps moyen théorique par image | 20,83 ms |
| Budget pour 60 FPS | 16,67 ms |
| Dépassement du budget | +25 % |

Pour un jeu fondé sur le glissé rapide, 48 FPS n'est pas catastrophique, mais c'est insuffisant pour certifier une sensation premium.

### Audit technique à effectuer

- Vérifier que les textures ne sont pas reconstruites à chaque frame.
- Vérifier que les éléments HUD ne sont pas recalculés inutilement.
- Éviter les allocations répétées dans le suivi du doigt.
- Réutiliser les objets d'effets de chaîne et de Vortex.
- Contrôler le nombre de particules simultanées.
- Vérifier l'absence effective de `postFX.addGlow()` sur les nœuds permanents.
- Contrôler les requêtes réseau répétées.
- Mesurer séparément repos, glissé, chute, Vortex et activation des bonus.

Il ne faut pas conclure que les 404 expliquent les 48 FPS sans profilage.

### Cibles de certification proposées

| Scénario | Objectif |
|---|---:|
| Plateau au repos | 60 FPS stables |
| Glissé continu | ≥ 55 FPS |
| Gravité simultanée | ≥ 55 FPS |
| Vortex complet | ≥ 50 FPS |
| Temps de frame p95 en jeu normal | ≤ 20 ms |
| Erreurs réseau | 0 |

À mesurer sur appareil mobile réel, hors seule télémétrie de capture automatisée.

---

# 7. Ce qu'il ne faut surtout pas modifier au Cycle #32

Le risque maintenant est de continuer à refaire ce qui fonctionne au lieu de résoudre les problèmes restants.

### À figer

- Direction artistique des keycaps.
- Relief et reflets actuels.
- Palette générale indigo.
- Géométrie du plateau 6×8.
- Taille des tuiles en 390×844.
- Hiérarchie score / Vortex / secteur.
- Structure des trois cartes bonus.
- Identité visuelle du titre.
- Progression économique.
- Seuils de charge actuels.
- CSS global, sauf anomalie responsive démontrée.
- Autres VFX non évaluables sur les captures fixes.

### À améliorer ensuite, après les trois priorités

Le feedback de chaîne :
- Segment lumineux légèrement plus affirmé.
- Extrémité plus expressive.
- Distinction plus claire entre nœud engagé et nœud simplement survolé.
- Renforcement progressif entre 3 et 6 nœuds.
- Éclairage uniquement pendant l'interaction.

Ne surtout pas compenser par un glow permanent sur le plateau.

---

# 8. Décision de passage au Cycle #32

| Indicateur | Actuel | Cible |
|---|---:|---:|
| Qualité visuelle | **8,2** | 8,7 |
| Compréhension sans tuto | **6,0** | 8,0 |
| Lisibilité des malus | **4,8** | 8,5 |
| Qualité des tuiles | **8,8** | Maintenir |
| Erreurs console | **48** | 0 |
| Performance estimée | **48 FPS** | 55–60 FPS |
| Validation petit écran | Partielle | Complète |

## Verdict final du directeur artistique

**Cycle #31 : excellente refonte graphique, validation commerciale refusée en l'état.**

Le cycle précédent ressemblait à un prototype rétro chargé de bordures. Celui-ci possède une identité, une matérialité et une hiérarchie visuelle commercialement crédibles.

Le principal défaut n'est désormais plus que SURGE manque de beauté. C'est que **les mécanismes les plus intéressants du jeu restent moins lisibles que ses éléments décoratifs.**

Le Cycle #32 doit être un cycle de **stabilisation runtime, de lisibilité tactique et de compréhension immédiate**, pas une nouvelle refonte artistique.

**Priorité absolue : rendre le jeu aussi clair dans l'urgence qu'il est séduisant à l'arrêt.**
