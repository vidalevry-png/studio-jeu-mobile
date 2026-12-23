# Rapport Cycle #43 [MODE=dev] (2026-12-23 21:38)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #43 [MODE=dev] (2026-12-23 21:38)

**Statut build :** ✅ `index.html` mis à jour (`patch (20 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 95608 in / 31046 out | **Application :** `patch (20 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra, gpt-6.2-sol, gpt-6.2-astra, gpt-6.1-terra, gpt-6.1-sol, gpt-6-sol, gpt-6-luna, gpt-6-astra`)*

1. Patch ciblé `index.html`, `SlamScene` uniquement : `riseMs=90`, `hitMs=70`, `bounceMs=180`, `fallMs=70` ; conserver chrono, score, RNG, hooks, liens directs et V3.
2. Interrompre la démo dès `pointerdown`, annuler ses callbacks et transmettre ce même pointeur au glissé réel sans consommer le geste.
3. Faire suivre NEXT au doigt, crans à demi-cellule avec hystérésis de 0,08 cellule ; prévisualisation alignée sur le cran engagé, injection immédiate au lâcher.
4. Pendant résolution, autoriser la préparation du NEXT suivant sans avancer le RNG ; conserver le décalage relâché, jamais le coup ; exclure la 30e arrivée.
5. Centraliser lâcher et échéance dans une injection atomique par identifiant d’arrivée ; invalider pointeurs et callbacks obsolètes au changement d’état, à la pause et au rejeu.
6. Trajectoires courtes, impact immédiat, vibration facultative 12 ms, ×2/×3/×4 au contact, slam incliné 350 ms non bloquant ; terminer l’impulsion avant la gravité.
7. Fin : `REJOUER` même graine sans démo, `NOUVELLE GRILLE` distinct ; record local clé mode+graine, écart calculé avant sauvegarde, stockage indisponible non bloquant.
8. Tester A/B/C `?qa=1&mode=ricochet&seed=42` et variantes aux deux formats, scores A/B 30/30 et C 110/30, échéance, reprise, rejeu, troncature, console/404 et régressions V3 ; rapport factuel.

### 2. Résumé Claude (Dev)
**Temps mort principal :** les entrées étaient bloquées pendant la résolution. Le NEXT suivant se prépare maintenant pendant la cascade, et un RICOCHET sans relance passe de 510 à 410 ms.
**Précipitation et geste perdu :** un lâcher pendant la résolution garde le décalage sans tirer. Un tap immobile commencé pendant la démo ou la cascade ne tire jamais, et la démo rend la main sans restart.
**État :** patch non exécuté, aucun test lancé. Barème, RNG, réflexion, chrono de 3500 ms et réglages V3 sont inchangés.

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit DA & UX mobile · Cycle #43

**Verdict : identité graphique solide, mais stagnation visuelle et non-conformité majeure de l’interface V3.** Les pièces ont enfin une véritable personnalité de jeu mobile. En revanche, la couche événementielle et les commandes ne sont pas au niveau de la direction artistique attendue.

## 🚨 Contrôles bloquants préalables

| Contrôle | Résultat | Constat |
|---|---|---|
| `02_gameplay.png` — grille 6×8 | ✅ PASS | 6 colonnes, 8 rangées, dont la rangée danger. |
| `04_malus.png` — malus actif | ⚠️ PASS visuel partiel | Crâne encadré de rouge, compteur « 1 », marqueur rayé. État négatif apparent, mais nature et effet impossibles à identifier. |
| `05_short_390x700.png` — lisibilité | ⚠️ PARTIEL | Grille, NEXT et APPEL intégralement visibles. Texte inférieur trop petit et perturbé par la tôle. |
| Dock PURGE / FREIN / CLEAN | 🔴 **BLOQUANT** | Aucun des trois stickers n'est visible, ni en 390×844, ni en 390×700. Impossible de valider leur absence de troncature. |

**Le dock n'est pas simplement trop petit : il est absent des captures V3 fournies.** Un unique bouton jaune APPEL occupe son emplacement potentiel. Il faut vérifier quelle variante d'interface est effectivement chargée avant de poursuivre le polish.

---

## 1. Notes du cycle #43

| Critère | Note | Appréciation |
|---|---:|---|
| Identité des pièces | **8,8/10** | Excellentes silhouettes, expressivité et contraste. |
| Arène Street-Pop | **7,8/10** | Cadre industriel convaincant, centre suffisamment calme. |
| Écran titre | **7,4/10** | Impact immédiat, mais finition typographique perfectible. |
| Hiérarchie du HUD | **7/10** | Score et progression efficaces, informations secondaires faibles. |
| Feedback du geste | **5,8/10** | Sélection visible, chaîne trop timide. |
| Punch des événements | **4,5/10** | Aucun grand impact comic démontré. |
| Dock et commandes V3 | **2/10** | Interface attendue non démontrée. |
| Adaptation 390×700 | **6,3/10** | Aucun débordement visible, mais réduction générale pénalisante. |

### Note visuelle globale : **7,1/10**

### Compréhension Bonus & Malus sans tuto : **3/10**

**Statut : propre, identifiable, mais pas prêt Play Store / TikTok.**

Le joueur comprend immédiatement qu'il doit manipuler des pièces colorées. Il ne comprend pas immédiatement les pouvoirs qu'il possède, les menaces qui pèsent sur lui, ni comment les contrer.

C'est désormais le principal plafond qualitatif du jeu.

---

## 2. Verdict Avant / Après

### Gameplay précédent vs gameplay actuel

**Les deux captures apparaissent visuellement identiques.**

Même score, même grille, mêmes pièces, mêmes verrous, même NEXT, même minuterie et même bouton APPEL.

| Élément | Évolution constatée |
|---|---|
| Sprites | 🟰 Stable |
| Dimensions de grille | 🟰 Stable |
| Cadre et arrière-plan | 🟰 Stable |
| HUD | 🟰 Stable |
| Verrous | 🟰 Stable |
| Commandes inférieures | 🟰 Stable |
| Lisibilité des pouvoirs | 🟰 Aucun progrès observable |
| Finition Street-Pop | 🟰 Aucun progrès observable |

### Points positifs du cycle

- Conservation de la qualité des sprites.
- Pas de retour aux formes géométriques abstraites.
- Présence d'un feedback de glissé sur la capture dédiée.
- Présence d'un marqueur de malus sur la capture dédiée.
- Conservation de l'intégralité de l'interface visible en viewport court.

Ces deux dernières captures documentent des états supplémentaires, **pas nécessairement des améliorations introduites au cycle #43**.

### Régressions

Aucune régression graphique démontrable entre les deux captures comparables.

En revanche, la non-conformité au cahier des charges V3 reste majeure : dock, lisibilité événementielle et identification des pouvoirs.

**Verdict du cycle : stagnation visuelle.** Si des modifications graphiques étaient attendues sur le gameplay principal, vérifier en priorité qu'elles sont réellement exécutées par la build capturée.

---

## 3. Audit Street-Pop / Cel-Shading

### A. Pièces — La vraie réussite du projet

| Pièce | Note | Diagnostic DA |
|---|---:|---|
| C1 — Crâne en flammes | 9/10 | Excellent caractère, silhouette agressive, flammes immédiatement reconnaissables. |
| C2 — Éclair | 8,3/10 | Très lisible, contraste cyan/bleu réussi. Un peu moins incarné que les autres. |
| C3 — Étoile narquoise | 9,2/10 | Meilleure pièce du jeu. Expression mémorable et excellente lecture périphérique. |
| C4 — Couronne-œil | 8,5/10 | Bonne personnalité, visible dans le NEXT du malus. Teinte tirant davantage vers le magenta que le violet de référence. |

Les quatre silhouettes fonctionnent indépendamment de leur couleur. C'est essentiel pour un puzzle mobile rapide.

Les contours noirs et les ombres dures vendent correctement l'effet sticker. Je ne recommande **aucune refonte générale des pièces**.

Attention néanmoins aux détails internes très fins du crâne, qui commencent à se confondre lorsque le sprite est réduit dans NEXT ou enfermé dans une cage.

**Décision DA : verrouiller ce langage graphique et concentrer les ressources sur les interactions.**

### B. Arène — Bonne structure, personnalité périphérique

**Ce qui fonctionne :**

- Tôle rivetée et bandes industrielles jaunes/noires.
- Tags roses et verts en périphérie.
- Centre ardoise suffisamment neutre.
- Pièces saturées qui dominent correctement le décor.
- Absence de halo permanent apparent sur les pièces.

**Ce qui manque :**

- La grille conserve une esthétique de matrice sombre assez générique.
- Les cellules vides arrondies rappellent encore légèrement un dashboard.
- La zone danger ressemble davantage à une limite technique qu'à une menace physique.
- La typographie secondaire est trop conventionnelle pour cette identité.

Je garderais le centre calme. En revanche, la ligne danger pourrait recevoir quelques ruptures en dents de scie, deux petits impacts imprimés et une réaction brève à l'approche d'une pièce.

Pas de glow permanent. Pas de nouvelle barre supplémentaire.

### C. Écran titre — Bon logo, transition artistique incomplète

Le logo **SURGE** jaune acide avec décalage rose fonctionne immédiatement. Il est suffisamment massif pour devenir un élément de communication identifiable.

Les trois accès A / B / C sont clairs et confortables.

Mais :

- Les trois boutons sont essentiellement des rectangles jaunes identiques.
- Le fond à points reste très sage.
- Le démonstrateur central paraît suspendu dans le vide sur cette capture.
- Le point blanc n'explique pas à lui seul le geste.
- Le lien V3 gris ressemble presque à une mention secondaire désactivée.

Il existe aussi un risque de confusion entre la promesse « Glisse NEXT, lâche : SLAM ! » et la logique de tracé/Vortex de V3.

La séparation des modes doit être plus explicite visuellement, sans transformer l'accueil en fiche technique.

**Périmètre :** audit du titre uniquement pour cette partie. Les captures GameScene concernent V3 ; aucune conclusion sur le rendu, les mécaniques ou les performances de SLAM.

### D. Gameplay en action — Il manque l'électricité

Sur la capture du glissé :

- Un cadre blanc identifie correctement le crâne sélectionné.
- Un petit éclair rose matérialise le déplacement.
- Le point d'arrivée est visible.

Mais l'effet est trop fin, trop pâle et trop discret.

Le trait semble davantage être un indicateur de débogage stylisé qu'une décharge électrique puissante. Sur un écran mobile tenu à distance normale, il risque de disparaître derrière le pouce.

**Direction recommandée :**

- Sous-trait encre de 6–7 px.
- Trait électrique saturé de 3–4 px.
- Cœur blanc de 1–2 px.
- Angles francs en zigzag.
- Petit impact étoilé au dernier contact.
- Multiplicateur local au voisinage de la dernière pièce, hors de l'occlusion du doigt.

Ces dimensions sont des cibles en coordonnées logiques 390×844, à adapter au facteur d'affichage.

Le joueur doit voir une chaîne qui gagne en puissance, pas simplement un curseur qui se déplace.

### E. Malus — Signal de danger présent, compréhension absente

La capture montre bien une anomalie visuelle sur le crâne de la troisième colonne :

- Cadre rouge épais.
- Chiffre « 1 ».
- Petit motif de danger rayé.
- Différenciation par rapport aux pièces ordinaires.

Mais que signifie ce « 1 » ?

- Une seconde restante ?
- Une injection avant déclenchement ?
- Une charge à détruire ?
- Un niveau de surcharge ?
- Une pièce à libérer ?

La capture ne permet pas de répondre.

| Question du joueur | Réponse visuelle actuelle |
|---|---|
| Quelque chose est-il dangereux ? | Oui |
| Quelle pièce est concernée ? | Oui |
| Quel est le malus ? | Non |
| Que va-t-il provoquer ? | Non |
| Quand va-t-il se déclencher ? | Ambigu |
| Comment le neutraliser ? | Non |

Même problème avec les cages : le cadenas est compréhensible, mais les deux points cyan et le point orange ne donnent pas une information suffisamment explicite sur les charges ou les états.

Il faut distinguer graphiquement trois familles :

- **Verrou :** métal, cadenas, charges visibles.
- **Malus :** rouge, pictogramme de menace, décompte contextualisé.
- **Bonus :** sticker distinctif, pictogramme positif, durée ou effet.

Actuellement, le joueur doit déduire les règles à partir de décorations.

### F. Dock stickers — Non conforme

Le bouton APPEL est grand, accessible, contrasté et impossible à rater.

Mais il monopolise la zone de commande et concentre plusieurs notions :

> APPEL  
> NEXT monte · Vortex avec l'or = ×2

Puis une deuxième explication apparaît sous le bouton :

> VORTEX = boucle autour d'au moins une pièce

On retombe précisément dans le travers du **bandeau fiche technique**.

La charte attend trois objets manipulables :

| Pouvoir V3 | Traitement attendu |
|---|---|
| PURGE | Crâne enflammé, sticker rouge, stock `/3`. |
| FREIN | Chronomètre givré avec pause, sticker bleu, stock `/3`. Aucun aimant. |
| CLEAN | Bombe de peinture, sticker distinctif, stock `/2`, disponible selon le secteur. |

Aucun n'est visible.

Même si les pouvoirs sont indisponibles dans un état donné, leur existence et leurs conditions d'accès doivent pouvoir être comprises. Il faut notamment contrôler une capture de secteur avancé avec stocks disponibles.

**Ne pas ajouter les trois pouvoirs par-dessus le bouton actuel sans revoir la composition.** Cela produirait immédiatement une interface surchargée.

---

## 4. Ergonomie pouce et viewport court

### Comparaison dimensionnelle

| Mesure | 390×844 | 390×700 |
|---|---:|---:|
| Largeur effective du canvas | 390 px | 323 px |
| Hauteur effective | 844 px | 700 px |
| Facteur d'affichage | 100 % | 82,9 % |
| Largeur approximative d'une cellule | 62 px | 51 px |
| Hauteur approximative du bouton APPEL | 85 px | 70 px |
| Marges latérales externes | 0 px | ≈ 33,5 px par côté |
| Troncature du canvas | Non | Non visible |

### Le problème du 390×700

Le jeu reste entièrement visible, ce qui est positif.

Mais la télémétrie montre une réduction proportionnelle de tout le canvas, plutôt qu'une véritable recomposition pour écran court.

**Environ 17,2 % de la largeur disponible est inutilisée.**

Conséquences :

- Les pièces restent jouables.
- Les cellules d'environ 51 px conservent une taille raisonnable.
- Le bouton APPEL reste confortable.
- BEST, GRILLE, NEXT et la minuterie deviennent petits.
- Les détails des verrous perdent en lisibilité.
- La phrase VORTEX inférieure devient particulièrement fragile.

Cette dernière est déjà superposée visuellement à la tôle et aux rivets en 390×844. La réduction amplifie le problème.

### Ergonomie à une main

| Zone | Évaluation |
|---|---|
| Partie basse de la grille | 🟢 Bonne |
| Milieu de grille | 🟢 Bonne |
| Rangées les plus hautes | 🟠 Extension importante du pouce |
| NEXT | 🟢 Accessible |
| APPEL | 🟢 Très confortable |
| Pouvoirs V3 | 🔴 Non évaluables |
| Feedback sous le doigt | 🟠 Trop discret |

**Cible :** zones tactiles d'au moins 48 px affichés pour les commandes essentielles, informations secondaires d'environ 12–14 px affichés et marge de sécurité basse indépendante du décor.

---

## 5. Top 3 correctifs prioritaires

### 🔴 P0 — Rétablir l'interface de pouvoirs V3 et sécuriser le layout court

**Impact : critique — principalement CODE JS**

Avant toute nouvelle amélioration graphique, identifier pourquoi `GameScene` affiche APPEL à la place du dock attendu.

À vérifier dans le code :

1. Branche de rendu réellement exécutée en V3.
2. Construction et visibilité des trois pouvoirs.
3. Conditions de secteur, de disponibilité et de stock.
4. Profondeur d'affichage et éventuels masques.
5. Comportement spécifique des modes `?qa=1` et `?qa=malus`.
6. Cohérence entre configuration injectée et interface réellement instanciée.

Composition cible indicative :

```text
┌───────────────────────────────┐
│ SCORE             RUN 24/30   │
├───────────────────────────────┤
│                               │
│         GRILLE 6 × 8          │
│                               │
├───────────────────────────────┤
│ NEXT                    3,6 s │
│   ♛    ⚡    ★    🔒   ♛   ♛   │
├───────────────────────────────┤
│ [PURGE]   [FREIN]   [CLEAN]   │
│   2/3       1/3       1/2     │
└───────────────────────────────┘
```

Les symboles représentent ici uniquement les emplacements des sprites définitifs. Si APPEL reste nécessaire mécaniquement en V3, lui réserver une commande distincte et compacte.

**Répartition technique :**

| `game_config.json` | Code JS |
|---|---|
| Paramètres de stock et disponibilité déjà pris en charge | Construction du dock |
| Dimensions et espacements si exposés | Recomposition responsive |
| Références des assets si configurables | Hitboxes et événements tactiles |
| Seuils de déblocage existants | Réservation de la zone basse et safe area |

**Critère de validation :** trois pouvoirs visibles dans un scénario QA approprié, stocks lisibles, aucune collision avec NEXT, aucune troncature à 390×700.

Ne pas modifier les règles V3 pour résoudre un problème d'affichage. Ne rien injecter de ce dock dans SLAM.

---

### 🟠 P1 — Donner un langage visuel immédiatement compréhensible aux événements

**Impact : très élevé — CODE JS + assets + JSON de paramétrage**

Chaque événement doit avoir trois phases graphiques.

#### Phase 1 — Impact comic

Pendant **350 à 450 ms** :

- Grand sticker incliné.
- Contour encre épais.
- Ombre dure décalée.
- Pictogramme lisible.
- Deux ou trois mots au maximum.
- Quelques impacts secondaires.

Exemples :

```text
  DOUBLE !
    ×2 · 6 s

  VOLT !
     5 s

  SHOCK !
   +1 LIGNE
```

#### Phase 2 — Repli compact

Le sticker rejoint une position non gênante avec son pictogramme et son décompte, sans masquer les pièces jouables.

#### Phase 3 — Résolution

Impact court directement sur les cellules affectées, puis disparition.

Pour les malus, contextualiser le compteur selon sa véritable unité logique : secondes, injections ou charges. Ne jamais afficher un chiffre isolé dont le sens dépend d'un tutoriel.

| Élément | Intervention |
|---|---|
| Durées DOUBLE 6 s, VOLT 5 s, SURGE 3,5 s | JSON existant, si exposé |
| Durée du slam visuel 350–450 ms | JSON si le moteur la consomme |
| Animation et repli | JS |
| Synchronisation avec l'état logique | JS |
| Pictogrammes et contours | Assets |
| Affichage contextualisé du compteur | JS |

**Critère de validation :** sur une capture isolée de l'état persistant, un joueur doit pouvoir identifier la menace ou le bonus ainsi que le temps ou la quantité restante.

---

### 🟠 P2 — Transformer le glissé en véritable signature électrique

**Impact : élevé — principalement CODE JS**

Le glissé doit devenir l'élément reconnaissable dans une vidéo TikTok de trois secondes.

| Paramètre visuel | Cible proposée |
|---|---|
| Contour du tracé | 6–7 px encre |
| Cœur coloré | 3–4 px |
| Filet lumineux | 1–2 px blanc |
| Impact de contact | 80–120 ms |
| Agrandissement de contact | ×1,08 à ×1,12 |
| Multiplicateur | Proche du dernier contact |
| Disparition du tracé | 100–150 ms |
| Glow permanent | Aucun |

Le contour blanc arrondi de sélection actuel devrait devenir un impact découpé, plus cohérent avec les stickers et les silhouettes des pièces.

**Technique :**

- Réutiliser les objets graphiques et les particules.
- Ne pas recréer les tracés complets inutilement à chaque frame.
- Limiter les effets aux pièces réellement concernées.
- Synchroniser le multiplicateur avec la mécanique réelle.
- Ne modifier ni le barème ni les conditions de résolution.

Le JSON peut porter les épaisseurs, couleurs et durées **si les clés correspondantes sont déjà implémentées**. La géométrie du zigzag, les contacts, l'animation et le recyclage des effets relèvent du JS.

---

## 6. Alertes runtime

| Indicateur | Valeur | Diagnostic |
|---|---|---|
| `capture_ok` | `true` | ✅ Acquisition réussie |
| `error_count` | `0` | ✅ Aucune erreur JS remontée |
| Console | Aucune erreur détectée | ✅ Conforme aux informations fournies |
| `has_surge_config` | `true` | ✅ Configuration présente |
| Version | `v3.0-streetpop` | ✅ Version attendue |
| `render_mode` | `sprites` | ✅ Pipeline attendu |
| Scène principale | `GameScene` | ✅ |
| Scène malus | `GameScene` | ✅ |
| Canvas standard | 390×844 | ✅ |
| Canvas court | 323×700 | 🟠 Réduction globale |
| Bord inférieur court | 700/700 | ✅ Aucun dépassement indiqué |
| FPS estimés | **53** | 🟠 Marge de performance insuffisante pour ajouter des effets sans profilage |

### Performance : 53 FPS

À titre théorique :

- Budget à 60 FPS : **16,67 ms/frame**.
- Temps moyen correspondant à 53 FPS : **18,87 ms/frame**.
- Écart : **2,20 ms/frame**.
- Fréquence inférieure de **11,7 %** à la cible de 60 FPS.

Ce n'est pas catastrophique, mais ce n'est pas une marge confortable pour enrichir les événements.

Avant d'ajouter les impacts comic, profiler :

- Les allocations pendant le glissé.
- Les reconstructions de textures et de textes.
- Les objets graphiques recréés à chaque frame.
- Les effets sur les pièces inactives.
- Les éventuels filtres ou postFX permanents.
- Les pics de charge pendant destruction et Vortex.

Aucune cause précise de ralentissement ne peut être déduite du seul chiffre de 53 FPS.

### Alerte de cohérence configuration / rendu

Le fait que `has_surge_config=true` et `render_mode=sprites` est encourageant, mais ne prouve pas que toutes les branches de configuration sont consommées.

**La présence de la configuration n'est pas une preuve de conformité fonctionnelle de V3.**

L'absence du dock justifie de contrôler cette chaîne avant toute modification du JSON.

Conserver l'injection V3 existante sur `main`. Ne pas remplacer la configuration complète sur la base d'un préfixe reconstitué.

Aucun 404 n'est signalé dans les éléments fournis, mais une vérification exhaustive des requêtes réseau nécessiterait le journal réseau.

---

## 7. Conditions de passage au cycle #44

| Critère de sortie | État #43 |
|---|---|
| Grille 6×8 intégrale | ✅ |
| Quatre sprites iconiques reconnaissables | ✅ |
| Arène Street-Pop cohérente | ✅ |
| Absence de glow permanent apparent | ✅ Visuellement |
| Chaîne électrique spectaculaire | ❌ |
| Malus identifiable sans tutoriel | ❌ |
| Bonus identifiable et décompté | ❌ Non démontré |
| Dock PURGE / FREIN / CLEAN | ❌ Non visible |
| Dock intégral en 390×700 | ❌ Non validable |
| Texte inférieur confortable | ❌ |
| Zéro erreur console rapportée | ✅ |
| 60 FPS estimés | ❌ |
| Respect complet des règles V3 | Non vérifiable sur captures |

Pour le prochain audit, les captures les plus utiles seront :

1. V3 avec les trois pouvoirs disponibles et des stocks différents.
2. Même état en 390×700.
3. Malus au moment du slam comic.
4. Même malus après repli du sticker.
5. Chaîne de quatre pièces ou plus avec multiplicateur visible.
6. Vortex en résolution.
7. BONUS DOUBLE ou VOLT actif avec durée restante.

Les règles de score, de recharge, de progression sectorielle, les durées réelles, la simultanéité des résolutions et les comportements de revanche nécessitent des validations fonctionnelles séparées. Aucun patch ni test runtime supplémentaire n'a été effectué dans cet audit.

---

## Verdict final

**SURGE possède désormais les pièces d'un jeu à 9/10 dans une interface de gameplay qui reste autour de 6/10.**

Le crâne et l'étoile pourraient déjà figurer sur une publicité mobile. Le tracé électrique, les malus et les commandes ne le pourraient pas encore.

La priorité du cycle #44 n'est pas de rendre le jeu plus décoré. C'est de rendre ses pouvoirs **visibles, compréhensibles et jubilatoires à utiliser**.

| | Cycle #43 | Cible après correctifs |
|---|---:|---:|
| Qualité visuelle | **7,1/10** | **8,5+/10** |
| Compréhension Bonus & Malus | **3/10** | **8+/10** |
| Décision publication | 🔴 **NO-GO** | À revalider |

**Ordre impératif : dock V3 → compréhension événementielle → punch du geste → optimisation.** Ne pas diluer le prochain cycle dans une nouvelle refonte des sprites ou du fond.
