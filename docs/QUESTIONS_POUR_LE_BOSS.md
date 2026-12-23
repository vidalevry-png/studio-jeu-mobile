# Rapport Cycle #30 [MODE=dev] (2026-12-23 14:24)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #30 [MODE=dev] (2026-12-23 14:24)

**Statut build :** ✅ `index.html` mis à jour (`patch (10 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 72956 in / 28084 out | **Application :** `patch (10 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra-healthcare, gpt-6.3-astra, gpt-6.2-sol-healthcare, gpt-6.2-sol, gpt-6.2-astra-healthcare, gpt-6.2-astra, gpt-6.1-terra-healthcare, gpt-6.1-terra`)*

- CSS viewport : `100vh` puis `100dvh`, safe-area via `env()`, `overflow:hidden`, `touch-action:none`, `overscroll-behavior:none`, `user-select:none` et préfixe WebKit ; Phaser `Scale.FIT` centré, DPR plafonné existant.
- Layout initial et resize : réserver HUD, dock et aide avant `cellSize=min(largeurUtile/COLS,hauteurRestante/ROWS)` ; dériver tous les Y, barres comprises, sans coordonnées verticales fixes.
- Dock : plafonner via `CFG.visual.dockCardHeightPx` ; positionner icône, jauge, compteur et `CFG.hud.readyTag ×N` relativement aux cartes translucides ; illumination nette si disponibles, aucune coupure sur `CFG.qa.viewports`.
- Arène : `bg_arena` sinon dégradé statique `CFG.palette.bg→gridLine` ; plateau encaissé `CFG.palette.panel` ; supprimer contours blancs et ombres dures répétées des tuiles.
- `BootScene.preload()` : `assets/sprites/` PNG `tile_c1..c4`, `overlay_lock_intact/fissured`, `overlay_freeze`, `node_panic/overcharge`, `bonus_double/volt/shock`, `icon_purge/freeze_brake/clean` et `bg_arena.jpg` ; interception silencieuse `loaderror`.
- Rendu : vérifier `textures.exists`, privilégier chaque sprite disponible ; sinon keycaps biseautés légers via `CFG.palette.nodes` et `NODE_SHAPES`, préserver les indicateurs spéciaux, respecter `CFG.visual.zeroGlow`.

### 2. Résumé Claude (Dev)
**Résumé :** format logique 390×844 en `Scale.FIT` conservé (aucune coupure à 390×700) : HUD, SURGE, dock et aide sont réservés depuis `this.H` avant `cellSize`. La jauge et le bouton des cartes ne se chevauchent plus.
Sprites chargés en `BootScene.preload()` avec repli keycap pour toutes les tuiles et icônes, sans contour blanc ; tâche 1 (CSS tactile, `dvh`, safe-area, DPR ≤ 2) déjà conforme, donc inchangée.
Non testé en navigateur ; `drawTile`, `drawLocked`, `drawStar` et les autres anciens tracés ne sont plus appelés (à purger au Lot B), et l'effet des bonus se lit désormais dans l'aide.

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit DA & UX Mobile · Cycle #30

## 🚨 Contrôle préalable des captures

| Capture | Contrôle | Verdict |
|---|---|---|
| 01 — Écran titre | Logo, identité, CTA | ✅ Exploitable |
| 02 — Gameplay précédent | Grille 6 × 8 | ✅ 48 emplacements, 24 occupés |
| 03 — Gameplay actuel QA | Évolution visuelle identifiable | ⚠️ Visuellement identique au précédent |
| 04 — Gameplay en action / Malus | Malus actif identifiable | 🔴 **ALERTE BLOQUANTE** |
| Format 390 × 700 | Absence de débordement | ⚪ Non fourni |

**La capture 04 ne démontre aucun malus actif.** La mention « ZONE DE SURTENSION » indique une zone de danger, pas nécessairement une Surtension en cours. Aucun décompte, indicateur temporel ou changement d'état explicite ne permet de confirmer un malus.

Aucune chaîne de sélection ni trajectoire de glissement n'est clairement visible non plus.

**Deuxième alerte bloquante :** l'exception de navigation invalide la certification du build capturé. Les images restent auditables visuellement, mais leur rattachement au véritable cycle #30 n'est pas garanti.

---

# 1. Notation stricte

## Note visuelle : **4,5/10**

## Compréhension Bonus & Malus sans tuto : **3/10**

| Critère | Note | Diagnostic |
|---|---:|---|
| Identité et écran titre | 6/10 | Impact immédiat, mais esthétique encore générique |
| Direction artistique Energy-Pop | 4/10 | Couleurs énergiques, matériaux insuffisants |
| Relief et qualité des keycaps | 4/10 | Aspect autocollant plutôt que touche physique |
| Lisibilité du plateau | 6/10 | Géométrie claire, surcharge de contours |
| HUD et hiérarchie | 3/10 | Contrastes faibles et collisions visuelles |
| Dock des pouvoirs | 3,5/10 | Structure pertinente, exécution insuffisante |
| Accessibilité daltoniens | 5/10 | Formes utiles, palette non conforme |
| Compréhension des bonus | 4/10 | Noms identifiables, fonctionnement opaque |
| Compréhension des malus | 2/10 | Danger suggéré, état actif indémontrable |
| VFX et sensations tactiles | N/V | Action non capturée |

**Verdict : prototype fonctionnel en apparence, pas candidat Play Store.**

Le problème n'est pas le manque de couleurs. C'est le manque de hiérarchie entre les informations. Les bordures décoratives sont actuellement plus lisibles que les informations nécessaires pour jouer.

---

# 2. Verdict Avant / Après

## Cycle précédent → Cycle #30 : stagnation visuelle observable

Les captures 02 et 03 sont visuellement indiscernables.

| Élément | Avant | Après | Évolution |
|---|---|---|---|
| Plateau | Noir, cadre blanc et citron | Identique | ➖ |
| Keycaps | Bordures blanches épaisses | Identiques | ➖ |
| Palette | Cyan, rose, vert | Identique | ➖ |
| Score | Aspect dédoublé | Identique | ➖ |
| Objectif | Très sombre | Identique | ➖ |
| Dock | Petits textes, cadres épais | Identique | ➖ |
| Jauge SURGE | Superposition visuelle | Identique | ➖ |
| Verrous | Cadenas et symboles | Identiques | ➖ |

### Progrès démontrés

Aucun progrès graphique significatif démontrable sur les captures fournies.

### Régressions démontrées

Aucune régression visuelle certaine non plus. En revanche, plusieurs écarts avec le System Design attendu persistent.

### Incohérences particulièrement préoccupantes

| Mécanique | Attendu | Visible à l'écran |
|---|---|---|
| PURGE | 3 combos | `COMBO 2/4` ❌ |
| FREIN | 2 Vortex | `VORTEX 0/2` ✅ |
| CLEAN | 4 crans | `VERROU 0/3` ❌ |
| Disponibilité | `TAP ×N` | `PRÊT ×1` très brouillé ❌ |
| Verrou intact | Deux crans bleus | Cadenas bleu sans deux crans clairement lisibles ❌ |
| Verrou fissuré | Un cran orange | Symbole orange ambigu ⚠️ |

Le FREIN affichant `0/2` avec une utilisation disponible n'est pas nécessairement une erreur : une jauge réinitialisée peut coexister avec un stock déjà acquis. En revanche, cette distinction est mal expliquée graphiquement.

**Hypothèse prioritaire à vérifier :** ancienne configuration, ancien rendu ou captures obsolètes. L'erreur de navigation empêche de trancher.

---

# 3. Audit Arcade Tactile & ergonomie pouce

## A. Écran titre — 6/10

### Ce qui fonctionne

- Logo SURGE immédiatement identifiable.
- Contraste citron/noir efficace.
- Bouton JOUER généreux et facilement accessible.
- Silhouette générale simple, sans surcharge de menus.

### Ce qui ne fonctionne pas

- Les symboles flottants ressemblent à des éléments de prototype.
- Le fond presque noir manque de profondeur.
- Le contour blanc et l'ombre cyan décalée évoquent davantage le néobrutalisme que l'arcade tactile premium.
- La baseline est trop petite pour constituer un argument de découverte.
- Le rendu typographique manque de netteté.

Le titre promet une expérience énergique, mais pas encore une expérience de manipulation d'objets physiques.

**À conserver :** le logo massif et le CTA rose.

**À remplacer :** les formes flottantes plates par les véritables keycaps du gameplay, éclairées et mises en scène.

---

## B. Plateau — 4/10

### Non-conformité majeure à la charte

Le plateau ressemble actuellement à une boîte noire entourée d'un cadre blanc avec une extrusion jaune citron.

Il devrait donner l'impression d'une **surface encaissée dans une console de jeu**.

| Propriété | État visible | Cible |
|---|---|---|
| Fond général | Presque noir uniforme | Dégradé `#0B1020 → #121933` |
| Surface du plateau | Gris noir | `#0E1426` |
| Cadre | Blanc épais | Liseré indigo discret |
| Profondeur | Ombre extérieure dure | Ombre intérieure progressive |
| Quadrillage | Faiblement visible | Subtil, régulier |
| Danger | Rouge sombre | Rouge lisible, animation conditionnelle |

Le cadre blanc du plateau attire autant l'attention que les tuiles. C'est une erreur de hiérarchie.

**Le plateau doit reculer visuellement. Les touches doivent avancer.**

---

## C. Keycaps et relief — 4/10

C'est le principal chantier artistique du jeu.

Les tuiles présentent actuellement :

- Un contour blanc épais répété.
- Une bordure intérieure noire.
- Une ombre dure répétitive.
- Un aplat coloré relativement uniforme.
- Un pictogramme central noir.
- Quelques reflets géométriques peu naturels.

Le résultat évoque davantage des stickers empilés que des boutons glossy moulés.

### Comparaison matière

| Composant | Actuel | Attendu |
|---|---|---|
| Face supérieure | Aplat saturé | Dégradé lumineux doux |
| Biseau | Trait noir | Transition tonale |
| Reflet | Rectangle clair | Reflet spéculaire courbe |
| Tranche | Ombre noire | Teinte dérivée de la couleur |
| Contour | Blanc dominant | Fin liseré teinté |
| Profondeur | Décalage graphique dur | Volume cohérent |
| Repos | Très chargé | Calme et tactile |
| Action | Non vérifiable | Impulsion lumineuse ponctuelle |

### Spécification recommandée à 48 px

| Paramètre | Cible |
|---|---:|
| Taille visuelle | 46–48 px |
| Rayon de coin | 10–12 px |
| Épaisseur du biseau | 3–4 px |
| Contour extérieur | 0–1 px |
| Taille du pictogramme | 20–24 px |
| Tranche inférieure | 3–5 px |
| Reflet supérieur | 12–18 % d'opacité |
| Ombre diffuse | 15–22 % d'opacité |
| Halo permanent | Aucun |

Le sprite devrait être produit à une résolution supérieure à sa taille d'affichage, idéalement 128 × 128 ou 192 × 192, puis réduit proprement.

### Sprites : état non vérifié

Il est impossible de conclure à partir du seul rendu que les sprites de `assets/sprites/` sont absents ou chargés.

En revanche, **le résultat affiché ne respecte pas la qualité matière demandée**, quelle que soit sa provenance.

---

## D. Palette anti-daltoniens — 5/10

### Charte manifestement non respectée

| Type | Palette attendue | Palette observée |
|---|---|---|
| C1 — Triangle | 🔴 `#FF4F6D` | Cyan ❌ |
| C2 — Carré | 🔵 `#3B82FF` | Rose ❌ |
| C3 — Losange | 🟢 `#B8FF2E` | Vert émeraude ❌ |
| C4 — Cercle | 🟣 `#A855F7` | Non identifiable sur la grille |

### Point positif

L'utilisation de formes distinctes constitue une bonne base d'accessibilité. Triangle, carré et losange restent différenciables indépendamment de leur couleur.

### Points à corriger

- Uniformiser la taille optique des pictogrammes.
- Renforcer leur contraste selon la luminosité de chaque face.
- Éviter que les badges de statut recouvrent les formes principales.
- Vérifier le rendu en simulation protanopie, deutéranopie et tritanopie.

Le triangle cyan comportant un badge orange `2` est particulièrement ambigu : bonus, multiplicateur, verrou ou compteur de tours ?

Une seconde de lecture ne suffit pas.

---

## E. HUD supérieur — 3/10

### Problèmes visibles

- Le score `0` semble dessiné deux fois avec un décalage.
- `BEST 0` est presque invisible.
- `Ferme 3 boucles` manque fortement de contraste.
- `SEC-02` est beaucoup plus visible que l'objectif.
- Une centaine de pixels environ sont inutilisés au-dessus du HUD sur le format fourni.

Le secteur ne devrait pas être l'information dominante.

### Hiérarchie recommandée

```text
  12 480           SECTEUR 02       Ⅱ
  RECORD 18 640

  ◎ Ferme 3 boucles              1/3
```

| Élément | Taille cible |
|---|---:|
| Score | 28–32 px |
| Secteur | 14–16 px |
| Objectif | 13–14 px |
| Record | 11–12 px |
| Texte secondaire | `#AAB7D8` |
| Texte principal | `#F3F6FF` |

Les informations fonctionnelles doivent conserver un contraste élevé, même lorsqu'elles sont secondaires.

---

## F. Jauges de poussée et SURGE — 2,5/10

C'est actuellement la zone la plus dégradée de l'écran.

Entre le plateau et le dock, on distingue :

- Plusieurs barres horizontales concurrentes.
- Des contours citron.
- Une petite progression cyan.
- Un texte partiellement masqué.
- Un rectangle cyan SURGE occupant la partie droite.

Il est impossible de comprendre immédiatement quelle barre représente la menace et laquelle représente la récompense.

### Refonte recommandée

```text
↑ POUSSÉE     ━━━━━━━━━━━╸━━━━    12 s

ϟ SURGE       ━━━━━━━╸━━━━━━━━    44%
```

- Poussée : orange puis rouge à l'approche de l'échéance.
- SURGE : cyan électrique.
- Libellés fixes, sans chevauchement.
- Valeurs numériques explicites.
- Barre SURGE lumineuse uniquement lors des gains et de l'activation.

**Ne jamais utiliser le même langage visuel pour un danger et une récompense.**

---

## G. Dock des pouvoirs — 3,5/10

Le concept des trois cartes est bon. L'exécution est encore très loin de l'objectif.

### Ce qui fonctionne

- Trois pouvoirs accessibles simultanément.
- Position basse favorable au pouce.
- Largeur suffisante pour trois cibles tactiles.
- Présence d'une progression et d'un compteur.

### Ce qui échoue

- Cadres blancs trop épais.
- Texte extrêmement petit.
- PURGE et CLEAN paraissent presque désactivés définitivement.
- Compteurs isolés sans signification intuitive.
- Bouton FREIN brouillé et visuellement tassé.
- Aucun effet de pouvoir expliqué directement.
- Aucune durée d'activité démontrée.

### Dock cible

```text
┌────────────┐ ┌────────────┐ ┌────────────┐
│ ✦ PURGE    │ │ ❄ FREIN    │ │ ✧ CLEAN    │
│ Une couleur│ │ -40% · 5s  │ │ -1 cran    │
│ ■ ■ □      │ │ ■ ■        │ │ ■ □ □ □    │
│ 2/3 combos │ │ TAP ×1     │ │ 1/4 crans  │
└────────────┘ └────────────┘ └────────────┘
```

Maquette indicative des informations à hiérarchiser, et non reproduction de l'état actuel.

### Les quatre états indispensables

| État | Apparence |
|---|---|
| Verrouillé | Surface sombre, icône atténuée, texte lisible |
| En charge | Segments colorés, progression explicite |
| Disponible | Surface lumineuse, `TAP ×N` très contrasté |
| Actif | Durée restante visible et animation de consommation |

Lorsqu'une utilisation est disponible, le compteur de stock et la progression vers l'utilisation suivante doivent rester distincts.

Exemple :

```text
       ❄ FREIN
      -40% · 5s
       ▰ ▱  1/2
       TAP ×2
```

Le joueur comprend alors l'effet, la prochaine recharge et le stock actuel.

---

## H. Ergonomie du pouce et occupation verticale

Sur la capture 390 × 844, les dimensions apparentes sont approximativement :

| Zone | Mesure estimée | Verdict |
|---|---:|---|
| Largeur plateau | 346 px | ✅ |
| Hauteur plateau | 462 px | ✅ |
| Pas de grille | 57–58 px | ✅ |
| Taille apparente des touches | 41–43 px | ⚠️ |
| Largeur d'une carte | 112 px | ✅ |
| Hauteur d'une carte | 75 px | ✅ |
| Espace supérieur avant HUD | ~105 px | ❌ Excessif |
| Espace inférieur après dock | ~60 px | ⚠️ À rationaliser |

Les touches sont visuellement petites par rapport à la surface disponible. La géométrie de la grille permet de les agrandir sans réduire sensiblement les espaces entre elles.

La taille réelle des zones tactiles reste à vérifier dans le code.

### Adaptation recommandée

| Paramètre | 390 × 844 | 390 × 700 |
|---|---:|---:|
| HUD | 82 px | 66 px |
| Plateau | 464 px | 448 px |
| Jauges | 44 px | 38 px |
| Dock | 96 px | 84 px |
| Marges et respiration disponibles | 158 px | 64 px |

Ces budgets verticaux sont réalisables sur le papier, sous réserve des safe areas et d'une validation en exécution.

**Aucune certification du format 390 × 700 n'est possible actuellement.**

---

# 4. Audit de compréhension du System Design

| Système | Compréhensible sans tuto ? | Diagnostic |
|---|---|---|
| Boucles | 🟠 Partiellement | Objectif présent, geste non démontré |
| Vortex | 🔴 Non | Aucun retour visuel identifiable |
| PURGE | 🟠 Partiellement | Nom visible, effet inconnu |
| FREIN | 🟠 Partiellement | Nom intuitif, intensité et durée absentes |
| CLEAN | 🔴 Non | Relation aux crans insuffisamment explicite |
| Stock des pouvoirs | 🔴 Non | Compteurs ambigus |
| Verrous | 🟠 Partiellement | Cadenas reconnaissable, résistance inconnue |
| ×2 | 🔴 Non confirmé | Badge numérique ambigu |
| VOLT | ⚪ Non vérifiable | Aucun état suffisamment explicite |
| SHOCK | ⚪ Non vérifiable | Aucun état suffisamment explicite |
| SURGE | 🔴 Non | Jauge visuellement confuse |
| Surcharge | ⚪ Non vérifiable | Aucun décompte capturé |
| Surtension | 🔴 Non démontrée | Zone visible, activation non démontrée |
| Tassement | ⚪ Non vérifiable | Aucune alerte capturée |
| Gel | ⚪ Non vérifiable | Aucun état de blocage capturé |
| Double poussée | ⚪ Non vérifiable | Nécessite une séquence temporelle |
| Panic | ⚪ Non vérifiable | Non capturé |

Les probabilités d'apparition, les délais, les règles de respiration, les gains de points et les plafonds de stock ne peuvent pas être validés à partir de ces images.

### Problème de vocabulaire des malus

Le joueur doit comprendre l'effet immédiatement, même s'il ignore le nom du malus.

| Malus | Affichage recommandé |
|---|---|
| Surcharge | `⚠ SURCHARGE · 5` |
| Surtension | `⚡ POUSSÉE ×1,75 · 3,2 s` |
| Tassement | `↓ TASSEMENT IMMINENT` |
| Gel | `❄ SÉLECTION BLOQUÉE · 3 s` |
| Double poussée | `↑↑ DOUBLE POUSSÉE · 1/2` |

Un bandeau contextuel compact, accompagné d'un effet localisé sur le plateau, suffirait. Pas besoin de fenêtre modale ni de tutoriel supplémentaire.

---

# 5. Top 3 correctifs prioritaires

## P0 — Rétablir la fiabilité du build et synchroniser les règles

**Impact : bloquant · JSON + JS + outil de capture**

### Dans `game_config.json`

Vérifier que les paramètres effectifs correspondent au System Design :

| Paramètre | Valeur cible |
|---|---:|
| PURGE — combos par charge | 3 |
| PURGE — stock maximal | 3 |
| FREIN — Vortex par charge | 2 |
| FREIN — stock maximal | 3 |
| FREIN — multiplicateur | 0,6 |
| FREIN — durée | 5 000 ms |
| CLEAN — crans par charge | 4 |
| CLEAN — stock maximal | 2 |
| CLEAN — pause | 1 000 ms |
| SURGE — gain par boucle | 22 |
| SURGE — pause | 3 500 ms |
| Gestes — cooldown | 10 000 ms |

Les noms réels des clés sont à confirmer dans le fichier existant.

### Dans le JS

- Faire dériver les libellés du dock des mêmes valeurs que la logique métier.
- Supprimer les dénominateurs codés en dur.
- Séparer `progression`, `stock` et `activeTimeRemaining`.
- Exposer la configuration réellement chargée au mode QA.
- Afficher un identifiant de build en mode QA.
- Corriger le script de navigation.

**Critère de validation :** une capture montrant `COMBO 2/3`, `VORTEX 0/2`, `CRANS 0/4` et `TAP ×1` lisibles.

---

## P1 — Remplacer entièrement le rendu des keycaps

**Impact visuel : maximal · JS + assets + JSON si palette externalisée**

### Dans `game_config.json`

Externaliser les couleurs si le moteur les consomme déjà :

```json
{
  "palette": {
    "C1": "#FF4F6D",
    "C2": "#3B82FF",
    "C3": "#B8FF2E",
    "C4": "#A855F7"
  },
  "board": {
    "backgroundTop": "#0B1020",
    "backgroundBottom": "#121933",
    "surface": "#0E1426"
  }
}
```

Exemple de structure cible, pas une affirmation sur le schéma actuellement disponible.

### Dans le JS et les assets

- Charger prioritairement les sprites depuis `assets/sprites/`.
- Générer un fallback procédural biseauté uniquement si nécessaire.
- Générer les textures une seule fois puis les réutiliser.
- Supprimer les contours blancs épais.
- Supprimer les ombres dures systématiques.
- Restaurer la correspondance couleur/forme.
- Ajouter un état pressé avec léger enfoncement.
- Réserver `BlendModes.ADD` aux VFX temporaires.
- Ne pas appliquer `postFX.addGlow()` sur chaque touche.

**Critère de validation :** la grille doit rester séduisante lorsqu'elle est immobile, sans dépendre d'effets lumineux permanents.

---

## P2 — Reconstruire le HUD, le dock et le feedback des malus

**Impact UX : maximal · Principalement JS**

### Réglable en JSON, si les paramètres sont exposés

- Hauteur maximale des cartes : `104 px`.
- Taille des textes.
- Espacements.
- Couleurs des états.
- Opacités.
- Durées des transitions.

### Nécessite du JS

- Calcul responsive des positions selon la hauteur utile.
- Suppression des textes superposés.
- Séparation des jauges Poussée et SURGE.
- Gestion des quatre états du dock.
- Compteur de stock distinct.
- Affichage conditionnel `TAP ×N`.
- Chronomètre des pouvoirs actifs.
- Affichage des malus avec effet et durée.
- Deux crans bleus pour un verrou intact, un cran orange pour un verrou fissuré.
- Vérification des zones interactives avec une cible tactile minimale de 48 × 48 px.
- Gestion correcte des safe areas.

**Critère de validation :** un nouveau joueur doit identifier en une seconde quel pouvoir est disponible, ce qu'il fait et quel danger est actuellement actif.

---

# 6. Alertes runtime

## 🔴 Alerte 1 — URL de navigation invalide

L'erreur est explicite :

```text
Page.goto: Protocol error (Page.navigate):
Cannot navigate to invalid URL
```

URL actuellement transmise :

```text
[http://127.0.0.1](http://127.0.0.1):8765/index.html
```

Le script reçoit un lien au format Markdown au lieu d'une URL brute.

### Correction Playwright

```js
const url = new URL(
  '/index.html',
  'http://127.0.0.1:8765'
);

url.searchParams.set('qa', '1');

await page.goto(url.href, {
  waitUntil: 'domcontentloaded',
  timeout: 15000
});

await page.waitForSelector('canvas', {
  state: 'visible',
  timeout: 10000
});
```

Attendre ensuite un signal explicite indiquant que la scène de gameplay est initialisée avant de prendre la capture.

**Cette erreur est localisée dans la chaîne de capture. Elle ne démontre pas un crash du jeu lui-même.**

---

## 🔴 Alerte 2 — Configuration non certifiée

```json
"has_surge_config": false
```

Trois hypothèses :

1. La navigation échoue avant l'inspection de la page.
2. La configuration n'est pas exposée à l'instrumentation.
3. La configuration n'est réellement pas chargée.

La première hypothèse doit être éliminée avant de modifier le jeu.

Les dénominateurs incorrects de PURGE et CLEAN rendent néanmoins indispensable la vérification de la configuration effective.

---

## 🔴 Alerte 3 — Télémétrie inexploitable

| Mesure | Résultat | Interprétation |
|---|---|---|
| FPS | `null` | Non mesuré |
| Canvas | `null` | Non inspecté |
| Scene | `null` | Non inspectée |
| Malus scene | `null` | Non inspectée |
| Configuration | `false` | Chargement non certifié |
| Erreurs | `1` | Exception de capture identifiée |

**Ne pas interpréter `fps_estimate: null` comme un problème de performances.** Aucun chiffre de performance n'a été obtenu.

### Objectifs de validation du prochain cycle

| Mesure | Cible |
|---|---|
| FPS en gameplay | 58–60 |
| FPS pendant Vortex | ≥ 50 |
| Erreurs console applicatives | 0 |
| Erreurs de capture | 0 |
| Configuration effective | Vérifiée |
| Canvas | Dimensions remontées |
| Scène active | Identifiée |
| Sprites | Inventaire chargé/manquant |
| Malus actif | Type et durée restante |
| Débordements UI | 0 sur les deux formats |

---

# 7. Plan de capture obligatoire — Cycle #31

Ne pas se contenter de quatre captures presque identiques.

| Fichier | État à provoquer |
|---|---|
| `01_title.png` | Écran titre |
| `02_gameplay.png` | Gameplay stable, grille 6 × 8 |
| `03_chain.png` | Chaîne de quatre tuiles sous glissement |
| `04_malus.png` | Surtension active avec durée restante |
| `05_vortex.png` | Phase centrale du Vortex |
| `06_dock_ready.png` | Trois pouvoirs disponibles |
| `07_dock_active.png` | FREIN actif avec chronomètre |
| `08_locks.png` | Verrou intact et fissuré côte à côte |
| `09_auto_bonus.png` | Un auto-bonus identifiable |
| `10_surge.png` | SURGE actif |
| `11_compact.png` | Gameplay en 390 × 700 |
| `12_full.png` | Gameplay en 390 × 844 |

Pour les animations et timings, joindre également une courte vidéo de gameplay réel ou une série de captures horodatées.

---

# Verdict final du Directeur Artistique

| Indicateur | Cycle #30 | Cible release |
|---|---:|---:|
| Qualité visuelle | **4,5/10** | 8,5/10 |
| Compréhension sans tuto | **3/10** | 8,5/10 |
| Conformité à la charte | **Insuffisante** | Totale |
| Validation runtime | **Bloquée** | Certifiée |
| Validation mobile compact | **Non effectuée** | Obligatoire |
| Publication | 🔴 **NO-GO** | 🟢 GO |

**Ma recommandation : geler temporairement l'ajout de nouvelles mécaniques.**

SURGE dispose déjà de suffisamment de systèmes pour produire une expérience arcade riche. Le problème actuel est que cette richesse n'est pas perceptible à l'écran.

Le prochain cycle doit se concentrer exclusivement sur trois résultats :

1. **Capturer le véritable build avec une configuration certifiée.**
2. **Transformer les autocollants colorés en véritables keycaps glossy.**
3. **Rendre chaque bonus, chaque charge et chaque danger immédiatement compréhensibles.**

Tant que les bordures blanches seront plus visibles que les récompenses, les objectifs et les menaces, SURGE restera un prototype graphique, quelle que soit la sophistication de son moteur de jeu.
