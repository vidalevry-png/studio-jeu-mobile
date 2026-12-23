# Rapport Cycle #35 [MODE=dev] (2026-12-23 16:09)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #35 [MODE=dev] (2026-12-23 16:09)

**Statut build :** ✅ `index.html` mis à jour (`patch (11 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 74701 in / 31572 out | **Application :** `patch (11 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra, gpt-6.2-sol, gpt-6.2-astra, gpt-6.1-terra, gpt-6.1-sol, gpt-6-sol, gpt-6-luna, gpt-6-astra`)*

1. SURTENSION : hitstop visuel 80 ms, slam diagonal jaune/rouge « SURTENSION! ×1.75 » 400 ms + shake sec, repli compact haut ; jamais bloquer les entrées.
2. Rush actif : décompte réel géant 4→1 (alpha 0,22) derrière les pièces + rubans diagonaux défilants latéraux ; maintenir ces trois éléments en `?qa=malus`.
3. Callouts inclinés −10°, gras contour `#0D0D12`, rebond puis fondu 600 ms : `COMBO ×N!` dès 4, `CRACK!`, `PURGE!`, `CLEAN!`, `FREEZE!`, `VORTEX ×N!`.
4. Chaîne : zigzags ADD léger + cœur blanc, segment libre plus fin/translucide ; échelle 1,05→1,15 et vibration progressive, restauration au retrait/relâchement.
5. Vortex et verrou brisé : flash blanc 65 ms + `cameras.main.shake(90,0.004)` ; CRACK! aussi sur fissure, sans cumuler les secousses.
6. PURGE : éclairs en cascade ; FREIN : balayage cyan vertical aller-retour ; CLEAN : flash et balayage graffiti lime ; recycler les Graphics, détruire les FX temporaires.

### 2. Résumé Claude (Dev)
1. Slam `SURTENSION! ×1.75` de 400 ms sans blocage des entrées (hitstop sur les tweens seuls), décompte filigrane et rubans pilotés par `rushActive`, donc maintenus en `?qa=malus`.
2. Callouts, chaîne en zigzag, flash et shake Vortex/verrou, FX PURGE/FREIN/CLEAN sur un seul Graphics recyclé ; le `N` de `COMBO ×N!` est la longueur de chaîne, celui de `VORTEX ×N!` le nombre de jetons aspirés.
3. Corrigé au passage : le cadre du FREIN restait affiché après la fin de l'effet. 11 blocs, non testés en navigateur : à vérifier avec `?qa=1` et `?qa=malus`.

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit artistique & UX mobile · Cycle #35

## 0. Contrôle préliminaire des captures

| Contrôle obligatoire | Résultat | Observation |
|---|---|---|
| `02_gameplay.png` — Grille 6×8 | ✅ PASS | 48 emplacements visibles, dont 24 occupés. |
| `04_malus.png` — Malus actif | ✅ PASS | Surtension explicite, multiplicateur ×1,75, filigrane 4 et rubans danger. |
| `05_short_390x700.png` — Dock intégral | ✅ PASS | Trois stickers entiers, jauges, stocks et message inférieur visibles. |
| Lisibilité 390×700 | ⚠️ LIMITE | Aucune troncature, mais textes secondaires trop petits. |
| Identité Street-Pop sur l'ensemble du jeu | ❌ ÉCHEC | L'écran titre utilise toujours les anciens jetons géométriques. |

**Aucune alerte bloquante de capture ou de cadrage.** En revanche, l'écran titre constitue une non-conformité majeure à la charte artistique.

---

# 1. Notation stricte

| Critère | Note |
|---|---:|
| Identité Street-Pop du gameplay | **8,4/10** |
| Personnalité et reconnaissance des pièces | **8,7/10** |
| Arène et environnement | **7,9/10** |
| Écran titre | **4,8/10** |
| HUD et hiérarchie visuelle | **6,8/10** |
| Dock stickers | **7,8/10** |
| Feedback du glissé | **5,9/10** |
| Présentation de la Surtension | **7,7/10** |
| Ergonomie 390×700 | **7,0/10** |
| Cohérence artistique globale | **6,6/10** |

## **NOTE VISUELLE GLOBALE : 7,2/10**

## **COMPRÉHENSION BONUS & MALUS SANS TUTO : 6,9/10**

**Verdict : propre, identifiable, mais pas prêt Play Store / TikTok.**

Le gameplay commence réellement à avoir une personnalité commerciale. Les sprites ne sont plus le problème principal. C'est désormais l'écart de qualité entre les sprites, l'interface, l'écran titre et les feedbacks qui empêche SURGE de franchir les 8,5.

On a un bon jeu de stickers enfermé dans une interface encore partiellement prototype.

---

# 2. Avant / Après — Cycle précédent vs Cycle #35

## Comparaison directe du gameplay

Les deux captures à 1 500 points en SEC-02 sont **visuellement indiscernables à l'œil**.

| Élément | Cycle précédent | Cycle #35 | Verdict |
|---|---|---|---|
| Sprites des pièces | Identiques | Identiques | 🟰 |
| Disposition de la grille | Identique | Identique | 🟰 |
| Verrous | Identiques | Identiques | 🟰 |
| Bonus ×2 | Identique | Identique | 🟰 |
| HUD supérieur | Identique | Identique | 🟰 |
| Jauge SURGE | Identique | Identique | 🟰 |
| Dock stickers | Identique | Identique | 🟰 |
| Message FREIN prêt | Identique | Identique | 🟰 |

### Progrès constatables

Les captures complémentaires permettent de constater que :

- L'arc électrique de sélection est effectivement rendu.
- La Surtension dispose d'une signalétique complète.
- Le format court conserve l'intégralité des commandes.
- Les états de disponibilité et de stock sont visuellement distincts.

Ce sont des fonctionnalités visibles et appréciables, mais leur nouveauté par rapport au cycle précédent n'est pas démontrée par la paire Avant/Après.

### Régressions

Aucune régression visuelle démontrable sur le gameplay statique.

En revanche, plusieurs dettes artistiques restent manifestes : écran titre géométrique, panneau SURGE trop technique, feedback électrique trop discret.

**Verdict du cycle : stabilité graphique, progrès dynamique partiellement observable, aucun saut qualitatif statique démontré.**

---

# 3. Audit Street-Pop / Cel-Shading

## A. Écran titre — 4,8/10 🔴

C'est le maillon faible du produit.

### Ce qui fonctionne

- Logo SURGE imposant.
- Association lime et rose efficace.
- Bouton JOUER immédiatement identifiable.
- Hiérarchie générale simple.
- Démonstration du principe de fermeture d'une boucle pertinente.

### Ce qui ne fonctionne pas

Les quatre carrés roses brillants avec des triangles noirs appartiennent à une autre direction artistique.

On passe d'un puzzle game géométrique générique à un univers de crânes en flammes, d'étoiles insolentes et de métal tagué dès que la partie commence.

**La première impression du joueur ne correspond pas au jeu qu'il va découvrir.**

Le fond à petits points, les boutons rectangulaires et les jetons glossy donnent encore une impression de maquette d'application.

La mention « TAPE / GLISSE / MAINTIENS » ajoute également des instructions sans expliquer leur fonction respective.

### Direction artistique attendue

- Quatre étoiles narquoises issues des véritables sprites du gameplay.
- Une boucle électrique blanche/cyan à cassures franches.
- Un petit vortex central dessiné façon comic.
- Un logo avec contour encre et ombre dure décalée.
- Des boutons légèrement inclinés façon stickers découpés.
- Quelques projections de peinture et accents halftone.
- Aucun ancien jeton géométrique.

Conserver la composition et la simplicité pédagogique. Remplacer son langage graphique.

---

## B. Pièces iconiques — 8,7/10 🟢

C'est le meilleur élément de SURGE.

| Pièce | Évaluation |
|---|---|
| 💀 Crâne en flammes | Excellent personnage. Silhouette agressive et mémorisable. |
| ⚡ Éclair bleu | Très lisible, y compris en périphérie de vision. |
| ⭐ Étoile narquoise | La meilleure mascotte potentielle du jeu. Excellente expression. |
| 👑 Couronne-œil | Non visible dans les captures, donc non évaluable. |

Les trois familles visibles ont :

- Des silhouettes réellement différenciées.
- Une saturation maîtrisée.
- Des contours noirs suffisamment présents.
- Des ombres dures cohérentes.
- Une reconnaissance qui ne repose pas exclusivement sur la couleur.

Le crâne et l'étoile donnent au jeu sa personnalité.

Les verrous métalliques sont également intéressants. Leurs petits témoins colorés restent cependant difficiles à interpréter instantanément sur le format court.

**Ne pas redessiner les sprites au prochain cycle.** Le rendement artistique serait inférieur à celui d'une refonte de l'écran titre et des feedbacks.

---

## C. Arène — 7,9/10 🟢

### Réussites

- Centre ardoise suffisamment calme.
- Excellente séparation entre pièces saturées et fond sombre.
- Cellules perceptibles sans quadrillage agressif.
- Métal, bandes industrielles et projections de peinture présents.
- Absence de halo permanent visible autour des pièces.
- Bonne lecture de la ligne de danger.

### Faiblesses

Le cadre métallique est surtout expressif aux extrémités de l'écran. Le centre pourrait appartenir à beaucoup d'autres jeux mobiles.

Le marquage « ZONE DANGER » reste relativement sage. Il ressemble davantage à une information permanente qu'à une menace.

Je conserverais néanmoins cette sobriété au repos. Une arène plus chargée en permanence dégraderait la lecture des chaînes.

**La nervosité doit venir des événements, pas du décor permanent.**

---

## D. HUD supérieur et jauge SURGE — 6,8/10 🟠

Le score est bien visible et le secteur jaune fonctionne.

En revanche :

- `VORTEX 0/3` et les trois losanges communiquent deux fois la même progression.
- Les losanges géométriques rappellent l'ancienne identité.
- `BEST 0` flotte dans un espace peu structuré.
- La jauge SURGE ressemble encore à un composant de dashboard.

Le bloc :

> SURGE — 0 %  
> +22 % PAR VORTEX  
> Pause poussée  
> 3,5s à 100 %

est compréhensible, mais beaucoup trop « fiche technique ».

Il explique correctement le système sans jamais donner envie de déclencher le pouvoir.

### Proposition

Remplacer ce panneau par une jauge énergétique découpée, avec une extrémité en éclair :

```text
⚡ SURGE                         0 %
▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰

+22 / VORTEX        PAUSE 3,5 s À 100 %
```

Visuellement : contour encre, remplissage cyan, ombre dure et typographie inclinée. Pas de glow permanent.

Les trois losanges supérieurs gagneraient à devenir trois petits vortex illustrés, vides ou remplis.

---

## E. Glissé de doigt et chaîne électrique — 5,9/10 🔴

Sur la capture en action, on distingue :

- Une cellule sélectionnée avec un contour blanc arrondi.
- Un point de départ blanc.
- Un arc électrique bleu fin.
- Une extrémité translucide.

Le fonctionnement est visible. Le spectacle ne l'est pas suffisamment.

### Problème principal

L'arc est trop fin par rapport à la puissance graphique des pièces.

Le cadre blanc fait davantage penser à un focus de bouton qu'à une sélection électrique.

En mouvement, avec un pouce qui masque déjà une partie de l'écran, l'information risque de disparaître sous le doigt.

### Direction attendue

| Longueur | Feedback recommandé |
|---|---|
| 1 pièce | Petit impact blanc, squash bref, contour encre/cyan. |
| 2 pièces | Arc électrique nettement visible. |
| 3 pièces | Énergie renforcée, chaîne valide immédiatement identifiable. |
| 4 pièces | **COMBO!** incliné et compact. |
| Boucle fermable | Première pièce marquée par une couronne électrique temporaire. |
| Boucle résolue | **VORTEX ×N!** avec impact radial. |

Pour l'arc, viser à l'échelle logique 390 px :

- Sous-trait encre : 6–7 px.
- Corps cyan : 4 px.
- Cœur blanc : 1,5–2 px.
- Zigzags courts et irréguliers.
- Animation uniquement pendant la sélection.

La capture ne montre qu'une pièce clairement sélectionnée : elle ne permet pas de conclure à l'absence du callout COMBO dès quatre pièces.

---

## F. Malus Surtension — 7,7/10 🟢

C'est la capture la plus convaincante pour la communication d'un événement.

### Ce qui fonctionne

- Rubans latéraux jaune/rose immédiatement perceptibles.
- Changement d'état évident.
- Nom du malus explicite.
- Vitesse ×1,75 compréhensible.
- Durée affichée.
- Grand chiffre 4 translucide.
- Pièces encore identifiables derrière le filigrane.
- Score 3 800 et SEC-04 cohérents avec le scénario QA.

Le joueur comprend qu'un danger temporaire est actif.

### Ce qui reste insuffisant

Le bandeau :

> ⚡ SURTENSION · POUSSÉE ×1,75 · 4s

est fonctionnel, mais encore très administratif.

C'est une notification d'état, pas une signature graphique de jeu comic.

Le filigrane est également un peu terne, avec cette teinte jaune brunâtre.

Enfin, le bandeau occupe une partie de la première rangée : il faut contrôler son comportement lorsque la grille est presque pleine. La capture actuelle montre cette zone vide.

### Direction recommandée

Pendant les 400 premières millisecondes :

**⚡ SURTENSION !**  
*ÇA POUSSE ×1,75*

Typographie inclinée, éclatement jaune, contour noir massif, décalage rose.

Puis repli en sticker compact :

**⚡ SURTENSION ×1,75 · 4 s**

Le chiffre géant conserve sa transparence et les rubans restent périphériques.

⚠️ La capture montre l'état compact. Elle ne permet pas de confirmer ou d'infirmer la présence du slam initial de 400 ms, ni la progression effective 4→1.

---

# 4. Compréhension des bonus et malus sans tutoriel

## Note : 6,9/10

| Système | Compréhension immédiate | Diagnostic |
|---|---:|---|
| FREIN disponible | **9/10** | Cyan, TAP ×1 et explication précise. |
| Charge vs stock | **8/10** | Deux niveaux d'information distincts. |
| SURGE | **7,5/10** | Effet expliqué, présentation trop technique. |
| Surtension | **8,5/10** | Danger, vitesse et durée explicites. |
| PURGE | **6/10** | Source de charge visible, effet inconnu. |
| CLEAN | **5,5/10** | « Crans » insuffisamment explicite pour un débutant. |
| Auto-bonus ×2 | **6/10** | Multiplicateur évident, mais cible et durée inconnues. |
| Verrous | **6/10** | Obstacle clair, fonctionnement des crans à découvrir. |
| Objectif Vortex | **7/10** | Objectif visible, fermeture de boucle expliquée au titre. |

### Le meilleur exemple : FREIN

La combinaison suivante est efficace :

- `Vortex 0/2`
- `TAP ×1`
- `FREIN prêt · Poussée −40% · 5s`

Le joueur peut comprendre qu'il dispose d'une utilisation même lorsque la charge courante est vide.

C'est exactement la distinction attendue entre constitution du stock et activation manuelle.

### Le problème : PURGE et CLEAN

Un nouveau joueur voit :

```text
PURGE               CLEAN
Combos 2/3          Crans 0/4
STOCK 0/3           STOCK 0/2
```

Il sait comment progresser, mais pas pourquoi ce serait intéressant.

Les explications de première disponibilité doivent absolument conserver un langage orienté résultat :

| Pouvoir | Message conseillé |
|---|---|
| PURGE | **PURGE prête ! Efface la couleur dominante.** |
| FREIN | **FREIN prêt ! Poussée −40 % pendant 5 s.** |
| CLEAN | **CLEAN prêt ! Nettoie et retire 1 cran par verrou.** |
| ×2 | **SCORE ×2 · 6 s** |
| VOLT | **VOLT ! +35 SURGE** |
| SHOCK | **SHOCK ! Nettoyage en anneau.** |

Affichage non bloquant pendant la durée métier prévue.

Le détail des points peut rester dans l'aide. Il n'a pas besoin d'alourdir le dock permanent.

---

# 5. Dock stickers et ergonomie pouce

## Dock — 7,8/10

Bonne direction artistique.

Les trois cartes ont enfin une existence graphique propre :

- PURGE possède sa dominante rose.
- FREIN est immédiatement repérable en cyan.
- CLEAN possède sa bombe de peinture.
- Le chrono de FREIN est cohérent, sans ambiguïté avec un aimant.
- Les contours blancs et les inclinaisons donnent un effet sticker.
- L'utilisation disponible se distingue clairement d'un stock vide.

### Points à améliorer

Les illustrations individuelles restent petites par rapport aux textes.

La bombe CLEAN, notamment, devient difficile à identifier à première vue en 390×700. La tendance jaune du libellé CLEAN éloigne aussi légèrement sa signature du graffiti lime attendu.

Le dock reste très structuré en trois rectangles. Son style sticker fonctionne, mais pourrait gagner en personnalité grâce à des titres plus expressifs et des illustrations légèrement plus présentes, sans remplacer les assets existants.

---

## Viewport court 390×700 — 7/10

### Résultat technique

| Mesure | Valeur |
|---|---:|
| Largeur du viewport | 390 px |
| Largeur réelle du canvas | 323 px |
| Hauteur du canvas | 700 px |
| Largeur inutilisée | 67 px |
| Marges latérales approximatives | 33,5 px chacune |
| Réduction par rapport au format normal | 17,2 % |
| Débordement inférieur | 0 px |

Le jeu est manifestement réduit proportionnellement pour tenir en hauteur.

**Ce n'est pas un véritable layout adaptatif : c'est une réduction globale qui fonctionne.**

### Conséquences ergonomiques estimées sur les captures

| Élément | 390×844 | 390×700 |
|---|---:|---:|
| Pas d'une cellule | ~62 px | ~51 px |
| Largeur d'une carte | ~110 px | ~91 px |
| Hauteur d'une carte | ~101 px | ~84 px |
| Hauteur visuelle du bouton TAP | ~30 px | ~25 px |
| Texte secondaire des charges | ~11 px | ~9 px |

Les cartes restent accessibles au pouce **à condition que toute leur surface soit interactive**. Une zone tactile limitée au rectangle TAP serait insuffisante.

Les pièces demeurent assez grandes pour le glissé. Les informations secondaires, elles, deviennent fragiles.

### Recommandations

- Garantir une cible tactile minimale de 44×44 px CSS, idéalement 48×48.
- Rendre toute la carte disponible activable.
- Maintenir les textes de charge à 11–12 px CSS minimum.
- Réduire les espaces secondaires plutôt que tous les éléments uniformément.
- Exploiter davantage la largeur disponible sur les écrans courts.
- Vérifier les safe areas et la barre de navigation mobile réelle.

La télémétrie confirme que le canvas finit exactement à 700 px. Elle ne garantit pas sa compatibilité avec toutes les barres système mobiles.

---

# 6. TOP 3 des correctifs — Cycle #36

## 🥇 PRIORITÉ 1 — Éliminer l'ancien écran titre géométrique

**Impact : critique pour la cohérence commerciale.**

| Intervention | Nature |
|---|---|
| Remplacer les quatre triangles par les sprites existants | **JS** |
| Réutiliser le rendu électrique du gameplay | **JS** |
| Redessiner le vortex de démonstration | **JS** |
| Ajouter contour encre et ombre dure au logo | **JS / asset** |
| Ajuster palette, rotations, amplitudes | **JSON si exposé** |

### Critères d'acceptation

- Aucun ancien jeton géométrique.
- Même identité entre titre et gameplay.
- Boucle immédiatement compréhensible.
- CTA JOUER dominant.
- Aucun élément coupé sur les deux formats.

**Ne pas toucher aux règles métier.**

---

## 🥈 PRIORITÉ 2 — Donner une véritable signature électrique aux événements

**Impact : critique pour la sensation de jeu et les vidéos courtes.**

| Intervention | Nature |
|---|---|
| Arc électrique multicouche | **JS** |
| Épaisseur et palette de l'arc | **JSON si exposé** |
| Intensification selon longueur de chaîne | **JS** |
| Remplacement du cadre blanc de sélection | **JS** |
| Slam COMBO / VORTEX / CRACK | **JS** |
| Transformation du bandeau Surtension en sticker | **JS** |
| Opacité du filigrane et rotation des slams | **JSON si exposé** |

### Critères d'acceptation

- Chaîne visible immédiatement sans zoom.
- Différence nette entre une sélection simple et une chaîne valide.
- COMBO identifiable dès quatre pièces validées.
- Impact comic initial, puis repli compact.
- Aucune obstruction durable de la grille.
- Aucun glow permanent.
- Aucun changement du scoring, des jauges ou des temporisations métier.

---

## 🥉 PRIORITÉ 3 — Sortir le HUD du style dashboard et améliorer le format court

**Impact : élevé pour la compréhension et la rétention.**

| Intervention | Nature |
|---|---|
| Transformer SURGE en jauge énergétique illustrée | **JS** |
| Remplacer les losanges par des mini-vortex | **JS / asset** |
| Supprimer les redondances du HUD | **JS** |
| Adapter le layout aux rapports d'écran courts | **JS** |
| Garantir les tailles minimales des textes | **JS + JSON si exposé** |
| Étendre les hitboxes à la totalité des stickers | **JS** |
| Ajuster couleurs, marges et tailles | **JSON si exposé** |

### Critères d'acceptation

- Aucun texte essentiel sous 11 px CSS.
- Aucune troncature sur les deux formats.
- Aucune réduction excessive de la zone tactile.
- Jauge SURGE compréhensible sans panneau explicatif rectangulaire.
- Dock stickers existant conservé.

### Important concernant `game_config.json`

La télémétrie confirme le chargement de la configuration, mais son schéma n'est pas fourni. Il serait donc incorrect d'affirmer que les paramètres graphiques cités sont déjà modifiables en JSON.

**Le JSON règle des valeurs que le moteur sait déjà consommer. Il ne peut pas, à lui seul, créer une nouvelle composition, un rendu multicouche ou un véritable layout responsive.**

---

# 7. Audit runtime et performances

| Indicateur | Valeur | Verdict |
|---|---|---|
| `capture_ok` | `true` | ✅ |
| `scene` | `GameScene` | ✅ |
| `malus_scene` | `GameScene` | ✅ |
| `has_surge_config` | `true` | ✅ |
| Version | `v3.0-streetpop` | ✅ |
| `render_mode` | `sprites` | ✅ |
| Erreurs console JS | 0 | ✅ |
| Canvas normal | 390×844 | ✅ |
| Canvas court | 323×700 | ✅ Cadrage |
| FPS estimés | **38** | 🟠 |
| Requêtes HTTP 404 | Non renseignées | ⚪ À vérifier |

## Alerte performance : 38 FPS

C'est le principal risque technique du cycle.

| Indicateur | Temps par frame |
|---|---:|
| Cible 60 FPS | 16,67 ms |
| Mesure estimée 38 FPS | 26,32 ms |
| Écart au budget 60 FPS | +9,65 ms |

Pour un jeu basé sur le glissé continu, la réactivité est fondamentale. Un arc électrique plus spectaculaire ne compensera jamais un geste qui paraît saccadé.

La mesure étant estimée, elle mérite confirmation sur appareil réel avant d'attribuer le problème au moteur.

### Vérifications JS prioritaires

1. Profiler les reconstructions de `Graphics` et de textes à chaque frame.
2. Vérifier l'absence de `postFX.addGlow()` permanent sur les pièces.
3. Mettre en cache les éléments statiques de l'arène et du HUD.
4. Réutiliser les objets d'effets, particules et callouts.
5. Éviter les allocations répétées pendant `pointermove`.
6. Mesurer séparément repos, glissé, Vortex et malus actif.
7. Contrôler les requêtes réseau pour certifier zéro 404.

Le canvas interne de 390×844 correspond à la taille logique annoncée. Il faut également vérifier la netteté sur écran haute densité, sans augmenter aveuglément la résolution interne alors que la performance est déjà sous surveillance.

---

# 8. Conformité au System Design

Les captures statiques ne permettent pas de certifier toute la logique métier.

| Fonctionnalité | Statut |
|---|---|
| 1 500 points → SEC-02 | ✅ Confirmé |
| 1 999 points → SEC-02 | ⚪ Non testé |
| 2 000 points → SEC-03 | ⚪ Non testé |
| 3 800 points → SEC-04 avec malus | ✅ Confirmé |
| CLEAN disponible visuellement en SEC-02 | ✅ Confirmé |
| PURGE : seuil de 3 combos | ✅ Affiché |
| FREIN : seuil de 2 Vortex | ✅ Affiché |
| CLEAN : seuil de 4 crans | ✅ Affiché |
| Stocks plafonnés 3/3/2 | ✅ Affichés |
| Distinction charge et stock | ✅ Confirmée visuellement |
| Activation manuelle TAP ×N | ✅ Affordance visible |
| Première disponibilité FREIN | ✅ Message visible |
| Durée de l'explication de 2,2 s | ⚪ Non vérifiable |
| SURGE +22 par Vortex | ✅ Affiché |
| Pause de poussée 3,5 s | ✅ Affichée |
| Auto-bonus ×2 | ✅ Sprite visible |
| Probabilités, tirages et effets réels | ⚪ Non vérifiables |
| Surtension ×1,75 pendant 4 s | ✅ Affichée |
| Calcul de l'intervalle et plancher 1 600 ms | ⚪ Non vérifiables |
| Filigrane et rubans danger | ✅ Confirmés |
| Slam initial et décompte animé | ⚪ Non vérifiables |
| Gel et Surcharge | 🟡 Indices visuels présents |
| Tassement et double poussée | ⚪ Non vérifiables |
| Arc électrique | ✅ Visible |
| COMBO, CRACK, VORTEX ×N | ⚪ Captures manquantes |
| Signatures des trois pouvoirs | ⚪ Captures manquantes |
| Gravité, squash, reprise et temporisations | ⚪ Non vérifiables |
| Gestes facultatifs et Panic | ⚪ Non vérifiables |

**Un texte affichant une règle ne constitue pas une preuve de son exécution.** Il faudra une séquence vidéo ou des traces d'événements pour valider le comportement réel.

---

# 9. Verdict final du directeur artistique

SURGE possède maintenant trois qualités difficiles à obtenir :

- Des pièces reconnaissables et attachantes.
- Un plateau propre qui laisse respirer l'action.
- Des pouvoirs manuels dont la disponibilité commence à être intuitive.

Mais il reste trois ruptures de qualité très visibles :

1. **Le titre vend encore l'ancien jeu.**
2. **La chaîne électrique manque de violence graphique.**
3. **Le HUD explique davantage qu'il ne met en scène.**

Ne pas ajouter de nouveaux pouvoirs au cycle suivant. Ne pas refaire les sprites. Ne pas surcharger l'arène. Ne pas compenser le manque de punch par du glow.

Le prochain cycle doit être consacré à la cohérence artistique, à la sensation tactile et à la fluidité.

| Décision de production | Verdict |
|---|---|
| Prototype jouable | ✅ |
| Identité graphique différenciante en gameplay | ✅ |
| Cohérence graphique de bout en bout | ❌ |
| Compréhension autonome des pouvoirs | 🟠 |
| Compatibilité des deux formats | ✅ Avec réserves ergonomiques |
| Performance de production | 🟠 À confirmer et optimiser |
| Prêt pour une campagne TikTok | ❌ |
| Prêt pour publication Play Store | ❌ |

## **Cycle #35 : 7,2/10 — Consolidation réussie, finition commerciale insuffisante.**

**Objectif Cycle #36 : 8,2 à 8,5/10, sans introduire une seule nouvelle mécanique métier.**
