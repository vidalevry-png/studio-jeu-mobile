# Rapport Cycle #39 [MODE=dev] (2026-12-23 19:37)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #39 [MODE=dev] (2026-12-23 19:37)

**Statut build :** ✅ `index.html` mis à jour (`patch (10 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 86701 in / 29179 out | **Application :** `patch (10 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra, gpt-6.2-sol, gpt-6.2-astra, gpt-6.1-terra, gpt-6.1-sol, gpt-6-sol, gpt-6-luna, gpt-6-astra`)*

1. Patch minimal index.html : isoler SLAM par branche de mode, défaut SLAM, choix visible SLAM/V3 et ?mode=v3 ; préserver config, sprites, réglages et hooks QA.
2. Réutiliser grille, rendu Street-Pop, graine et séquence RUN 30 ; neutraliser uniquement dans SLAM les mécaniques historiques et leurs interfaces.
3. Transformer NEXT en bande tactile rotative modulo 6 ; cran d’une cellule, aperçu du premier impact sans mutation ni tirage, consigne gestuelle permanente.
4. Centraliser relâchement et échéance d’inactivité 3 500 ms dans une injection atomique ; invalider les gestes périmés, suspendre le chrono durant la résolution.
5. Ajouter un résolveur orthogonal par composantes ≥3, filtrées par identités injectées puis réellement tombées ; effacement simultané, gravité et répétition jusqu’à stabilité.
6. Conserver le dépassement temporaire, vérifier la défaite après cascades puis la victoire à 30 ; relance strictement identique par graine.
7. Afficher impacts ≈180 ms/vague, gains 10 × pièces × vague plafonnée à ×4 ; remplacer le dock SLAM par NEXT sans toucher au rendu V3.
8. Vérifier 30/110/0 points, auto sans doublon, plafond sauvé/perdu, fin, replay, accès V3, dock 390×700/844, console et 404 ; rapport court distinguant tests exécutés et non exécutés.

### 2. Résumé Claude (Dev)
**Résumé**
1. SLAM est isolé dans `SlamScene`, qui hérite de `RunScene`. Les réglages V3 sont inchangés ; seul son écran de fin reçoit une branche SLAM.
2. SLAM est le mode par défaut. V3 s'ouvre par `?mode=v3` ou par le bouton de l'accueil, et `?qa=1` / `?qa=malus` sans `mode` restent sur V3 pour préserver les hooks.
3. Fixtures SLAM : `?mode=slam&qa=1` charge la grille de référence, `?mode=slam&qa=malus` charge le cas plafond.

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit DA & UX Mobile · Cycle #39

## 🚨 Contrôle préalable des captures

| Capture | Vérification | Verdict |
|---|---|---|
| `02_gameplay.png` | Grille de 6 colonnes × 8 rangées, dont une rangée de danger. Six pièces NEXT correctement alignées. | ✅ Conforme visuellement |
| `04_malus.png` | Crâne entouré de rouge, compteur « 1 », marqueur de danger et pièce verrouillée dans NEXT. | ✅ Malus visuellement présent, effet incompris |
| `05_short_390x700.png` | Arène entière, NEXT visible, bouton APPEL entier, mais texte inférieur sur la tôle et dock de bonus absent. | 🔴 **BLOQUANT** |

### 🔴 ALERTE BLOQUANTE — Le gameplay capturé ne correspond pas au System Design attendu

L'écran titre présente **SLAM comme mode principal** et V3 comme mode secondaire. Pourtant, toutes les captures de gameplay montrent encore :

- Le bouton **APPEL**.
- La mécanique **VORTEX**.
- Un tracé entre les pièces de la grille.
- Un chrono affichant **5,4 s**, incompatible avec les 3,5 s attendues si ce compteur représente l'inactivité SLAM.
- Aucun dock PURGE / FREIN / CLEAN.
- Aucune consigne « ↔ GLISSE • LÂCHE POUR POUSSER ».

**Diagnostic probable : le scénario QA ouvre encore le gameplay V3 historique au lieu du nouveau mode SLAM.**

La télémétrie `GameScene` et `v3.0-streetpop` renforce ce soupçon sans le démontrer à elle seule.

Ce n'est donc pas seulement un problème de finition graphique : **la validation du cycle porte vraisemblablement sur le mauvais mode de jeu.**

---

# 1. Notation stricte

| Critère | Note | Appréciation |
|---|---:|---|
| Personnalité des pièces | **8,8/10** | Excellente identité, immédiatement reconnaissable |
| Arène Street-Pop | **8,1/10** | Cohérente, solide, encore un peu sage |
| Écran titre | **7,1/10** | Bonne signature, hiérarchie perfectible |
| HUD et lisibilité | **6,9/10** | Fonctionnel, mais manque de cohérence avec SLAM |
| Feedback du geste | **5,5/10** | Trop discret et surtout mauvais geste présenté |
| Mise en scène des malus | **5,0/10** | État perceptible, conséquence indéchiffrable |
| Dock stickers | **0/10** | Absent des captures |
| Adaptation 390×700 | **6,3/10** | Contenu principal conservé au prix d'une réduction globale |
| Cohérence du parcours titre → jeu | **3,5/10** | Deux promesses de gameplay différentes |

## Notes finales

### 🎨 Note visuelle : **7,0/10**

### 🧠 Compréhension Bonus & Malus sans tuto : **3,0/10**

### 🚦 Verdict publication : **NO-GO**

Le jeu possède désormais de vrais assets de jeu commercial. En revanche, son interface ne permet pas encore de comprendre et de maîtriser naturellement les mécaniques présentées.

**Les sprites sont proches du niveau Play Store. L'expérience globale ne l'est pas.**

---

# 2. Verdict Avant / Après

## Gameplay précédent vs Cycle #39

Les deuxième et troisième images sont, à l'inspection visuelle, **indiscernables**.

| Élément | Cycle précédent | Cycle #39 | Évolution |
|---|---|---|---|
| Score | 1500 | 1500 | = |
| RUN | 0/30 | 0/30 | = |
| Grille | #37 | #37 | = |
| Répartition des pièces | Identique | Identique | = |
| Pièces verrouillées | Identiques | Identiques | = |
| Zone danger | Identique | Identique | = |
| NEXT | Identique | Identique | = |
| Chrono | 5,4 s | 5,4 s | = |
| Bouton APPEL | Présent | Présent | = |
| Consigne VORTEX | Présente | Présente | = |
| Dock stickers | Absent | Absent | = |

### 🟢 Progrès constatables

L'écran titre actuel introduit une direction intéressante :

- Le logo lime et rose possède une vraie signature.
- Le CTA principal SLAM est clairement prioritaire.
- La démonstration utilise les véritables pièces du jeu.
- La notion de cascade et les multiplicateurs sont annoncés.
- Aucun retour aux formes géométriques abstraites.

Impossible néanmoins d'attribuer ces éléments à un progrès par rapport au titre précédent, celui-ci n'étant pas fourni.

### 🟠 Stagnation

Aucun progrès graphique identifiable sur le gameplay principal capturé.

### 🔴 Régression fonctionnelle apparente

La nouvelle promesse SLAM accentue la contradiction avec le gameplay affiché.

Le joueur lit :

> Glisse NEXT, lâche : SLAM !

Puis découvre :

> APPEL — NEXT monte · Vortex avec l'or = ×2

Ce sont deux modèles mentaux différents.

**Le risque majeur n'est plus que le joueur trouve le jeu amateur. C'est qu'il ne sache pas à quel jeu il joue.**

---

# 3. Audit Street-Pop / Cel-Shading & ergonomie

## 3.1. Pièces — **8,8/10**

C'est le meilleur actif du projet.

| Pièce | Verdict DA | Note |
|---|---|---:|
| 🔥 Crâne en flammes | Silhouette expressive, belle énergie, excellente présence | 9,2 |
| ⚡ Éclair | Très lisible, forme distinctive, légèrement moins incarné | 8,2 |
| ⭐ Étoile narquoise | Véritable mascotte potentielle, expression mémorable | 9,3 |
| 👑 Couronne-œil | Très bonne silhouette, violet nettement différencié | 8,6 |

### Ce qui fonctionne

- Contours noirs francs.
- Couleurs saturées.
- Ombres découpées.
- Différenciation par silhouette autant que par couleur.
- Bonne densité des pièces dans les cellules.
- Pas de halo permanent visuellement envahissant.
- Pas de retour aux △ □ ◇ ○.

Les crânes et les étoiles pourraient réellement devenir des stickers promotionnels du jeu.

### Ce qui reste à améliorer

L'éclair ressemble davantage à un symbole qu'à un personnage, contrairement aux trois autres pièces.

Les états verrouillés accumulent beaucoup de petits détails métalliques : rivets, cadenas, voyants, fissures. Sur le format court, ils commencent à perdre leur lisibilité.

**Recommandation :** ne pas refaire les quatre sprites. Conserver cette direction et simplifier uniquement les surcouches d'état.

---

## 3.2. Arène — **8,1/10**

La tôle, les rivets, les bandes industrielles et les marques de peinture fonctionnent bien ensemble.

Le centre sombre laisse respirer les pièces saturées. C'est exactement ce qu'il faut conserver : **la décoration doit encadrer l'action, pas la concurrencer.**

### Points faibles

- La zone danger ressemble encore à une information de dashboard.
- Le libellé est assez petit et peu dramatique.
- Le quadrillage vide est très discret.
- La partie supérieure semble relativement inerte.
- La tôle inférieure interfère avec la consigne VORTEX.

Je ne rajouterais pas davantage de décoration permanente.

Je réserverais plutôt l'agressivité visuelle aux événements :

- Approche du plafond.
- Injection.
- Destruction.
- Cascade.
- Déclenchement d'un malus.

C'est cette alternance entre calme et impact qui donnera du rythme au jeu.

---

## 3.3. Écran titre — **7,1/10**

### Points forts

Le logo **SURGE** fonctionne bien en miniature. Le décalage rose donne du mouvement sans nécessiter de glow.

Le bouton principal est grand, contrasté et correctement positionné pour le pouce.

### Points faibles

**1. Le titre promet davantage de nervosité que l'interface située dessous.**

Le logo est dynamique. Le reste est majoritairement organisé en lignes de texte centrées et boutons rectangulaires.

**2. La démonstration reste ambiguë sur une image fixe.**

La rangée décalée et le point blanc suggèrent une interaction, mais on ne voit ni le sens circulaire du mouvement ni le résultat de l'injection.

**3. Le choix entre SLAM et V3 arrive trop tôt.**

Un nouvel utilisateur ne sait pas ce que signifie « V3 · TRACÉ ET VORTEX ». C'est du vocabulaire de développement, pas une proposition commerciale.

**4. La règle est approximative.**

« 3 identiques côte à côte explosent » peut laisser comprendre qu'il faut former une ligne droite alors que le système accepte les composantes orthogonales, y compris les formes en L.

### Direction recommandée

```text
             SURGE

       30 RANGÉES. TON RECORD.

        [ DÉMO JOUABLE ]
         ↔ GLISSE NEXT
         ↑ LÂCHE • SLAM !

      CONNECTE 3 IDENTIQUES

        [ JOUER SLAM → ]

          MODE CLASSIQUE

         RECORD  0 PTS
```

Le mode secondaire doit rester accessible, mais ne pas rivaliser avec la promesse principale.

---

## 3.4. Gameplay en action — **5,5/10**

La capture du glissement montre :

- Un contour blanc autour d'un crâne.
- Un éclair rouge très fin.
- Une trajectoire diagonale sur la grille.
- Un NEXT apparemment inchangé.

### Problème fondamental

Ce feedback communique :

> Je sélectionne une pièce et je trace une connexion.

Il ne communique pas :

> Je fais tourner la prochaine rangée pour préparer mon injection.

C'est cohérent avec V3, mais pas avec SLAM.

### Punch Street-Pop

L'éclair est trop fin et trop peu contrasté pour constituer un événement spectaculaire sur téléphone.

Sur une vidéo TikTok compressée, il risque de pratiquement disparaître.

### Feedback attendu pour SLAM

| Action | Feedback recommandé |
|---|---|
| Contact sur NEXT | Soulèvement visuel de 2–3 px et contour encre |
| Passage d'un cran | Déplacement sec avec petit rebond |
| Rotation circulaire | Réapparition visible de la pièce à l'autre extrémité |
| Match prévisible | Contour sticker exclusivement sur les futures pièces détruites |
| Relâchement | Poussée verticale franche et impact graphique |
| Vague 1 | `SLAM! +30` |
| Vague 2 | `CHAIN ×2 +80` |
| Vague 3+ | Zigzags, éclats d'encre et multiplicateur renforcé |

Les effets doivent être **courts, localisés et lisibles**, jamais permanents.

Une capture fixe ne permet pas de vérifier les animations de 180 ms ni les slams de 350–450 ms. Ils restent donc non validés, pas automatiquement absents.

---

## 3.5. Bonus & malus — **3,0/10**

### Ce que je comprends sans explication

| Élément | Interprétation spontanée |
|---|---|
| Cadenas métallique | Cette pièce est bloquée |
| Cadre fissuré | Cette pièce est endommagée ou libérable |
| Contour rouge | Cette pièce est dangereuse |
| Chiffre rouge « 1 » | Il reste probablement une unité |
| Couronne violette | Nouvelle famille de pièces |

### Ce que je ne comprends pas

- Quel événement a déclenché le malus ?
- Quelle est sa conséquence ?
- Le « 1 » représente-t-il une seconde, une injection ou un point de résistance ?
- Dois-je détruire la pièce ou l'éviter ?
- Comment supprimer le verrou ?
- Quelle différence entre le cadenas et le cadre fissuré ?
- Comment obtenir un bonus ?
- Où activer PURGE, FREIN et CLEAN ?

Le système présente des **états graphiques**, mais pas leurs conséquences.

Le joueur ne doit pas avoir besoin de perdre une partie pour découvrir ce que signifiait le petit chiffre rouge.

### Traitement recommandé

À l'apparition d'un malus :

1. Slam incliné pendant environ 400 ms.
2. Nom court et conséquence explicite.
3. Repli vers un badge compact.
4. Décompte avec unité réelle.
5. Signal visuel immédiat lorsque le malus disparaît.

Exemple de traitement, à adapter à la mécanique réelle :

```text
       🔒 VERROU !
       PIÈCE BLOQUÉE

             ↓

       🔒 1 TOUR
```

Pas de bandeau rectangulaire permanent façon fiche technique. Un sticker incliné, détouré à l'encre, avec une petite ombre dure.

---

## 3.6. Dock stickers — **0/10**

Il n'est pas visible.

L'immense bouton jaune APPEL occupe précisément l'espace qui pourrait accueillir les trois pouvoirs.

Ce bouton est contrasté et confortable à toucher, mais visuellement générique. Il ressemble davantage à un bouton d'interface classique qu'à un élément du monde de SURGE.

### Dock cible

| PURGE | FREIN | CLEAN |
|---|---|---|
| Crâne en flammes | Chrono givré / pause | Bombe de peinture |
| Rouge incandescent | Bleu glacier | Vert acide ou violet |
| Impact offensif | Contrôle du temps | Nettoyage |
| Compteur visible | Compteur visible | Compteur visible |

**FREIN : aucun aimant.**

Chaque pouvoir doit posséder :

- Une silhouette identifiable.
- Un nom court et lisible.
- Une quantité disponible.
- Un état indisponible explicite.
- Un feedback de pression.
- Une zone tactile réelle d'au moins 48 × 48 px CSS.
- Une distinction claire entre disponible, actif et épuisé.

Les effets précis des trois pouvoirs doivent être confirmés par leur implémentation, et non supposés à partir de leur nom.

---

## 3.7. Ergonomie pouce — 390×844

La disposition actuelle possède une bonne base anatomique :

- NEXT se trouve approximativement entre **620 et 675 px** de hauteur.
- Le bouton APPEL se trouve approximativement entre **695 et 780 px**.
- L'action principale est accessible sans remonter le pouce vers le centre de l'écran.

La zone basse est donc bien exploitée **en surface**, mais mal exploitée **en fonction**.

Pour SLAM, NEXT doit devenir la star de l'interaction.

Aujourd'hui, la hiérarchie visuelle dit :

> Regarde la grille, puis appuie sur le gros bouton jaune.

Elle devrait dire :

> Manipule cette rangée et relâche-la.

### Recommandation

- NEXT légèrement incliné graphiquement, sans désaligner les colonnes.
- Poignées latérales ou chevrons `↔`.
- Contour encre plus affirmé.
- Consigne immédiatement associée à la rangée.
- Dock secondaire en dessous, moins dominant que NEXT.
- Aucun bouton supplémentaire nécessaire pour injecter en mode SLAM.

---

## 3.8. Format court 390×700 — **6,3/10**

### Données objectives

```text
Viewport disponible : 390 × 700
Canvas affiché      : 323 × 700
Largeur inutilisée  : 67 px
Réduction           : 17,2 %
Marges latérales    : ~33,5 px par côté
```

Le moteur semble conserver le ratio du grand format en réduisant uniformément la surface de jeu.

### Ce qui fonctionne

- Les huit rangées restent visibles.
- Les six colonnes restent visibles.
- NEXT reste complet.
- Le bouton APPEL n'est pas coupé.
- Les sprites principaux conservent une bonne distinction.

### Ce qui échoue

- Les textes secondaires deviennent petits.
- Les détails des verrous se dégradent.
- La consigne VORTEX est superposée à la tôle.
- La largeur disponible est sous-exploitée.
- Le dock stickers ne peut pas être validé puisqu'il est absent.

**`bottom: 700` ne signifie pas que l'interface est ergonomiquement conforme.** Cela démontre uniquement que le canvas se termine au bord du viewport.

### Layout cible proposé

Budget indicatif en pixels CSS, à adapter aux safe areas :

| Zone | 390×844 | 390×700 |
|---|---:|---:|
| HUD | 80 px | 62 px |
| Arène 6×8 | 496 px | 424 px |
| NEXT + chrono | 80 px | 66 px |
| Consigne | 28 px | 24 px |
| Dock stickers | 112 px | 92 px |
| Marges et sécurité | 48 px | 32 px |
| **Total** | **844 px** | **700 px** |

Le format court peut conserver des cellules carrées d'environ 53 px et utiliser davantage la largeur disponible pour le HUD et les commandes.

Il faut une **recomposition responsive**, pas uniquement une réduction photographique de toute l'interface.

---

# 4. Top 3 correctifs prioritaires

## 🥇 P0 — Corriger le routage QA et présenter réellement SLAM

**Impact : critique — Code JS obligatoire**

C'est la priorité absolue. Ne pas engager une nouvelle passe de polish sur V3 avant ce contrôle.

### Correctifs

- Faire démarrer le mode SLAM par défaut sur `?qa=1`.
- Conserver V3 accessible explicitement par un scénario distinct.
- Faire hériter `?qa=malus` du mode réellement testé.
- Exposer le mode actif dans la télémétrie.
- Capturer le glissement sur NEXT, pas sur une pièce de l'arène.
- Neutraliser les éléments APPEL/VORTEX dans SLAM.
- Tester le chemin normal depuis le bouton « JOUER SLAM ».

### Télémétrie attendue

Exemple de contrat QA à ajouter, pas de champs actuellement confirmés :

```json
{
  "active_mode": "slam",
  "grid_cols": 6,
  "grid_rows": 8,
  "next_count": 6,
  "idle_timeout_ms": 3500,
  "rotation_offset": 1,
  "input_locked": false,
  "legacy_vortex_visible": false,
  "legacy_appel_visible": false
}
```

### Critères d'acceptation

- Décalage 0 : 30 points.
- Décalage +1 : 110 points.
- Décalage +4 : 0 point.
- Six orientations circulaires.
- Injection automatique après 3 500 ms sans cran effectif.
- Relâchement sans décalage fonctionnel.
- Aucune double injection.
- Aucune 31e rangée.

**Réglage JSON seul : non.**

Le délai peut être configurable. Le routage, les entrées, la résolution et le verrouillage relèvent du code.

---

## 🥈 P0 — Remplacer APPEL par un véritable dock stickers responsive dans SLAM

**Impact : compréhension, identité graphique et ergonomie — JS + assets + JSON**

### À implémenter en JS

- Création des trois commandes interactives.
- Gestion des stocks et états.
- Gestion des zones tactiles.
- Positionnement selon la hauteur disponible.
- Respect des safe areas.
- Séparation stricte entre manipulation de NEXT et activation d'un bonus.
- Suppression des superpositions avec la tôle.

### À régler dans `game_config.json`

Sous réserve que ces paramètres existent ou soient ajoutés au schéma, exemple de configuration cible :

```json
{
  "dock": {
    "enabled": true,
    "height": 112,
    "compactHeight": 92,
    "compactBreakpoint": 740,
    "minHitSize": 48,
    "gap": 8,
    "labelSize": 15,
    "compactLabelSize": 13,
    "iconSize": 58,
    "compactIconSize": 48,
    "strokeColor": "#0D0D12",
    "strokeWidth": 4
  }
}
```

Ce JSON est une proposition de paramètres, pas une affirmation sur la structure actuelle du fichier.

### Assets nécessaires

```text
assets/sprites/bonus_purge.png
assets/sprites/bonus_frein.png
assets/sprites/bonus_clean.png
```

### Critère d'acceptation

Sur les deux formats, les trois icônes, leurs libellés et leurs compteurs sont visibles en entier sans masquer NEXT ni l'arène.

---

## 🥉 P1 — Donner du punch et surtout du sens aux événements

**Impact : compréhension instantanée et potentiel TikTok — JS + JSON**

Le jeu n'a pas besoin de davantage de glow. Il a besoin de meilleurs événements.

### Réglages visuels proposés

```json
{
  "feedback": {
    "waveDurationMs": 180,
    "eventSlamMs": 400,
    "eventRotationDeg": -7,
    "impactScale": 1.16,
    "previewStrokePx": 3,
    "chainBoltWidthPx": 5,
    "chainInkWidthPx": 8,
    "permanentGlow": false
  }
}
```

Là encore, paramètres proposés à raccorder au code si nécessaire.

### Travail JS indispensable

- Calcul exact du groupe admissible au premier impact.
- Surbrillance exclusive des pièces réellement éliminables.
- Présentation des gains par vague.
- Affichage du multiplicateur.
- Déclenchement et repli des slams.
- Décompte explicite des malus.
- Synchronisation des effets avec les événements de gameplay.

### Résultat cible

```text
        SLAM!
        +30

          ↓

      CHAIN ×2
        +80

          ↓

      TOTAL +110
```

Le joueur doit comprendre pourquoi il a marqué 110 points, et pas seulement constater que son score a augmenté.

---

## Synthèse JSON vs JS

| Correctif | JSON | JS | Assets |
|---|:---:|:---:|:---:|
| Routage SLAM / V3 | Possible | ✅ | — |
| Délai d'inactivité | ✅ | ✅ | — |
| Rotation de NEXT | — | ✅ | — |
| Résolution des cascades | — | ✅ | — |
| Taille des stickers | ✅ | ✅ | — |
| Illustrations des pouvoirs | — | Intégration | ✅ |
| Dock responsive | Paramètres | ✅ | — |
| Couleurs et épaisseurs | ✅ | Rendu | — |
| Slams et décomptes | Paramètres | ✅ | Facultatif |
| Prévisualisation exacte | — | ✅ | — |
| Instrumentation QA | — | ✅ | — |

---

# 5. Alertes runtime

## État technique transmis

| Indicateur | Valeur | Verdict |
|---|---|---|
| `capture_ok` | `true` | 🟢 |
| `error_count` | `0` | 🟢 |
| Console JS | Aucune erreur détectée | 🟢 |
| `has_surge_config` | `true` | 🟢 |
| `surge_config_version` | `v3.0-streetpop` | 🟠 Vérifier le mode effectivement chargé |
| `render_mode` | `sprites` | 🟢 |
| Canvas standard | 390×844 | 🟢 |
| Canvas court | 323×700 | 🟠 Réduction excessive de l'UI |
| `scene` | `GameScene` | 🟠 Mode SLAM non identifié |
| `malus_scene` | `GameScene` | 🟠 État logique non confirmé |
| `fps_estimate` | 31 FPS | 🔴 Performance à investiguer |
| Réseau / 404 | Non documenté séparément | ⚪ Non validé |

## 🔴 Performance : 31 FPS estimés

Pour un puzzle mobile 2D de 48 cellules, c'est insuffisant comme résultat de référence si cette mesure reflète la cadence réelle sur l'appareil cible.

| Cadence | Budget par image |
|---|---:|
| 60 FPS | 16,7 ms |
| 45 FPS | 22,2 ms |
| 31 FPS | 32,3 ms |

À 31 FPS, une vague de 180 ms dispose d'environ **5 à 6 images** pour communiquer la destruction, le mouvement et le résultat.

C'est peu pour obtenir une sensation arcade nerveuse.

### Vérifications prioritaires

1. Vérifier si l'environnement de capture est plafonné autour de 30 FPS.
2. Mesurer sur un téléphone réel de milieu de gamme.
3. Contrôler les objets graphiques recréés à chaque frame.
4. Vérifier l'absence de `postFX.addGlow()` permanent sur les pièces.
5. Mettre en cache les éléments statiques de l'arène.
6. Réutiliser les particules, textes flottants et effets d'impact.
7. Éviter les recalculs de prévisualisation tant que l'orientation de NEXT ne change pas.

Les captures ne permettent pas d'identifier la cause exacte de cette cadence.

### Cible de validation

- 60 FPS visés au repos et pendant le glissement.
- Au moins 50 FPS soutenus pendant les cascades sur l'appareil de référence.
- Aucun blocage perceptible lors de l'injection.
- Aucun cumul d'effets après plusieurs parties.

---

# 6. Conformité au System Design SLAM

| Exigence | État Cycle #39 |
|---|---|
| Grille 6×8 | ✅ Visible |
| Six pièces NEXT alignées | ✅ Visible |
| Quatre familles de sprites | ✅ Visibles sur l'ensemble des captures |
| Rotation circulaire par crans | ⚪ Non démontrée |
| Prévisualisation exclusive | ⚪ Non démontrée |
| Relâchement sur NEXT | ⚪ Non démontré |
| Chrono d'inactivité 3 500 ms | 🔴 Affichage incompatible à investiguer |
| Injection unique | ⚪ Non testée |
| Verrouillage des entrées | ⚪ Non testé |
| Gestion du dépassement du plafond | ⚪ Non testée |
| Composantes orthogonales admissibles | ⚪ Non testées |
| Gravité et identités descendues | ⚪ Non testées |
| Absence de destruction spontanée | ⚪ Non testée |
| Score par vague ×1 à ×4 | ⚪ Non testé |
| Références 30 / 110 / 0 | ⚪ Non testées |
| Victoire immédiate à 30 | ⚪ Non testée |
| Défaite après stabilisation | ⚪ Non testée |
| Consigne SLAM en gameplay | 🔴 Absente |
| Dock PURGE / FREIN / CLEAN | 🔴 Absent |
| Malus identifiable visuellement | 🟠 Partiellement |
| Animation des vagues | ⚪ Non vérifiable |
| Aucun glow permanent | 🟢 Pas de glow envahissant visible |
| Console sans erreur | ✅ Télémétrie conforme |
| Réseau sans 404 | ⚪ Non validé |
| Compréhension autonome ≤3 s | ⚪ Gate humain non exécuté |
| Envie de rejouer la même grille | ⚪ Gate humain non exécuté |

---

# 7. Gate de sortie recommandé pour le Cycle #40

Je demanderais les captures suivantes **avant toute nouvelle notation définitive** :

| Capture | Preuve attendue |
|---|---|
| `01_title.png` | SLAM clairement prioritaire |
| `02_slam_idle.png` | Grille, NEXT, 3,5 s, consigne et dock |
| `03_slam_drag.png` | Rotation +1 et prévisualisation exacte |
| `04_slam_wave1.png` | Trois rouges, +30 |
| `05_slam_wave2.png` | Quatre bleus, ×2, +80 |
| `06_slam_malus.png` | Nom, conséquence et durée du malus |
| `07_slam_bonus.png` | PURGE, FREIN et CLEAN exploitables |
| `08_short_390x700.png` | Dock entier, aucun chevauchement |
| `09_slam_win.png` | RUN 30/30, score et rejouer |
| `10_v3_regression.png` | Ancien mode toujours fonctionnel |

Ajouter une vidéo courte de 8 à 12 secondes permettrait enfin de juger le rythme, la rotation, les impacts et les cascades.

---

# Verdict du directeur artistique

> **SURGE a trouvé ses personnages. Il doit maintenant trouver une interface à leur hauteur.**

Les sprites sont suffisamment forts pour porter une vraie identité de marque. Le cadre métallique fonctionne. La palette fonctionne. Le logo fonctionne.

Il ne faut surtout pas repartir dans une refonte graphique complète.

En revanche, je refuse de valider un nouveau cycle qui présenterait encore le gameplay V3 sous une nouvelle promesse SLAM, ou un bouton APPEL à la place du dock attendu.

| Indicateur | Cycle #39 | Objectif prochain cycle |
|---|---:|---:|
| Qualité visuelle | **7,0/10** | 8,5+/10 |
| Compréhension bonus/malus | **3,0/10** | 8+/10 |
| Personnalité des pièces | **8,8/10** | Maintenir |
| Performance estimée | **31 FPS** | 60 FPS visés |
| Publication | 🔴 NO-GO | Gate QA + humain |

**Priorité absolue du Cycle #40 : capturer le bon jeu, rendre NEXT irrésistible à manipuler et faire comprendre chaque pouvoir sans ouvrir un tutoriel.**
