# Rapport Cycle #42 [MODE=dev] (2026-12-23 20:55)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #42 [MODE=dev] (2026-12-23 20:55)

**Statut build :** ✅ `index.html` mis à jour (`patch (24 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 92353 in / 38388 out | **Application :** `patch (24 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra, gpt-6.2-sol, gpt-6.2-astra, gpt-6.1-terra, gpt-6.1-sol, gpt-6-sol, gpt-6-luna, gpt-6-astra`)*

1. Patch ciblé `index.html` : mutualiser `SlamScene`, accueil A/B/C équivalent, routes `classic`, `horizon`, `ricochet` ; préserver `slam` historique, `v3`, Phaser, sprites, injection, docs et hooks QA.
2. Partager terrain et séquence immuable de 30 arrivées ; restaurer graine, index, score et orientation au rejeu ou changement de variante, sans modifier le générateur historique.
3. A/B/C uniquement : chrono commun 3 500 ms après démo, sans reset au glissé ; verrou atomique par arrivée, échéance prioritaire sur lâcher tardif, suspension complète pendant résolution.
4. A témoin inchangé ; B ajoute NEXT+1 passif non rotatif jusqu’à l’avant-dernière arrivée ; C affiche les chevrons alternés avant contact sans aperçu HORIZON.
5. C : après première destruction, snapshot des trous, transferts simultanés d’un voisin source survivant, bords fermés, capacité après départs, priorité basse ; animer décalage puis chute.
6. Mutualiser les vagues par identités réellement déplacées, impulsion C unique, cascades verticales ×4 maximum, excédents conservés jusqu’au contrôle final, victoire à 30 sans arrivée supplémentaire.
7. Démo interactive passable 3 s hors RNG et score : fantôme sur NEXT, cran droit, lâcher, impact ; C utilise `BRRVBR / RBVRBB` +1, rebond gauche validé théoriquement à 90 points.
8. Tester explicitement `?qa=1&mode=classic`, `horizon` et `ricochet` dans `SlamScene` aux deux formats : sélecteur, HUD, gestes, références, bords, dépassement, fin, rejeu, console/404 et FPS ; rapport court exécuté/restant.

### 2. Résumé Claude (Dev)
Patch ciblé : `SlamScene` sert A/B/C et `?mode=slam` / `?mode=v3` restent inchangés. Les liens A/B/C partagent la grille #37 par défaut (`?seed=` ou « Nouvelle grille » la change). La démo est jouée une fois par mode et par session, jamais en QA.
Vérifié à la main, sans exécution : `qa=1` donne 0 cran = 30/30/110 (A/B/C) et +3 à droite = 30 partout ; démo C = 90 ; `qa=malus` +1 à droite = 60 en A et C.
Restant, aucun test navigateur exécuté : 390×700 et 390×844, sélecteur, HUD, gestes, échéance pendant le glissé, bords, dépassement, fin, rejeu, console/404, FPS (`__SURGE_SCENE__` vaut `SlamSce

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit DA & UX Mobile · Cycle #42

**Verdict : NO-GO pour la publication.** L’identité graphique des pièces est solide, mais le gameplay capturé ne correspond manifestement pas à l’expérience SLAM annoncée par l’écran titre. C’est le problème majeur de ce cycle, avant même les finitions artistiques.

---

## 0. Contrôle préalable — Validité des captures

| Capture | Vérification | Verdict |
|---|---|---|
| `02_gameplay.png` | Grille de 6 colonnes × 8 rangées, dont une rangée danger | ✅ Conforme |
| `04_malus.png` | Crâne encadré en rouge, compteur « 1 », marquage de danger à RUN 24/30 | ✅ État visuel présent |
| `05_short_390x700.png` | Grille entière, NEXT, bouton APPEL et pied d'écran visibles | ✅ Sans troncature apparente |
| Dock PURGE / FREIN / CLEAN | Aucun des trois stickers visible, aux deux formats | 🔴 **BLOQUANT** |
| Gameplay Cycle #42 | `GameScene` capturée au lieu de `SlamScene` attendue | 🔴 **BLOQUANT QA** |

### 🚨 Alerte majeure : incohérence entre le titre et le gameplay

L'écran titre présente bien les trois nouvelles variantes :

- A · CLASSIQUE
- B · HORIZON
- C · RICOCHET

Mais les captures gameplay montrent toujours :

- Le bouton **APPEL**.
- La mécanique **VORTEX**.
- Le tracé de connexion entre pièces.
- La grille #37.
- La scène `GameScene` dans la télémétrie.

Le lien « JOUER V3 · TRACÉ ET VORTEX » en bas du titre renforce l'hypothèse que les paramètres QA ouvrent encore l'ancien gameplay.

**On a vraisemblablement photographié le mauvais mode de jeu.** Cela ne prouve pas que SLAM est cassé ou absent du build, mais interdit de valider son implémentation sur ce cycle.

---

## 1. Notes du cycle

| Critère | Note | Appréciation |
|---|---:|---|
| Direction artistique des pièces | **8,5/10** | Identité forte, silhouettes immédiatement reconnaissables |
| Arène et environnement | **7,7/10** | Bonne ambiance industrielle, centre maîtrisé |
| Écran titre | **7,2/10** | Impact immédiat, mais sélection des modes trop générique |
| HUD et hiérarchie | **6,5/10** | Lisible, encore trop fonctionnel |
| Feedback d'interaction | **5,8/10** | Tracé faible et sélection trop discrète |
| Ergonomie mobile | **6,7/10** | Grosses cibles, espace inférieur mal exploité |
| Adaptation 390×700 | **7,0/10** | Tout rentre, mais au prix d'une réduction globale |
| Compréhension des bonus | **4,0/10** | Effets et conditions trop abstraits |
| Compréhension des malus | **5,0/10** | Danger identifiable, conséquence incompréhensible |

### Note visuelle globale : **7,0/10**

### Compréhension Bonus & Malus sans tuto : **4,5/10**

**Positionnement : propre, identifiable, mais pas prêt Play Store / TikTok.**

Ces notes portent exclusivement sur les écrans effectivement fournis. Les trois variantes SLAM restent non notées faute de captures correspondantes.

---

## 2. Verdict Avant / Après — Cycle #41 → #42

### 🟢 Progrès visibles

L'écran titre actuel pose une direction intéressante :

- Logo SURGE jaune acide et ombre rose décalée très efficace.
- Bonne cohérence entre l'identité du logo et les sprites.
- Démonstration visuelle du principe des rangées.
- Trois variantes accessibles directement.
- Records individualisés par mode.
- Promesse de gameplay plus immédiate que le vocabulaire APPEL/VORTEX.

Le concept « Glisse NEXT, lâche : SLAM ! » est beaucoup plus vendeur.

### 🟠 Stagnation visuelle du gameplay

Les captures gameplay précédente et actuelle sont **visuellement indiscernables**.

| Élément | Cycle précédent | Cycle actuel |
|---|---|---|
| Score | 1500 | 1500 |
| Progression | 0/30 | 0/30 |
| Grille | #37 | #37 |
| Disposition des pièces | Identique | Identique |
| Verrous | Identiques | Identiques |
| NEXT | Identique | Identique |
| Chronomètre | 5,4 s | 5,4 s |
| Bouton inférieur | APPEL | APPEL |
| Pied d'écran | VORTEX | VORTEX |

**Gain visuel démontré sur le gameplay : 0.**

Ce n'est pas nécessairement une stagnation du développement. C'est une stagnation de ce que les captures permettent de constater.

### 🔴 Régression de cohérence documentaire

Le cycle introduit désormais deux promesses contradictoires :

> **Titre :** glisser une rangée puis lâcher pour injecter.  
> **Gameplay capturé :** tracer entre des pièces et utiliser APPEL.

Impossible de juger honnêtement l'expérience complète tant que cette divergence subsiste.

---

## 3. Audit Street-Pop / Cel-Shading

### 3.1 Les pièces — Le meilleur élément du jeu

**8,5/10 — À préserver absolument.**

| Pièce | Diagnostic DA |
|---|---|
| 🔥 Crâne en flammes | Excellente personnalité. Silhouette agressive, flammes dynamiques, contraste os/encre réussi. |
| ⚡ Éclair | Lecture instantanée. Le cyan interne renforce efficacement le volume. |
| ⭐ Étoile narquoise | La plus expressive. Très bonne mascotte potentielle pour l'icône du jeu. |
| 👁️ Couronne-œil | Silhouette originale et reconnaissable, visible dans le NEXT de la capture malus. |

Points forts :

- Contours noirs francs.
- Aplats saturés.
- Ombres dures.
- Expressions immédiatement identifiables.
- Différenciation par silhouette, pas uniquement par couleur.
- Aucun retour aux symboles géométriques abstraits.
- Aucun halo permanent envahissant visible.

**Ne pas redessiner les sprites.** Le problème actuel n'est pas leur qualité.

Petite réserve : les détails internes des cadenas métalliques deviennent très fins au format court. Leur complexité concurrence celle de la pièce emprisonnée.

### 3.2 Arène — Bonne base, encore trop sage

**7,7/10**

La tôle rivetée, les bandes de chantier, les projections roses et vertes fonctionnent. Le centre sombre laisse respirer les sprites.

En revanche :

- Le plateau conserve un aspect de matrice de rectangles arrondis assez standard.
- La zone danger ressemble davantage à une ligne d'interface qu'à une menace.
- Les bandes métalliques sont essentiellement concentrées en haut et en bas.
- La typographie secondaire manque de caractère graffiti.

La zone danger est particulièrement perfectible : sur quatre rangées vides, elle attire déjà beaucoup l'œil alors qu'aucune menace immédiate n'est présente.

**Recommandation :** conserver une ligne calme au repos, puis introduire hachures, petites vibrations et accents rouges uniquement à l'approche du débordement.

Pas de glow permanent. Pas de surcharge décorative derrière les pièces.

### 3.3 Écran titre — Bon logo, boutons trop administratifs

**7,2/10**

Le logo est convaincant. Les trois énormes rectangles vert fluo identiques le sont moins.

Ils donnent une impression de menu de sélection fonctionnel plutôt que de trois expériences ayant chacune leur personnalité.

Je conserverais le fond, le logo et les dimensions générales, mais introduirais une signature graphique par variante :

| Mode | Signature recommandée |
|---|---|
| CLASSIQUE | Sticker impact vertical, jaune acide |
| HORIZON | Double rangée décalée, accent cyan |
| RICOCHET | Chevrons latéraux, accent rose |

Avec des contours encre, une ombre dure décalée et une légère asymétrie de découpe.

Autre point : le texte « 3 identiques côte à côte explosent » peut faire croire qu'un alignement horizontal est obligatoire. Or le design prévoit des composantes orthogonales.

Préférer :

**« 3 identiques qui se touchent explosent ! »**

La démonstration fantôme devrait ensuite montrer clairement qu'un groupe en L est également valide.

### 3.4 Feedback d'action — Manque de punch

**5,8/10**

Sur la quatrième capture :

- Une seule pièce est entourée d'un cadre blanc arrondi.
- Le tracé est extrêmement fin.
- Le zigzag rouge manque de contraste.
- La destination du geste n'est pas immédiatement évidente.
- Aucun groupe éliminable n'est clairement mis en évidence.

Le geste ne paraît pas aussi puissant que le promet le mot SURGE.

Le cadre blanc fait davantage penser à un focus de navigation qu'à une sélection explosive de jeu arcade.

Pour le gameplay SLAM, je veux voir :

- Une réaction mécanique nette à chaque cran.
- Une rangée NEXT qui suit précisément le doigt.
- Un détourage blanc cassé des seuls groupes réellement éliminables au premier impact.
- Une injection brutale au lâcher.
- Un impact comic incliné pendant **350 à 450 ms**.
- Une séparation visuelle nette entre impulsion latérale et gravité en RICOCHET.

Les animations d'impact, leurs durées et les cascades ne sont pas vérifiables sur les captures fournies.

### 3.5 Bonus et malus — Trop de codes à deviner

**4,5/10**

La capture malus contient bien un signal de danger. Le joueur repère rapidement le crâne encadré en rouge.

Mais il ne peut pas répondre aux questions suivantes :

- Que va faire ce crâne ?
- Le chiffre « 1 » représente-t-il une seconde, un tour ou une résistance ?
- Faut-il l'éliminer ou l'éviter ?
- Que signifie le petit marquage jaune et rouge ?
- Quelle différence entre le cadenas bleu et le cadre métallique orange ?

Le problème est moins la visibilité que la **signification**.

Le petit carré hachuré sur le crâne est particulièrement confus : il masque une partie du sprite sans expliquer la menace.

#### Direction recommandée

Une grammaire commune à tous les événements :

1. **Apparition :** gros sticker comic illustrant l'effet.
2. **Confirmation :** mot très court, par exemple « BLOQUÉ ! » si c'est effectivement l'effet appliqué.
3. **Persistance :** pictogramme distinct et compteur lisible.
4. **Expiration :** rupture graphique ou éclatement du sticker.

Le compteur doit être posé sur une pastille encre opaque, et non directement sur les flammes rouges.

Pour le dock attendu :

- **PURGE :** crâne-flamme, silhouette explosive.
- **FREIN :** chronomètre givré avec symbole pause, jamais un aimant.
- **CLEAN :** bombe de peinture avec projection.

Aucun de ces trois éléments n'est actuellement auditable sur les images.

---

## 4. Ergonomie pouce et viewport 390×700

### Format 390×844

Le bouton APPEL est très accessible, mais **beaucoup trop dominant**.

Il occupe environ 90 px de hauteur et devient l'élément le plus visible de tout l'écran, devant les pièces, le score et NEXT.

C'est une hiérarchie problématique pour un gameplay dont l'interaction principale devrait être le glissement de NEXT.

Le pied d'écran explicatif VORTEX est également mal placé : texte gris clair sur une bande métallique détaillée, avec un contraste irrégulier.

C'est précisément le type de **bandeau fiche technique** qu'il faut supprimer.

### Format 390×700

La télémétrie confirme :

```text
Viewport : 390 × 700
Canvas   : 323 × 700
Bas      : 700 / 700
```

Le moteur réduit apparemment l'ensemble du jeu en conservant le ratio du format long.

Conséquences :

- Largeur exploitée : **82,8 %**.
- Largeur inutilisée : **67 px**.
- Marges latérales : environ **33,5 px de chaque côté**.
- Réduction générale des éléments : environ **17 %**.

| Élément | Résultat |
|---|---|
| Score et RUN | ✅ Lisibles |
| Grille complète | ✅ |
| Pièces | ✅ |
| NEXT | ✅ |
| APPEL | ✅ |
| Texte inférieur | 🟠 Petit et parasité |
| Dock stickers attendu | ❌ Absent |
| Exploitation de la largeur | 🟠 Insuffisante |

La grille conserve des cellules d'environ 51 px, ce qui reste confortable. En revanche, les textes secondaires proches de 10–11 px deviennent limites.

**Conclusion : le jeu tient dans l'écran, mais ce n'est pas encore un véritable layout mobile adaptatif.**

Sur un écran court, je préfère économiser de la hauteur sur le HUD, les espacements et les éléments secondaires plutôt que réduire uniformément toute l'expérience.

---

## 5. Conformité au System Design attendu

| Fonctionnalité | Statut Cycle #42 |
|---|---|
| Sélection A/B/C | ✅ Visible au titre |
| Grille 6×8 | ✅ Visible |
| Glissement circulaire de NEXT | ⚪ Non démontré |
| Injection immédiate au lâcher | ⚪ Non démontrée |
| Prévisualisation exclusive des groupes | ⚪ Non démontrée |
| CLASSIQUE sans information supplémentaire | ⚪ Non testé |
| HORIZON avec NEXT+1 | ⚪ Non capturé |
| Disparition NEXT+1 à la 30e arrivée | ⚪ Non testée |
| RICOCHET avec chevrons alternés | ⚪ Non capturé |
| Impulsion puis gravité séparées | ⚪ Non vérifiables |
| Vagues et multiplicateurs | ⚪ Non testés |
| Gestion des débordements | ⚪ Non testée |
| Victoire immédiate à 30/30 | ⚪ Non testée |
| Tutoriel fantôme 3 secondes | ⚪ Animation non vérifiable |
| Sprites Street-Pop | ✅ |
| Dock complet aux deux formats | ❌ Non visible |

Les références théoriques de score à 90 et 110 points doivent devenir des tests de non-régression exécutables. Leur présence dans le document de conception ne valide pas le moteur.

---

## 6. Top 3 des correctifs prioritaires

### 🔴 P0 — Corriger le routage QA vers `SlamScene`

**Nature : CODE JS — indispensable.**

C'est le premier chantier. Aucun réglage artistique ne doit passer devant.

Prévoir des routes QA explicites, par exemple :

```text
?qa=1&mode=classic
?qa=1&mode=horizon
?qa=1&mode=ricochet
?qa=malus&mode=classic
?qa=action&mode=ricochet
```

Ces paramètres sont des propositions, pas des routes dont l'existence est confirmée.

Ajouter à la télémétrie :

```json
{
  "scene": "SlamScene",
  "variant": "C",
  "injectionIndex": 1,
  "nextPlusOneVisible": false,
  "ricochetDirection": "left",
  "previewGroupCount": 1,
  "resolutionPhase": "preview"
}
```

Le script de capture doit échouer explicitement si la scène demandée n'est pas celle effectivement ouverte.

**Critère d'acceptation :** trois captures distinctes A/B/C, sans APPEL ni VORTEX dans le gameplay SLAM, avec un état déterministe permettant une comparaison réelle.

---

### 🟠 P1 — Recomposer la zone basse en véritable dock tactile

**Nature : CODE JS + paramètres `game_config.json`.**

Supprimer, dans le parcours auquel le dock est destiné, la masse visuelle du gros bouton jaune et les explications permanentes.

Composition cible :

```text
┌──────────────────────────────┐
│ NEXT                  5,4 s  │
│  💀   ⚡   ⭐   👑   ⚡   💀  │
└──────────────────────────────┘

   [ PURGE ] [ FREIN ] [ CLEAN ]
```

Les symboles ci-dessus illustrent la composition, les assets finaux doivent rester les sprites Street-Pop.

#### Réglages proposés

| Paramètre | 390×844 | 390×700 |
|---|---:|---:|
| Hauteur du HUD | 72 px | 58 px |
| Hauteur de NEXT | 60 px | 52 px |
| Hauteur des stickers | 68 px | 56 px |
| Espacement entre stickers | 10 px | 8 px |
| Taille minimale des libellés | 13 px | 12 px |
| Cible tactile minimale | 48 px | 48 px |

**En JSON :** tailles, espacements, couleurs et seuils de layout si le moteur les expose.

**En JS :** layout adaptatif, calcul des zones tactiles, gestion des safe areas, chargement des sprites, états disponibles/épuisés et interactions.

Attention : si les bonus appartiennent exclusivement au mode V3 historique, il faut les auditer dans ce parcours séparément, sans les ajouter arbitrairement aux variantes A/B/C.

---

### 🟠 P2 — Donner une vraie grammaire comic aux impacts et malus

**Nature : JS pour les comportements, JSON pour le tuning.**

| Effet | Cible proposée |
|---|---:|
| Slam principal | 400 ms |
| Inclinaison du sticker | −7° |
| Punch de scale | 1,00 → 1,24 → 1,00 |
| Flash de confirmation | 80 ms |
| Impulsion RICOCHET | 140 ms |
| Gravité après impulsion | 180 ms |
| Épaisseur du zigzag | 3–4 px |
| Diamètre compteur malus | 18–22 px |
| Glow permanent | 0 |

Exemple de configuration **à exposer**, le schéma réel du fichier n'ayant pas été fourni :

```json
{
  "visual": {
    "useExternalSprites": true,
    "events": {
      "slamDurationMs": 400,
      "slamAngleDeg": -7,
      "slamPeakScale": 1.24,
      "impactFlashMs": 80,
      "chainStrokePx": 4,
      "permanentGlow": false
    },
    "malus": {
      "badgeDiameterPx": 22,
      "badgeTextColor": "#FFFFFF",
      "badgeBackground": "#0D0D12",
      "dangerColor": "#FF315D"
    },
    "ricochet": {
      "impulseDurationMs": 140,
      "gravityDurationMs": 180
    }
  }
}
```

Le JS doit rester responsable du séquençage réel, du ciblage des groupes et de la correspondance entre événement logique et feedback graphique.

---

## 7. Alertes runtime

| Indicateur | Valeur | Diagnostic |
|---|---|---|
| `capture_ok` | `true` | ✅ Capture techniquement réussie |
| `error_count` | `0` | ✅ Aucune erreur console remontée |
| `has_surge_config` | `true` | ✅ Configuration détectée |
| `surge_config_version` | `v3.0-streetpop` | ✅ Identifiée |
| `render_mode` | `sprites` | ✅ Conforme |
| Canvas principal | 390×844 | ✅ |
| Canvas court | 323×700 | 🟠 Réduction uniforme |
| `scene` | `GameScene` | 🔴 Mauvaise scène pour l'audit SLAM |
| `malus_scene` | `GameScene` | 🔴 Même problème |
| `fps_estimate` | 24 | 🔴 Performance à investiguer |
| Requêtes réseau / 404 | Non documentées | ⚪ Non certifiées |

### Performance : 24 FPS, ce n'est pas acceptable comme cible

À 24 FPS, une image représente environ **41,7 ms**, contre 16,7 ms à 60 FPS.

Un impact de 400 ms ne dispose alors que d'environ dix images pour communiquer toute son énergie.

Pour un puzzle arcade reposant sur le glissement, le timing et les cascades, c'est pénalisant.

Cependant, le FPS estimé pendant une capture automatisée n'est pas nécessairement représentatif d'un appareil réel. Il faut confirmer par profilage avant d'attribuer la cause au moteur.

Priorités de diagnostic :

1. Vérifier l'absence de `postFX.addGlow()` par pièce.
2. Vérifier que les sprites utilisent des textures partagées.
3. Contrôler les recréations de `Graphics` et de textes à chaque frame.
4. Mutualiser les objets de particules et les effets temporaires.
5. Mesurer les performances pendant les cascades, pas seulement au repos.
6. Séparer le coût de capture du coût de rendu réel.

**Cible de validation : 60 FPS sur appareil mobile de référence, avec un plancher stable de 30 FPS sur appareil modeste.**

L'absence d'erreurs console est une bonne nouvelle, mais elle ne suffit pas à certifier l'absence de 404 sans journal réseau.

---

## 8. Conditions de validation du Cycle #43

Pour débloquer une note supérieure à 8/10, je demande les captures suivantes :

| Capture | Preuve attendue |
|---|---|
| `01_title.png` | Trois variantes avec personnalité distincte |
| `02_classic.png` | SLAM classique, NEXT seul |
| `03_horizon.png` | NEXT+1 distinct et passif |
| `04_ricochet.png` | Chevrons avant contact |
| `05_drag.png` | Décalage de NEXT et groupes prévisualisés |
| `06_impact.png` | Slam comic avec score de vague |
| `07_impulse.png` | Impulsion horizontale avant gravité |
| `08_malus.png` | Effet identifié, compteur et conséquence compréhensibles |
| `09_short.png` | HUD complet en 390×700 |
| `10_dock.png` | PURGE/FREIN/CLEAN dans le mode concerné |

Accompagner ces captures d'une courte vidéo réelle à 60 FPS si possible, des résultats des scénarios théoriques de score et de la télémétrie par variante.

---

## Conclusion du Directeur Artistique

**SURGE possède désormais de bonnes pièces de jeu, mais pas encore une expérience visuelle entièrement cohérente.**

Le crâne, l'étoile et l'éclair ont suffisamment de personnalité pour porter une vraie identité commerciale. Il serait contre-productif de consacrer un nouveau cycle à les retravailler.

Le point faible est désormais le langage d'interaction : trop de texte explicatif, des événements insuffisamment explicites, une zone basse générique et une incohérence majeure entre le produit annoncé et le produit photographié.

| Verdict final | Note |
|---|---:|
| **Direction artistique globale** | **7,0/10** |
| **Compréhension Bonus & Malus** | **4,5/10** |
| **Évolution gameplay démontrée** | **Nulle sur les captures** |
| **Validation SLAM A/B/C** | **Bloquée** |
| **Publication Play Store / TikTok** | **NO-GO** |

**Priorité absolue du Cycle #43 : photographier le bon jeu, puis rendre chaque geste et chaque conséquence compréhensibles sans lire une fiche technique.**
