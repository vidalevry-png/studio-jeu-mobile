# Rapport Cycle #28 [MODE=dev] (2026-12-23 06:52)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #28 [MODE=dev] (2026-12-23 06:52)

**Statut build :** ✅ `index.html` mis à jour (`full`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 51029 in / 44131 out | **Application :** `full`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-5.6-terra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-5.6-terra, gpt-5.6-sol, gpt-5.6-luna, gpt-5.5-pro-2026-04-23, gpt-5.5-pro, gpt-5.5-2026-04-23, gpt-5.5, gpt-5.4-pro-2026-03-05`)*

1. Charger `window.SURGE_CONFIG` au démarrage et fusionner récursivement avec un fallback local sûr ; aucune écriture du script `surge-config`.  
2. Remplacer les constantes palette, tailles, secteurs, verrous, SURGE, bonus, malus et QA par les clés de config.  
3. Conserver ray-cast `py + 1e-9`, gravité, poussée bas, reprise pub -3 lignes et verrou global `isAnimating`.  
4. Calculer le secteur depuis `sectors`, y compris à chaque variation de score et dans les deux modes QA.  
5. Utiliser `game.color4UnlockScore` pour la 4e couleur, indépendamment du nombre de couleurs théorique du secteur.  
6. Remplacer le dock par 3 cartes de hauteur `visual.dockCardHeightPx`, avec progressions `COMBO n/3`, `VORTEX n/2`, `VERROU n/4`.  
7. En SEC-01, rendre CLEAN visiblement verrouillé avec `hud.lockedSectorLabel`, sans afficher une jauge morte.  
8. Mettre l’état prêt directement dans la carte sous la forme `TAP ×N`; au premier stack, pulse + `TAP !` durant `visual.readyPulseMs`.  
9. À chaque combo, Vortex ou cran de verrou détruit, émettre les particules configurées vers la jauge concernée puis rebondir à l’arrivée.  
10. Afficher SCORE en grand près du badge secteur ; secondaires à alpha 0,75 ; afficher `hud.overdriveSub` sous SURGE.  
11. Rendre les auto-bonus comme tuiles uniques à bandeau supérieur ×2/⚡/💥 et afficher un bandeau franc lors de leur activation.  
12. Sur Rush, dessiner uniquement des stries rouges nettes aux bords, bandeau et secousse ; zéro filtre, blur ou glow.  
13. Sur Tassement, afficher l’alerte puis exécuter la gravité forcée configurée après le délai d’alerte.  
14. Rendre GEL cyan, marqué `GEL`, graphiquement distinct du cadenas, et bloquer la sélection selon config.  
15. Tous les panneaux : aplats, stroke, ombre dure colorée ; supprimer shadows flous, gradients et pipelines glow restants.  
16. Limiter les objets temporaires, détruire particules/bandeaux finis et éviter tout redraw complet inutile pour viser 45+ FPS.  
17. `?qa=1` doit auto-démarrer GameScene avec l’état `qa.qa1`, score 2000, deux verrous et une seule tuile ×2.  
18. `?qa=malus` doit auto-démarrer GameScene avec `qa.qaMalus` et maintenir visuellement Rush, Surcharge 1 et GEL.  
19. Garder `window.__SURGE_SCENE__ = "GameScene"` dès l’entrée réelle dans la scène.

### 2. Résumé Claude (Dev)
Je vais analyser les changements requis et produire le fichier complet car la refonte touche ~70% du code (câblage SURGE_CONFIG, nouveau dock, malus visuels, QA modes, néo-brutalisme strict).

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-5.6-terra` | effort=`high`)*

## ALERTE BLOQUANTE — vérifications demandées

- **02_gameplay.png : OUI, la grille est bien en 6×8.** On lit 6 colonnes et 8 rangées, dont la moitié haute est vide et signalée comme zone de surtension.
- **04_malus.png : NON, aucun malus actif n’est visible.** Aucun bandeau de cause, aucune pénalité lisible, aucune secousse capturable, aucune bordure rouge striée SEC-03+, aucun état SURGE fini identifiable.  
  Pire : la capture « EN ACTION » est quasi statique. Le glissé n’est pas démontré visuellement : pas de rayon, pas de chemin, pas de validation de boucle, pas de chute/poussée perceptible.

**Donc : impossible de valider le système de malus, la boucle de jeu en mouvement, ou le feedback d’action.**

---

# 1. Notes

| Axe | Note | Verdict |
|---|---:|---|
| **Visuel global** | **6,2/10** | Direction prometteuse, écran titre solide, mais gameplay encore trop proche d’un puzzle néon générique. Pas prêt Play Store. |
| **Compréhension Bonus & Malus sans tuto** | **2,5/10** | Les noms sont là, mais les règles, charges, états utilisables et conséquences restent opaques. Le malus est absent. |

Le titre peut monter à **7,5/10** isolément. Le gameplay tire l’ensemble vers le bas par manque de hiérarchie, de lisibilité système et de feedback.

---

# 2. Verdict Avant / Après

