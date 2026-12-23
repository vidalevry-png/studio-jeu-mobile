# Rapport Cycle #37 [MODE=dev] (2026-12-23 18:41)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #37 [MODE=dev] (2026-12-23 18:41)

**Statut build :** ✅ `index.html` mis à jour (`patch (12 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 77738 in / 43271 out | **Application :** `patch (12 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra, gpt-6.2-sol, gpt-6.2-astra, gpt-6.1-terra, gpt-6.1-sol, gpt-6-sol, gpt-6-luna, gpt-6-astra`)*

1. Centraliser les lectures via CFG ; isoler le mode V3 et neutraliser les anciens pouvoirs, gestes, événements, jauges et interfaces sans supprimer leur code ni modifier les configurations.
2. Corriger la résolution chaîne/Vortex : conserver le ray-casting `py + 1e-9`, exiger une proie intérieure, dédupliquer captures et dégâts, appliquer le nouveau score.
3. Installer un générateur déterministe indépendant des FX pour la grille et les 30 rangées ; conserver NEXT matérialisé jusqu’à son insertion exacte.
4. Remplacer la progression sectorielle par RUN 30 ; piloter une échéance unique, la grâce tactile plafonnée, la résolution hors déplacement et la montée de 150 ms sous garde `isAnimating`.
5. Implémenter APPEL avec contrôle atomique de disponibilité et capacité, marquage or persistant, ×2 conditionnel unique, expiration automatique et conservation intégrale de l’échéance.
6. Ordonner les priorités : terminer le tracé, résoudre le coup, appliquer la gravité, traiter FINISH ou débordement puis pousser ; préserver la reprise pub −3 lignes et gérer l’absence de coup.
7. Adapter le HUD et le dock à RUN/NEXT/APPEL ; retirer les indications obsolètes, conserver sprites, cadre Street-Pop, chaîne électrique et lisibilité sans glow permanent.
8. Préserver les hooks QA ; tester 390×700 et 390×844, déterminisme, scores, ×2, grâce, débordement, FINISH et console ; rapport court distinguant traces, hypothèses et tests humains restants.

### 2. Résumé Claude (Dev)
1. **Fait :** la nouvelle `RunScene` hérite de `GameScene` (clé et hooks QA inchangés, ancien code conservé mais inactif) et contient le barème V3, la suite à graine (`?seed=N`), NEXT, RUN 30, l'horloge unique avec grâce, APPEL et le HUD. `?qa=malus` démarre à 24/30.
2. **À valider :** défaite si la rangée du haut est occupée à la poussée (avant : dès qu'une pièce l'atteignait) ; surcharge effacée en 2 tracés ou 1 Vortex ; une chaîne voisine retire 1 cran par verrou ; horloge suspendue pendant l'animation du Vortex (~0,3 s).
3. **Preuves :** relecture du code seulement, rien n'a été exécuté. R

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit DA & UX Mobile · Cycle #37

**Verdict : meilleure hiérarchie de jeu, mais régression de l’identité Street-Pop sur les interfaces.** Le plateau possède une vraie personnalité. L’écran titre, le bouton APPEL et la communication des événements ne sont pas encore au niveau de cette promesse.

## 0. Contrôle préalable des captures

| Capture | Contrôle | Verdict |
|---|---|---|
| `02_gameplay.png` | Grille 6 colonnes × 8 rangées, dont 4 occupées et 4 libres | ✅ Conforme |
| `04_malus.png` | Crâne en L5/C3 encadré de rouge, compteur « 1 », marquage danger | ✅ Malus visuellement présent |
| `05_short_390x700.png` | Plateau, NEXT, APPEL et consigne inférieure intégralement visibles | ✅ Sans troncature |
| Dock PURGE / FREIN / CLEAN | Absent du gameplay actuel, y compris en grand format | 🔴 Non conforme à la charte |

**Pas d’alerte bloquante de cadrage. En revanche, alerte bloquante de conformité : le dock stickers demandé a disparu.** Ce n’est pas un problème de viewport court.

Le malus est représenté graphiquement, mais son activation logique et son effet ne peuvent pas être certifiés par une image fixe.

---

## 1. Notation stricte

| Critère | Note |
|---|---:|
| Personnalité des pièces | **8,5/10** |
| Arène et cohérence chromatique | **8/10** |
| Hiérarchie du HUD | **7/10** |
| Écran titre | **4,5/10** |
| Feedback de tracé et nervosité | **5,5/10** |
| Dock et commandes | **5/10** |
| Adaptation 390×700 | **7/10** |
| Compréhension du bonus APPEL | **5,5/10** |
| Compréhension du malus | **2,5/10** |

### Notes globales

- **Note visuelle : 6,6/10**
- **Compréhension Bonus & Malus sans tuto : 4/10**

Ces notes évaluent les captures, pas les résultats d'un test utilisateur.

**Statut : prototype avancé, pas prêt Play Store / TikTok.** L’écart avec les 8,5/10 vient principalement des interfaces et du feedback, pas des sprites.

---

## 2. Verdict Avant / Après

| Élément | Cycle précédent | Cycle #37 | Évolution |
|---|---|---|---|
| Objectif principal | VORTEX 0/3, SEC-02 | RUN 0/30 | 🟢 Plus direct |
| Hiérarchie du score | Plusieurs informations concurrentes | Score et progression dominants | 🟢 |
| Anticipation | Poussée peu matérialisée | NEXT avec les six futures pièces | 🟢 Très bon |
| Chrono | Logique de jauge SURGE | Décompte numérique associé à NEXT | 🟢 |
| Action principale | Trois commandes concurrentes | Un gros bouton APPEL | 🟢 Ergonomie |
| Richesse graphique du dock | Trois stickers illustrés | Rectangle jaune générique | 🔴 Forte régression |
| Compréhension des effets | FREIN prêt, effet et durée explicités | Malus rouge avec « 1 » | 🔴 |
| Densité d’information | Trop de statistiques et de stocks | Interface simplifiée | 🟢 |
| Identité arcade | Présente jusque dans les commandes | Concentrée sur le plateau | 🔴 |

### Ce qu’il faut absolument conserver

La suppression du panneau SURGE avec ses pourcentages et ses explications façon fiche technique est une bonne décision. L’ancienne interface demandait trop de lecture.

NEXT est également un vrai progrès : le joueur peut anticiper la prochaine rangée et prendre une décision.

### Ce qu’il ne fallait pas sacrifier

**Simplifier l’interface ne signifie pas supprimer sa direction artistique.**

L’ancien dock était surchargé, mais possédait une signature graphique. Le nouveau bouton APPEL est fonctionnel, cependant il pourrait appartenir à n’importe quel jeu mobile.

Il faut récupérer la personnalité graphique de l’ancien dock, sans récupérer sa surcharge informationnelle.

---

## 3. Audit Street-Pop / Cel-Shading & ergonomie

### 3.1. Écran titre — 🔴 Rupture artistique majeure

C’est la plus mauvaise surprise du cycle.

Le logo SURGE citron avec décalage rose fonctionne. La diagonale typographique et le contraste sont efficaces. Le bouton JOUER est immédiatement identifiable.

Mais juste en dessous :

- Quatre tuiles rouges avec des **triangles géométriques**.
- Un traitement brillant de puzzle générique.
- Un symbole central abstrait.
- Aucun des personnages emblématiques du jeu.
- Aucune continuité avec l’arène industrielle taguée.

**La charte interdit explicitement ce retour aux formes géométriques.**

Plus grave : la démonstration du Vortex représente une boucle autour d’un symbole abstrait, et non autour d’une véritable pièce capturable.

Or, dans le système actuel, une boucle vide ne produit pas de Vortex. L’illustration risque donc d’enseigner le mauvais modèle mental.

**Direction artistique recommandée :**

Une boucle de huit crânes enflammés autour d’une étoile verte, avec un contour électrique qui se ferme et un impact comic **« VORTEX ! +130 »**.

Le joueur doit découvrir sur le titre exactement le geste qu’il reproduira en partie.

---

### 3.2. Pièces — 🟢 Le meilleur asset du jeu

Les sprites sont largement au-dessus du reste de l’interface.

| Pièce | Diagnostic |
|---|---|
| 💀 Crâne en flammes | Excellente silhouette, expression agressive, belle séparation des flammes |
| ⚡ Éclair | Lecture instantanée, même à petite taille |
| ⭐ Étoile narquoise | Très forte personnalité, potentielle mascotte |
| 👑 Couronne-œil | Bonne silhouette distinctive, visible dans NEXT sur la capture malus |
| 🔒 Verrou intact | Très identifiable grâce au cadenas et aux deux témoins cyan |
| 🔓 Verrou fissuré | Bonne différenciation grâce aux fissures orange |

Les contours noirs, les aplats saturés et les ombres franches fonctionnent ensemble.

Petit défaut : les détails du crâne et des cadres métalliques deviennent légèrement brouillons dans le petit format. À surveiller, sans redessiner les sprites.

**Ne pas lancer un nouveau chantier graphique sur les quatre pièces. Elles sont déjà au niveau attendu.**

---

### 3.3. Arène et HUD — 🟢 Solides, encore perfectibles

Le cadre industriel, les rivets, les bandes de danger et les projections de peinture installent correctement l’univers.

Le centre sombre fait bien ressortir les stickers sans provoquer de fatigue visuelle immédiate.

Le score blanc et RUN vert acide sont lisibles en moins d’une seconde.

En revanche :

- `GRILLE #37` occupe une place qui pourrait servir à communiquer un état de jeu.
- `BEST 0` est secondaire et pourrait être davantage discrétisé.
- La ligne de danger ressemble encore à une séparation d’interface.
- Le chrono `5,4 s` manque de poids visuel pour une mécanique centrale.

La zone danger devrait devenir physiquement menaçante à l’approche du débordement : hachures, impacts, vibration visuelle localisée. Pas de glow permanent.

---

### 3.4. Tracé en action — 🟠 Manque de punch

La capture du glissé montre effectivement :

- Une pièce sélectionnée.
- Un cadre blanc arrondi.
- Un filament électrique rouge en zigzag.

Le problème est son **épaisseur et son contraste**.

Le filament paraît fragile face aux énormes silhouettes des sprites. Le cadre blanc ressemble davantage à un focus de sélection d’interface qu’à une pièce chargée d’énergie.

Je recommande :

- Sous-trait noir de **6 à 8 px**.
- Trait énergétique coloré de **4 à 5 px**.
- Cœur blanc de **1,5 à 2 px**.
- Petit impact étoilé à chaque nouvelle pièce validée.
- Agrandissement très bref de la pièce sélectionnée, environ **108 %**.

Différencier aussi la liaison déjà validée du segment provisoire allant vers le doigt.

La capture ne permet pas d’évaluer la fermeture complète d’une boucle, les explosions, ni la durée des slams. **Je ne valide donc pas ces animations.**

---

### 3.5. APPEL — 🟠 Très accessible, insuffisamment explicite

Le bouton jaune est impossible à manquer. C’est positif.

À 390×844, il représente approximativement **360×85 px CSS**. La cible tactile est généreuse et accessible aux deux pouces.

Mais le texte actuel :

> NEXT monte · Vortex avec l’or = ×2

ne répond pas suffisamment aux questions :

- Pourquoi faire monter une rangée volontairement ?
- Où apparaîtra l’or ?
- Faut-il capturer la pièce dorée ou la relier ?
- Combien de temps le bonus reste-t-il disponible ?

La nuance est fondamentale : **l’or doit appartenir au contour du véritable Vortex.**

Je proposerais une commande sticker inclinée, avec une rangée dorée et une flèche ascendante illustrées :

**APPEL ↑ +1 RANGÉE**  
**ENCERCLER AVEC L’OR = ×2**

Après utilisation, remplacer la commande active par un état illustré, par exemple :

**OR ACTIF ×2**  
**Ferme une boucle avec l’or !**

Avec un décompte synchronisé sur la poussée automatique, sans créer de nouveau chrono logique.

Aucune capture ne montre actuellement l’APPEL activé : impossible de juger le marquage doré après gravité.

---

### 3.6. Malus actif — 🔴 Compréhension insuffisante

C’est le point faible principal du gameplay.

Sur `04_malus.png`, on distingue un crâne rouge entouré de rouge avec un petit « 1 » et un marquage de chantier.

Sans connaissance préalable, ce « 1 » pourrait signifier :

- Un point de vie.
- Un tour restant.
- Une seconde avant explosion.
- Une pièce spéciale.
- Un objectif de capture.

Rien n’indique clairement l’effet, son échéance ou la manière de le neutraliser.

Le rouge sur le rouge du crâne dégrade également sa détection périphérique.

**Le joueur voit une anomalie. Il ne comprend pas la menace.**

Il faut un événement comic au déclenchement, puis un marqueur compact persistant :

- Slam incliné **« SURCHARGE ! »**, durant 350 à 450 ms si c’est bien le type de malus représenté.
- Pictogramme danger jaune/noir suffisamment distinct du sprite.
- Compteur avec une unité ou un symbole compréhensible.
- Courte indication de contre-jeu correspondant à la règle réelle.

Ne pas inventer une conséquence graphique qui n’existerait pas dans le moteur métier.

---

### 3.7. Dock stickers — 🔴 Non conforme

L’ancien dock présentait bien les trois familles visuelles attendues :

- PURGE : crâne enflammé.
- FREIN : chrono givré.
- CLEAN : bombe de peinture.

Le cycle actuel n’en montre aucune.

Il existe donc une contradiction entre la charte visuelle fournie et l’interface du nouveau système APPEL.

**À arbitrer avant le prochain cycle :**

- Si les trois pouvoirs restent jouables, rétablir leurs stickers dans un dock compact.
- S’ils sont volontairement retirés du nouveau système métier, actualiser la charte et appliquer le traitement sticker à APPEL.

Je déconseille de réintroduire les anciennes cartes avec stocks, objectifs, barres de progression et bandeau explicatif. Ce serait rétablir le problème précédent.

---

### 3.8. Viewport court 390×700 — 🟠 Conforme mais sous-exploité

La télémétrie confirme :

```text
Viewport : 390 × 700
Canvas   : 323 × 700
Bottom   : 700
```

Le jeu conserve son ratio vertical par réduction uniforme.

Conséquences :

- Environ **33,5 px de marge de chaque côté**.
- Seulement **82,8 % de la largeur disponible** exploitée.
- Cellules d’environ 51 px au lieu de 62 px.
- Bouton APPEL toujours largement utilisable.
- Texte secondaire nettement plus petit.

La grille et NEXT restent lisibles. Les cibles de jeu restent raisonnables pour le pouce.

En revanche, le texte inférieur :

> VORTEX = boucle autour d’au moins une pièce

est posé sur la traverse métallique et ses rivets. Le contraste est médiocre sur les deux formats.

**Ce n’est pas tronqué, mais ce n’est pas propre.**

Je recommande un layout compact spécifique aux écrans courts, plutôt qu’une simple réduction homothétique de toute la scène.

---

## 4. Top 3 correctifs prioritaires — Cycle #38

### P0 — Unifier le titre, APPEL et le dock avec les sprites Street-Pop

**Impact : identité visuelle, onboarding, première impression.**

- Supprimer définitivement les tuiles à triangles du titre.
- Réutiliser les sprites réels du plateau.
- Montrer une vraie capture intérieure.
- Transformer APPEL en sticker illustré, avec contour encre et ombre dure décalée.
- Arbitrer explicitement la présence des trois pouvoirs historiques.

| Intervention | Technologie |
|---|---|
| Couleurs, échelle, inclinaison, épaisseur | `game_config.json` si exposés |
| Remplacement de la démonstration géométrique | **JS — TitleScene** |
| Démonstration animée du Vortex | **JS — TitleScene** |
| Construction du dock et états interactifs | **JS — GameScene / HUD** |
| Illustration dédiée APPEL | Asset graphique |

**Critère d’acceptation :** aucune tuile géométrique héritée, ni sur le titre ni en partie.

---

### P0 — Rendre le pari APPEL et les malus compréhensibles sans lecture préalable

**Impact : compréhension immédiate et profondeur de jeu perçue.**

Implémenter des états visuels distincts :

| État | Retour attendu |
|---|---|
| APPEL disponible | Sticker jaune, flèche ascendante, +1 rangée |
| APPEL utilisé | Pièces dorées identifiables et état OR ACTIF |
| Vortex éligible | Contour électrique doré et indication ×2 |
| Bonus consommé | Slam de réussite ×2 |
| Bonus expiré | Extinction rapide de l’or |
| Malus déclenché | Slam comic explicite |
| Malus persistant | Pictogramme et compteur lisibles |
| APPEL interdit | État désactivé clairement distinct |

| Intervention | Technologie |
|---|---|
| Palette, textes, tailles et durées des slams | `game_config.json` si exposés |
| Détection des états métier | **JS** |
| Suivi de l’identité des pièces dorées | **JS** |
| Synchronisation avec l’horloge unique | **JS** |
| Animations et repli compact | **JS** |

**Critère d’acceptation :** sans son, un observateur doit pouvoir expliquer pourquoi une pièce est dorée et ce que signifie une pièce dangereuse.

---

### P1 — Renforcer le tracé et créer un véritable layout compact

**Impact : sensation tactile, lisibilité, finition mobile.**

- Renforcer le zigzag électrique avec une construction en trois couches.
- Remplacer le cadre de sélection blanc générique par un impact sticker.
- Dégager le texte inférieur de la traverse métallique.
- Agrandir le chrono.
- Réorganiser les espacements verticaux pour 390×700.
- Préserver des cellules tactiles d’au moins 48 px CSS.
- Maintenir une marge de sécurité inférieure compatible avec les gestes système.

Paramètres cibles proposés, **à ajouter au schéma de configuration s’ils n’existent pas déjà** :

```json
{
  "visual": {
    "chain": {
      "inkWidth": 7,
      "colorWidth": 4.5,
      "coreWidth": 1.8,
      "selectedScale": 1.08
    },
    "events": {
      "slamDurationMs": 400,
      "slamAngleDeg": -8
    },
    "compact": {
      "maxViewportHeight": 740,
      "minCellSize": 48,
      "minSecondaryFontSize": 12,
      "bottomPadding": 12
    }
  }
}
```

Ce JSON est une proposition de réglages, pas une confirmation des clés actuellement reconnues par `v3.0-streetpop`.

Le dessin multicouche du tracé, le recalcul des coordonnées et le layout responsive nécessitent du **code JS**.

---

## 5. Alertes runtime et télémétrie

| Indicateur | Valeur | Diagnostic |
|---|---:|---|
| `capture_ok` | `true` | 🟢 |
| `error_count` | `0` | 🟢 Aucune erreur remontée |
| `has_surge_config` | `true` | 🟢 Configuration présente |
| `surge_config_version` | `v3.0-streetpop` | 🟢 Version attendue |
| `render_mode` | `sprites` | 🟢 Cohérent avec les captures gameplay |
| `scene` | `GameScene` | 🟢 |
| `malus_scene` | `GameScene` | 🟢 Pas de bascule de scène inattendue |
| Canvas standard | 390×844 | 🟢 |
| Canvas court | 323×700 | 🟠 Réduction proportionnelle |
| FPS estimés | 40 | 🟠 À investiguer |

### Performance : attention aux 40 FPS

40 FPS correspondent à environ **25 ms par image**, contre 16,7 ms pour une cible à 60 FPS.

Pour un puzzle à glissé continu, ce n’est pas anodin : le tracé doit donner l’impression d’être collé au doigt.

La mesure reste une estimation dans l’environnement de capture, pas un benchmark sur smartphone physique.

À contrôler en priorité :

1. Absence de `postFX.addGlow()` permanent sur les pièces.
2. Absence de recréation systématique des sprites ou textes dans `update()`.
3. Réutilisation des objets graphiques du tracé.
4. Pooling des particules et impacts.
5. Coût des animations pendant un Vortex et une poussée simultanés.
6. Profilage sur Android milieu de gamme.

Le mode `sprites` est confirmé, mais il ne prouve ni l’absence de postFX permanents ni le chargement de tous les assets externes.

Aucune erreur console n’est signalée. L’absence exhaustive de 404 reste à vérifier dans les traces réseau.

---

## 6. Gate QA avant validation

Les captures ne permettent pas de valider les règles métier. Pour le prochain passage, demander ces preuves déterministes :

| Test | Résultat attendu |
|---|---|
| Boucle vide de quatre pièces | 40 points, aucune explosion Vortex |
| Contour 8 + capture libre 1 | 130 points |
| Même contour avec pièce appelée éligible | 260 points |
| Pièce dorée uniquement à l’intérieur | Pas de ×2 |
| Chaîne normale avec pièce dorée | Pari conservé |
| Verrou encerclé intact | Deux crans détruits, sans double impact |
| APPEL à moins de 1 200 ms | Refus hors suspension |
| Poussée automatique | Expiration du pari |
| Grâce tactile | Maximum 450 ms, déduite de l’intervalle suivant |
| 30e rangée automatique | Fenêtre finale de 3 600 ms |
| 30e rangée appelée | Temps courant restant uniquement |

Il manque également quatre captures décisives :

- APPEL juste après insertion, pièces dorées visibles.
- Vortex fermé avant résolution.
- Impact de réussite ×2 avec score.
- Malus pendant son slam initial, puis après repli.

**Aucune validation métier revendiquée sur ce cycle.**

---

## Décision de direction artistique

| Gate | Décision |
|---|---|
| Qualité des sprites | ✅ GO |
| Identité de l’arène | ✅ GO |
| Nouvelle hiérarchie RUN / NEXT | ✅ GO |
| Cadrage mobile | ✅ GO sous réserve de finition |
| Écran titre Street-Pop | ❌ NO GO |
| Dock conforme à la charte | ❌ NO GO |
| Compréhension autonome des malus | ❌ NO GO |
| Performance mobile finale | 🟠 À mesurer |
| Publication Play Store / TikTok | ❌ NO GO |

**Ma recommandation pour le cycle #38 : ne pas ajouter une seule mécanique.** Consacrer le cycle à la cohérence artistique, à la compréhension du pari et à la satisfaction du geste.

SURGE possède déjà de bons personnages, une arène crédible et une mécanique centrale potentiellement intéressante. Il lui manque maintenant la capacité de faire comprendre et ressentir cette mécanique en trois secondes, sans son et sans fiche explicative.

**Note finale du cycle #37 : 6,6/10.** Le potentiel visuel est à 8,5+, mais l’expérience présentée n’y est pas encore.
