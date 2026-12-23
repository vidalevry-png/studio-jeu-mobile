# Rapport Cycle #33 [MODE=dev] (2026-12-23 15:21)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #33 [MODE=dev] (2026-12-23 15:21)

**Statut build :** ✅ `index.html` mis à jour (`patch (9 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 74009 in / 7276 out | **Application :** `patch (9 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra, gpt-6.2-sol, gpt-6.2-astra, gpt-6.1-terra, gpt-6.1-sol, gpt-6-sol, gpt-6-luna, gpt-6-astra`)*

1. `triggerCleanAll()` : conserver nettoyage et pause ; retirer exactement 1 cran/verrou, synchroniser capsules/cadenas, créditer `pointsPerNotch` configuré et corriger le texte d’aide CLEAN.
2. SURTENSION : après clamp sectoriel, appliquer `Math.max(1600, interval / CFG.malus.rushSpeedMult)` uniquement pendant le rush ; préserver FREIN.
3. Secteur : fonction unique HUD/gameplay avec `score >= minScore && score < maxScore` ; `?qa=1` déduit le secteur du score, jamais de `qa.sector` forcé.
4. Dock : utiliser `maxStacks` dans les libellés existants (`STOCK 0/3`, `0/3`, `0/2`, `TAP · 1/3`, `TAP · 1/2`) sans modifier le layout.
5. Titre : retirer uniquement `29 / ARCADE` si confirmé comme ancien libellé de cycle ; aucun autre changement visuel.

### 2. Résumé Claude (Dev)
1. CLEAN retire 1 cran par verrou (+`pointsPerNotch`) sans recharger sa jauge ; un verrou libéré devient une tuile jouable. SURTENSION : ×1,75 après clamp, plancher 1 600 ms, FREIN inchangé.
2. `getSector()` était déjà en `>=` / `<` : seul `?qa=1` forçait le secteur, il le déduit maintenant du score. `29 / ARCADE` est retiré du titre et de l'Atelier (ancien n° de cycle), et le dock affiche les plafonds.
3. 9 blocs, non testés en jeu. À surveiller : une SURTENSION qui démarre avec une barre déjà avancée peut déclencher une poussée immédiate.

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit DA & UX Mobile · Cycle #33

**Verdict : progression fonctionnelle tangible, stagnation artistique majeure.** Le cycle 33 améliore la compréhension des stocks et des menaces, mais le rendu reste celui d'un puzzle arcade à touches glossy. La direction Street-Pop / Cel-Shading annoncée n'est toujours pas matérialisée à l'écran.

## 0. Contrôles bloquants préalables

| Capture | Contrôle | Verdict |
|---|---|---|
| `02_gameplay.png` | Grille 6 colonnes × 8 lignes, dont 4 lignes occupées | ✅ PASS |
| `04_malus.png` | Surtension active, multiplicateur ×1,75, compteur 4 s, encadrement rouge | ✅ PASS |
| `05_short_390x700.png` | Trois cartes du dock, stocks, bouton TAP et explication entièrement visibles | ✅ PASS |

**Aucune alerte bloquante sur ces trois contrôles.**

En revanche, le profil court repose sur une réduction globale du canvas à 323 × 700, et non sur une véritable recomposition responsive. C'est fonctionnel, mais perfectible.

---

## 1. Notation stricte

| Critère | Note | Diagnostic |
|---|---:|---|
| Personnalité des pièces | 3,5/10 | Symboles géométriques génériques |
| Street-Pop / Cel-Shading | 3/10 | Charte largement absente |
| Lisibilité du plateau | 8/10 | Excellente séparation des couleurs |
| Hiérarchie du HUD | 7/10 | Claire, mais très conventionnelle |
| Écran titre | 6,5/10 | Logo énergique, démonstration trop générique |
| Dock et ergonomie tactile | 6,5/10 | Fonctionnel, encore très dashboard |
| Impact visuel des événements | 5/10 | Menace identifiable, mise en scène timide |
| Adaptation 390 × 700 | 6,5/10 | Intégrité préservée, miniaturisation excessive |

### **Note visuelle globale : 5,5/10**

### **Compréhension Bonus & Malus sans tuto : 6,6/10**

**Statut : prototype jouable et propre, pas encore produit commercial différenciant.**

Le jeu possède une structure suffisamment solide pour atteindre 8,5/10 sans refaire son architecture. Mais une nouvelle passe de réglage des couleurs et des libellés ne suffira pas.

---

## 2. Avant / Après — Cycle précédent → Cycle 33

### 🟢 Progrès constatés

| Élément | Avant | Cycle 33 | Impact |
|---|---|---|---|
| Stock PURGE | STOCK 0 | STOCK 0/3 | Capacité explicite |
| FREIN disponible | TAP ×1 | TAP · 1/3 | Meilleure compréhension du stockage |
| Stock CLEAN | STOCK 0 | STOCK 0/2 | Différenciation des plafonds |
| Auto-bonus ×2 | Blanc | Jaune saturé | Plus immédiatement identifiable |
| Verrou intact | Bleu proche d'une pièce normale | Cyan distinct | Meilleure discrimination |
| Secteur | 2000 / SEC-02 | 1500 / SEC-02 | Cohérent avec le seuil attendu |
| Aide contextuelle | Explication FREIN | Explication puis accès aux bonus | Meilleure continuité pédagogique |

Le passage de `TAP ×1` à `TAP · 1/3` est **la meilleure amélioration UX du cycle**. Le joueur comprend désormais qu'une ressource peut être accumulée et consommée.

### 🔴 Régressions et stagnations

**1. La barre de poussée perd en visibilité.**  
Son contour gris clair dans le cycle précédent devient presque indiscernable du fond dans le cycle actuel. Or c'est précisément l'information temporelle qui doit permettre d'anticiper une défaite.

**2. Le jaune devient polysémique.**  
SEC-02, ×2, CLEAN et certains accents du score partagent désormais une famille chromatique proche. Le bonus ressort davantage, mais la hiérarchie sémantique des couleurs se dégrade.

**3. Aucun progrès artistique significatif sur les pièces.**  
Les triangles roses, carrés bleus et losanges verts sont toujours présents. Ce n'est pas un détail de finition : c'est une contradiction directe avec la charte non négociable.

**4. Le dock reste une interface de gestion.**  
Les capacités sont mieux documentées, mais leur représentation visuelle n'est pas plus spectaculaire.

**Bilan : progrès UX réel, progrès DA quasi nul.**

---

## 3. Audit Street-Pop / Cel-Shading & ergonomie

### 3.1. Écran titre — 6,5/10

**À conserver :**
- Logo SURGE imposant, incliné et immédiatement lisible.
- Décalage rose électrique derrière le jaune acide.
- CTA JOUER massif et accessible.
- Démonstration de boucle plus efficace qu'un long tutoriel.
- Aucun libellé développeur visible.

**Ce qui affaiblit l'identité :**
- Les quatre touches à triangle donnent une impression de jeu de formes abstraites.
- Le fond pointillé est propre mais peu caractéristique.
- Les boutons secondaires et la typographie informative évoquent davantage une interface applicative qu'un univers de stickers urbains.

Le titre possède déjà une signature chromatique. Il lui manque une **mascotte visuelle mémorisable**. Le crâne en flammes prévu par la charte remplirait parfaitement ce rôle.

---

### 3.2. Pièces et arène — 3,5/10

C'est le principal écart entre la promesse artistique et le produit visible.

| Charte attendue | Rendu observé | Conforme |
|---|---|---|
| Crâne en flammes rouge-orangé | Triangle rose | ❌ |
| Éclair bleu | Carré bleu | ❌ |
| Étoile narquoise verte | Losange vert | ❌ |
| Couronne-œil violette | Non visible sur les captures | ⚪ Non vérifiable |
| Contours d'encre épais | Symboles sombres et volumes glossy | ❌ |
| Ombres dures deux tons | Dégradés et reflets plastiques | ❌ |
| Tôle rivetée et taguée | Cadre sombre arrondi | ❌ |
| Centre ardoise calme | Plateau bleu nuit sobre | ✅ |
| Accents halftone | Non perceptibles | ❌ |

Les keycaps sont plutôt bien exécutés : volume lisible, séparation nette, ombre inférieure cohérente. **Je ne recommande pas de jeter cette géométrie.**

En revanche, le traitement de surface actuel relève davantage du jouet plastique brillant que du cel-shading.

Le remplacement des pictogrammes géométriques par de véritables illustrations encrées peut transformer la perception du jeu sans modifier la grille, les hitboxes ou la physique.

### 3.3. Verrous — 8/10

C'est l'une des meilleures réussites graphiques du plateau.

- Verrou intact cyan : immédiatement distinct.
- Deux crans bleus visibles.
- Verrou fissuré orange : changement d'état évident.
- Fissure blanche et cran unique : excellente redondance visuelle.

La distinction fonctionne par la couleur, la silhouette et le nombre de crans. C'est une bonne approche, y compris pour les joueurs distinguant difficilement certaines couleurs.

L'état libéré n'est toutefois pas démontré par les captures.

---

### 3.4. Action et nervosité — 4,5/10

Sur la capture de glissé, la liaison visible ressemble à un **trait laser rectiligne blanc et bleu**.

Elle assure le suivi du doigt, mais ne transmet pas la violence électrique suggérée par le nom SURGE.

Problèmes visibles :

- Trajectoire trop rectiligne.
- Peu de rupture graphique.
- Faible sensation de tension électrique.
- Pas de mise en valeur spectaculaire des nœuds sélectionnés sur cette capture.

Je recommande un éclair composé de trois couches :

1. Contour encre sombre.
2. Corps électrique coloré, légèrement brisé.
3. Cœur blanc fin avec impulsion directionnelle.

Le tout doit être dessiné uniquement sur la chaîne active.

**Aucun besoin de `postFX.addGlow()` permanent sur les 48 pièces.**

Les captures statiques ne permettent pas de juger le squash, le Vortex de 320 ms, les slams ou la gravité quadratique. Je ne les considère donc ni validés ni absents.

---

### 3.5. Bonus — 6,5/10

Le dock répond désormais correctement à deux questions :

- Comment charger une capacité ?
- Combien d'utilisations ai-je en réserve ?

Il répond encore mal à la troisième :

**Que va-t-il se passer si j'appuie ?**

| Bonus | Compréhension immédiate | Diagnostic |
|---|---:|---|
| PURGE | 5/10 | Combos compréhensibles, effet de suppression inconnu |
| FREIN | 8,5/10 | Bouton cyan évident et explication efficace |
| CLEAN | 5/10 | Association aux crans, mais effet réel ambigu |
| ×2 | 7,5/10 | Multiplicateur intuitif, durée inconnue |
| SURGE | 8/10 | Seuil et effet explicitement indiqués |

Le message :

> FREIN prêt · Poussée −40% · 5s

est efficace. Il indique la disponibilité, l'effet et la durée en une lecture.

Il faut appliquer cette économie rédactionnelle aux autres capacités :

- **PURGE prête · Efface la couleur dominante**
- **FREIN prêt · Poussée −40 % · 5 s**
- **CLEAN prêt · −1 cran sur tous les verrous**

En revanche, les pictogrammes actuels ne correspondent pas au dock stickers demandé.

| Capacité | Actuel | Attendu |
|---|---|---|
| PURGE | Petit losange sombre | Crâne en flammes |
| FREIN | Pause dans un carré cyan | Chrono givré avec pause |
| CLEAN | Étoile abstraite | Bombe de peinture |

Le symbole pause de FREIN est sémantiquement pertinent, contrairement à un aimant. Il reste à lui donner une véritable personnalité graphique.

---

### 3.6. Malus — 7/10 pour la compréhension, 5/10 pour la DA

La capture `04_malus.png` est convaincante sur le plan informatif.

**Surtension · Poussée ×1,75 · 4s**

Le joueur comprend immédiatement :

- qu'une menace est active ;
- quelle mécanique est affectée ;
- quelle est son intensité ;
- quelle durée est affichée.

Le cadre rouge périphérique renforce utilement l'alerte.

Mais le bandeau reste graphiquement une **fiche technique rectangulaire**. Il manque la dramaturgie comic attendue.

Je privilégierais une séquence en deux temps :

**Phase 1 — Impact, 380 ms**

> ⚡ SURTENSION !

Typographie inclinée, contour noir massif, éclat jaune et fond framboise découpé.

**Phase 2 — Information persistante**

> ⚡ POUSSÉE ×1,75　04 s

Sticker compact placé sans masquer la ligne dangereuse.

Attention : le bandeau actuel occupe une partie de la première rangée. Celle-ci étant vide sur la capture, il n'y a pas de conflit visible. Il faut cependant vérifier son comportement lorsque cette rangée contient des pièces.

#### Lecture des autres menaces

La pièce rose entourée de rouge avec un `1` et un éclair attire bien l'attention. La pièce cyan à astérisque évoque le froid, mais la durée du blocage et l'impossibilité de sélection ne sont pas immédiatement évidentes.

Le compteur réel, le décompte Surcharge 5→0 et les quatre secondes de Gel ne peuvent pas être certifiés à partir d'une seule image.

---

### 3.7. Ergonomie pouce — 390 × 844 et 390 × 700

| Mesure approximative | 390 × 844 | 390 × 700 |
|---|---:|---:|
| Largeur utile du canvas | 390 px | 323 px |
| Taille visuelle d'une pièce | 54 px | 45 px |
| Largeur d'une carte du dock | 119 px | 99 px |
| Hauteur visuelle du bouton TAP | 32 px | 26 px |
| Dock intégralement visible | Oui | Oui |
| Explication inférieure visible | Oui | Oui |

**Le profil court passe le contrôle de troncature.**

En revanche :

- réduction linéaire d'environ 17 % ;
- marges latérales d'environ 33,5 px chacune ;
- textes secondaires très petits ;
- bouton TAP visuellement inférieur aux recommandations tactiles habituelles de 44–48 px.

La taille réelle de la hitbox n'est pas connue.

**Recommandation impérative : rendre toute la carte disponible tactile**, et pas uniquement le rectangle portant `TAP · 1/3`.

Cela permet de conserver exactement le profil court actuel tout en améliorant fortement l'ergonomie.

---

## 4. Top 3 correctifs — Cycle #34

### P0 — Donner enfin une identité illustrée aux pièces

**Impact : critique — Principal levier de perception premium.**

Conserver les dimensions des keycaps, leurs positions et leur comportement physique.

Remplacer leur contenu par :

- C1 : crâne en flammes `#FF4F38`.
- C2 : éclair asymétrique `#2B7FFF`.
- C3 : étoile narquoise `#B8FF2E`.
- C4 : couronne-œil `#A855F7`.

Spécifications recommandées :

- Encre `#0D0D12` de 2,5 à 3,5 px à l'échelle logique 390.
- Illustrations occupant 65 à 75 % de la touche.
- Deux niveaux d'ombre francs.
- Reflets découpés plutôt que dégradés brillants.
- Silhouettes reconnaissables même à 45 px.
- Quelques rivets et tags périphériques sur le cadre, jamais au centre du plateau.

**Implémentation : JS principalement.**

| Intervention | JSON | JS |
|---|---|---|
| Palette des pièces | Oui, si exposée | Sinon |
| Activation des sprites externes | `visual.useExternalSprites` | Si chargeur existant |
| Illustrations procédurales | Non | Oui |
| Cell-shading et contours | Paramètres éventuels | Oui |
| Génération et mise en cache des textures | Non | Oui |

**Dans les contraintes actuelles, conserver `visual.useExternalSprites=false`.** Dessiner les icônes procéduralement et générer leurs textures une seule fois. Ne pas introduire une dépendance aux fichiers externes ni un risque de 404.

---

### P1 — Transformer le dock et les alertes en stickers fonctionnels

**Impact : très élevé — Compréhension et identité.**

- Remplacer les trois pictogrammes abstraits.
- Conserver les stocks `0/3`, `0/3`, `0/2`.
- Conserver les jauges distinctes des stocks.
- Conserver `TAP · 1/3`.
- Donner à la carte disponible une bordure d'encre, une découpe sticker et une légère inclinaison de son pictogramme.
- Rendre toute la carte tactile.
- Conserver les explications non bloquantes de 2,2 s.
- Transformer l'annonce du malus en slam incliné suivi d'un compteur compact.

**Ne pas ajouter de nouvelle ligne permanente au dock.** Il est déjà suffisamment dense.

**Implémentation :**

| Intervention | JSON | JS |
|---|---|---|
| Couleurs des états | Si exposées | Sinon |
| Durée d'explication 2 200 ms | Si exposée | Sinon |
| Durée du slam 380 ms | Si exposée | Sinon |
| Formes stickers | Non | Oui |
| Hitbox étendue à la carte | Non | Oui |
| Repli compact du malus | Non | Oui |
| Synchronisation du compteur réel | Non | Oui |

---

### P1 — Restaurer la tension visuelle et sécuriser les performances

**Impact : élevé — Sensation de jeu et réactivité.**

Trois interventions ciblées :

**A. Barre de poussée**

- Restaurer un contour perceptible au repos.
- Augmenter légèrement l'épaisseur utile.
- Utiliser une progression cyan → jaune → rouge selon l'imminence.
- Conserver le libellé `↑ POUSSÉE`.

**B. Chaîne électrique**

- Remplacer le segment rectiligne par un zigzag maîtrisé.
- Ajouter une impulsion courte à la validation d'un nœud.
- Réserver les effets coûteux aux pièces réellement concernées.

**C. Rendu**

- Mettre en cache les keycaps, pictogrammes et éléments statiques.
- Éviter la reconstruction intégrale du plateau graphique à chaque frame.
- Réutiliser les objets graphiques des chaînes et particules.
- Vérifier par profilage les causes des 37 FPS estimés avant d'ajouter de nouveaux VFX.

**Implémentation : JS obligatoire pour le rendu et les optimisations.** Les couleurs, épaisseurs, amplitudes et budgets de particules peuvent être exposés dans `game_config.json`.

---

## 5. Alertes runtime

### État de la télémétrie

| Indicateur | Valeur | Statut |
|---|---:|---|
| Capture | `true` | 🟢 |
| Scène gameplay | `GameScene` | 🟢 |
| Scène malus | `GameScene` | 🟢 |
| `has_surge_config` | `true` | 🟢 |
| Version | `v3.0-streetpop` | 🟢 Chargée |
| `render_mode` | `procedural` | 🟢 Conforme à la contrainte |
| Erreurs console JS | 0 | 🟢 |
| 404 réseau | Non documentées séparément | ⚪ À confirmer |
| Canvas principal | 390 × 844 | 🟢 |
| Canvas court | 323 × 700 | 🟡 |
| FPS estimés | **37** | 🟠 |

### 🟠 Alerte performance : 37 FPS

37 FPS correspondent à environ **27 ms par image**, contre 16,7 ms pour une cible de 60 FPS.

Sur un jeu reposant sur le suivi continu du doigt, cet écart mérite une investigation prioritaire.

Il ne faut pas en déduire automatiquement un problème de moteur : la capture automatisée ou l'environnement d'exécution peuvent également peser sur cette mesure.

Objectifs de validation sur téléphone physique :

- 55–60 FPS au repos et en interaction normale.
- Pas de chute durable sous 45 FPS pendant un Vortex.
- Pas de croissance continue des objets graphiques après plusieurs dizaines de boucles.
- Aucun filtre permanent appliqué individuellement aux 48 pièces.

### Attention à la configuration

`has_surge_config=true` confirme la présence de la configuration.

`v3.0-streetpop` confirme sa version déclarée.

**Aucun de ces deux indicateurs ne prouve que les paramètres artistiques ou les règles de gameplay sont effectivement consommés par le moteur.** L'écart entre le nom de version et le rendu visible justifie précisément cette vérification.

---

## 6. Certification du System Design

Je distingue les éléments affichés des mécaniques réellement exécutées.

| Règle | État de validation |
|---|---|
| 1500 = SEC-02 | ✅ Visible |
| 3800 = SEC-04 | ✅ Visible |
| 2000 = SEC-03 | ⚪ À tester sur le cycle actuel |
| Verrou intact à deux crans | ✅ Visible |
| Verrou fissuré à un cran | ✅ Visible |
| Stocks plafonnés affichés 3/3/2 | ✅ Capacités affichées |
| FREIN disponible sans activation immédiate | ✅ État disponible visible |
| PURGE : 3 combos | ✅ Seuil affiché |
| FREIN : 2 Vortex | ✅ Seuil affiché |
| CLEAN : 4 crans | ✅ Seuil affiché |
| SURGE +22 %, pause 3,5 s | ✅ Règle affichée |
| Surtension ×1,75 pendant 4 s | ✅ Règle affichée |
| ZONE DANGER permanente | ✅ Présente sur les captures gameplay |
| Barre ↑ POUSSÉE | ✅ Présente, contraste insuffisant |
| Explication pendant exactement 2,2 s | ⚪ Test temporel nécessaire |
| Fréquence et distribution des auto-bonus | ⚪ Test statistique nécessaire |
| Progression réelle des jauges et stocks | ⚪ Test interactif nécessaire |
| CLEAN, retrait simultané et scoring | ⚪ Test interactif nécessaire |
| Surtension, plancher 1 600 ms | ⚪ Instrumentation nécessaire |
| Tassement, Gel, double poussée | ⚪ Test temporel nécessaire |
| Respiration et probabilités sectorielles | ⚪ Instrumentation nécessaire |
| Gravité, squash, Vortex et reprise | ⚪ Vidéo ou test runtime nécessaire |

**Certification runtime du cycle 33 : non acquise.** Aucune anomalie fonctionnelle certaine n'est démontrée par les captures, mais les règles temporelles et probabilistes restent à vérifier.

---

## 7. Décision de direction artistique

| Critère de livraison | Décision |
|---|---|
| Structure du gameplay | ✅ Conserver |
| Hiérarchie générale | ✅ Conserver |
| Système de stocks | ✅ Conserver |
| Dimensions des keycaps | ✅ Conserver |
| Profil court sans troncature | ✅ Conserver |
| Rendu des pièces | 🔴 À reprendre |
| Personnalité du dock | 🔴 À reprendre |
| Mise en scène des événements | 🟠 À renforcer |
| Fluidité | 🟠 À profiler |
| Publication Play Store / TikTok | ❌ Non validée |

### Trajectoire recommandée

- **Cycle 33 : 5,5/10** — Prototype propre.
- **Cycle 34 : objectif 7,2/10** — Illustrations iconiques et véritable encrage.
- **Cycle 35 : objectif 8/10** — Dock stickers, événements, arène et feedback tactile.
- **Cycle 36 : objectif 8,5+/10** — Optimisation, cohérence artistique et validation runtime.

**Ma recommandation ferme : ne pas ajouter une seule nouvelle mécanique au prochain cycle.**

SURGE a déjà suffisamment de systèmes. Ce qui lui manque désormais, c'est une identité reconnaissable en une demi-seconde, même sur une vidéo muette de quelques secondes.

Aujourd'hui, si je masque le logo SURGE, je vois un puzzle game générique à touches colorées.

Le prochain cycle doit faire en sorte que **le crâne, l'éclair, l'étoile et la couronne suffisent à reconnaître SURGE sans son logo.**