## Progrès constatables
Très peu. Les captures du gameplay précédent et du gameplay actuel sont, à l’œil, **pratiquement identiques** :

- même composition ;
- mêmes tuiles ;
- même remplissage concentré sur les quatre lignes basses ;
- mêmes jauges ;
- mêmes problèmes de contraste ;
- même absence de démonstration d’une boucle ou d’un malus.

L’état `?qa=1` affiche bien SEC-02 avec verrous, PURGE, FREIN et CLEAN. C’est utile pour inspecter les systèmes avancés. En revanche, **le QA n’apporte pas de lisibilité spécifique visible** : pas de badge QA, pas de panneau de scénario, pas d’indicateur d’état forcé.

## Régressions / incohérences
- **Le glissé de doigt ne produit aucun spectacle lisible.** Une capture “EN ACTION” doit immédiatement montrer une trajectoire, une sélection, une résolution ou une poussée. Ici, on ne peut pas dire qu’il s’est passé quoi que ce soit.
- **SEC-02 à score 0** est une incohérence en production : SEC-01 couvre 0–799. En QA, c’est acceptable, mais cela doit être explicitement assumé à l’écran.
- Les compteurs visibles semblent incompatibles avec le System Design :
  - **PURGE : `COMBO 2/4`**, alors que le document annonce **3 combos = 1 charge** ;
  - **CLEAN : `VERROU 0/3`**, alors que le document annonce **4 crans détruits = 1 charge**.  
  Soit les libellés ne décrivent pas la bonne unité, soit l’économie implémentée ne respecte pas le design. Dans les deux cas, c’est à corriger.

---

# 3. Audit néo-brutalisme & ergonomie mobile

## Ce qui marche

### Écran titre
- Très bonne masse typographique sur **SURGE**.
- Gros bouton **JOUER** lisible, suffisamment large pour le pouce.
- Fond sombre correctement exploité avec des bordures claires.
- Ombre cyan dure du cartouche titre et du CTA : c’est dans la bonne direction néo-brutaliste.
- Contraste général immédiat : le titre se comprend en une seconde.

### Gameplay
- La grille possède une bordure blanche nette et une ombre dure colorée visible sur fond sombre : bon réflexe.
- Les tuiles ont une silhouette forte et des **formes internes distinctes** : losange, carré, triangle. Cette redondance forme + couleur est bonne pour l’accessibilité.
- Le dock en trois cartes est structurellement compréhensible : PURGE / FREIN / CLEAN sont localisables.

## Ce qui ne passe pas

### Palette : non conforme au cahier des charges
La palette des tuiles est actuellement turquoise / vert émeraude / rose fuchsia, avec des accents orange. Or la palette stricte demandée est :

- C1 `#FF4D4D` rouge,
- C2 `#2D7BFF` bleu,
- C3 `#C8FF00` citron,
- C4 `#B84DFF` violet dès 1500.

Le turquoise, le vert menthe et le fuchsia vus dans la grille donnent un rendu néon arcade standard, pas la signature SURGE attendue.  
L’orange doit être réservé à l’état **verrou fissuré à 1 cran**, pas devenir une couleur concurrente de tuile.

### Finition : trop de halo, pas assez de brutalité
Autour de plusieurs tuiles roses/vertes, on perçoit une aura sombre-violette diffuse. C’est exactement le piège à éviter :

- pas de glow ;
- pas de flou ;
- pas d’ombre molle.

Il faut des ombres **dures**, décollées de 4–5 px, sans diffusion. Les bordures claires sont bonnes ; les halos les affaiblissent.

### Hiérarchie gameplay faible
- `BEST 0` et `Ferme 3 boucles` sont trop sombres. Ils existent, mais ne se lisent pas à une seconde.
- La zone haute vide prend une place énorme. Elle peut être mécaniquement justifiée par la poussée basse, mais visuellement le plateau semble à moitié vide et peu vivant.
- Les trois barres sous la grille, dont SURGE, donnent l’impression d’un empilement technique mal hiérarchisé. On ne comprend pas instantanément :
  1. ce qui est la jauge SURGE ;
  2. ce qui est une limite ;
  3. ce qui est un état de poussée ;
  4. ce qui est activable.
- Le texte du bouton central du dock paraît écrasé / peu lisible. Une action active ne doit jamais devenir la zone la moins lisible de l’écran.

### Bonus, verrous et malus : vocabulaire visuel insuffisant
- Le verrou bleu est identifiable comme verrou, bon point.
- La tuile orange spéciale, la tuile blanche `=` et la tuile cyan avec compteur `2` ne sont pas auto-explicatives.
- On ne comprend pas sans tuto :
  - la différence entre une tuile spéciale, un auto-bonus et une entrave ;
  - combien de crans possède un verrou ;
  - ce que fait précisément un Vortex ;
  - quand PURGE, FREIN ou CLEAN sont réellement disponibles ;
  - quel malus frappe le joueur et pourquoi.

Le système est riche, l’UI actuellement ne l’expose pas.

---

# 4. Top 3 correctifs précis

## 1 — Rendre l’action et le malus impossibles à rater
**Type : code JS.**

À implémenter dans le moteur de jeu, pas dans une simple config visuelle :

- Pendant le glissé : tracer un chemin à segments durs, épais et contrastés entre les tuiles sélectionnées, avec nœuds aux changements de direction.
- À la fermeture d’une boucle : flash sec de la couleur concernée, retrait lisible, chute, puis poussée basse clairement séquencée.
- À chaque malus / fin de SURGE / changement de secteur : bandeau plein écran brutaliste avec cause explicite, par exemple :
  - `SURGE 100 — POUSSÉE PAUSÉE 3,5 S`
  - `PÉNALITÉ — POUSSÉE ACCÉLÉRÉE`
  - `SEC-03 — RUSH TEMPO ACTIF`
- Ajouter la légère secousse demandée, mais jamais comme unique feedback : le texte et la mutation de l’UI doivent suffire à expliquer l’événement.

**Critère de validation :** une capture prise pendant une action doit être évidemment différente d’un plateau au repos.

---

## 2 — Mettre l’économie affichée en conformité avec le System Design
**Type : code JS pour la logique + `game_config.json` pour les seuils, une fois le loader réparé.**

À corriger immédiatement :

- PURGE : affichage et calcul alignés sur **3 combos → 1 charge**, max 3.
- FREIN : **2 Vortex → 1 charge**, max 3.
- CLEAN : **4 crans de verrou détruits → 1 charge**, max 2.
- Verrou :
  - 2 crans = bleu intact ;
  - 1 cran = orange fissuré ;
  - 0 = tuile libérée.
- Chaque gain de segment doit faire un déplacement visuel vers sa carte de dock. C’est essentiel : c’est le lien causal entre action sur plateau et ressource.

Les valeurs économiques — seuils, caps, durées, scores — sont des candidats naturels à `game_config.json`.  
**Mais `has_surge_config: false` signifie qu’il ne faut pas prétendre les régler via JSON tant qu’un chargeur de configuration fonctionnel n’est pas branché.**

---

## 3 — Refaire les tokens visuels du gameplay, pas seulement “changer des couleurs”
**Type : `game_config.json` si les tokens UI sont réellement lus ; sinon code JS / CSS-canvas.**

À imposer :

- couleurs de tuiles strictes :
  - C1 `#FF4D4D`,
  - C2 `#2D7BFF`,
  - C3 `#C8FF00`,
  - C4 `#B84DFF` à partir de 1500 ;
- bordures claires `#F5F5F0`, **3 px réels** ;
- ombres dures uniquement, décalées de 4–5 px ;
- suppression totale des halos flous autour des tuiles ;
- orange réservé au verrou fissuré et aux alertes de dégradation ;
- contraste augmenté sur `BEST`, objectif de boucle, compteurs de charge et état activable ;
- distinguer les états de dock :
  - verrouillé = fond sombre + libellé explicite,
  - en charge = segments vifs,
  - disponible = cartouche plein, bordure claire, micro-impulsion dure,
  - actif = compteur de durée clair.

---

# 5. Alertes runtime

## Bloquantes / critiques
1. **`error_count: 1`**  
   L’erreur est une erreur de navigation de l’outil de capture :

   ```txt
   Page.navigate: Cannot navigate to invalid URL
   "[http://127.0.0.1](http://127.0.0.1):8765/index.html"
   ```

   L’URL contient une syntaxe Markdown injectée dans une URL brute. La cible correcte est :

   ```txt
   http://127.0.0.1:8765/index.html
   ```

   Ce n’est pas une preuve directe d’un crash du jeu, mais cela invalide la fiabilité de la télémétrie et du protocole de capture.

2. **`has_surge_config: false`**  
   Le fichier `game_config.json` est absent, non détecté ou non chargé.  
   Conséquence : les réglages de palette, seuils, économie et timings ne sont pas auditables comme données de configuration. Tant que cela n’est pas résolu, les ajustements risquent d’être codés en dur et incohérents entre builds.

3. **`malus_scene: null`**  
   Cohérent avec la capture : aucun malus actif n’a été produit ou capturé. Le test ne couvre pas une exigence centrale du jeu.

## Non vérifiables
- `fps_estimate: null` : aucune conclusion perf.
- `canvas: null` et `scene: null` : impossible de confirmer le renderer, l’état de scène et les transitions.
- Aucune preuve de stabilité pendant animation, poussée, PURGE, CLEAN, FREIN ou SURGE 100.

---

## Verdict final

**Bonne intention graphique, mauvais niveau de preuve produit.**  
Le titre installe une direction. Le gameplay commence à avoir une structure, mais il ne raconte ni l’action, ni l’économie, ni la menace. Aujourd’hui, c’est un **prototype visuellement prometteur mais systématiquement opaque**.

Avant de polir davantage les tuiles, il faut rendre visible ce qui fait SURGE : **boucle → Vortex → charge → pouvoir → poussée → malus**.
