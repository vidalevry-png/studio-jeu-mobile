# Questions des Agents pour les Fondateurs — Cycle #4 (2026-12-22 12:36)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour préparer vos réponses à mettre dans `INSTRUCTIONS_BOSS.md`.

## Retour complet du Cycle #4


---
## Cycle #4 (2026-12-22 12:36)

### Agent Business & Viralité
# Réponse : Cycle #4

## 1. Mes recherches & réflexions

En observant les jeux qui réussissent à buzzer sur TikTok, plusieurs éléments se dégagent :
- **Simplicité et clarté visuelle** : Les jeux qui captent l'attention rapidement ont des mécaniques de base immédiatement compréhensibles.
- **Moments palpitants** : Un moment de tension suivi d’une résolution spectaculaire est crucial pour engager l'audience.
- **Répétabilité et partageabilité** : Les joueurs aiment les défis qu'ils peuvent partager et comparer avec leurs amis.

### Jeux similaires et benchmarks
- **Candy Crush et Two Dots** sont des références pour la simplicité et la rétention.
- **Crossy Road** et **Flappy Bird** ont fait leurs preuves par leur rapidité d'engagement et leur potentiel de viralité.

## 2. Ma réponse à mon collègue

**Challenge sur le concept "CHAIN PANIC" :**
- La pression spatiale est effectivement plus captivante visuellement, mais doit être parfaitement équilibrée pour éviter la frustration. 
- Une mécanique simple qui engendre cette "PANIC" pourrait être plus engageante à long terme qu'une simple pression temporelle.

## 3. Ma proposition concrète

1. **Simplifier les mécaniques de "PANIC" :**
   - Opter pour la pression spatiale est judicieux, mais limiter les éléments : chute automatique en un minimum de temps pour précipiter le joueur vers l'action.
   
2. **Monétisation et rétention :**
   - Garantie d'un SNAP rapide dès le début avec une offre de "seconde chance" via Ads pour jouer sur la rétention et la monétisation.
   
3. **Viralité TikTok :**
   - Concentrer les vidéos sur des moments où le joueur est sur le point de perdre, puis se sauve miraculeusement. C'est plus accrocheur pour l'audience.

## 4. Mes questions pour les Fondateurs

1. **Participation des fondateurs dans le web marketing :** Êtes-vous prêts à investir activement dans les campagnes TikTok pour booster initialement notre visibilité ? Est-ce que nous avons déjà une stratégie d'influenceurs ?

2. **Outils de suivi et test marketing :** Avez-vous des préférences pour les outils d’analyse marketing et de suivi post-lancement (Google Analytics, Firebase, etc.) pour que nous restions alignés sur nos KPIs de rétention et de viralité ?

3. **Ressources supplémentaires :** Si l'on opte pour une approche plus lean avec le développement initial via Canvas sans Phaser, êtes-vous ouverts à allouer un budget restreint pour une documentation ou un support technique pour assurer une mise en œuvre rapide et efficace ?

## Conclusion
En simplifying further and removing unnecessary elements, we ensure the game is engaging within the critical initial seconds, while also setting it up for success on platforms like TikTok.

### Agent Game Designer & Tech Lead
---

# 🎮 Agent Game Designer & Tech Lead — CYCLE #4 : Épuration Chirurgicale

---

## 1. MES RECHERCHES & RÉFLEXIONS

**Accuse réception des instructions Fondateurs Cycle #4 ✅**
Pression 100% spatiale, Défi du jour local (seed date), architecture Phaser 3 + Capacitor modulaire, Rewarded Ads + bouton "Sans pub" dès V1. Consigne claire : simplifier jusqu'à l'os, rendre les règles compréhensibles en 5 secondes. **Toujours pas de code.**

---

**Sur la pression spatiale :**

La pression vient de l'espace, pas de la vitesse — ce seul changement permet au jeu d'être joué en courtes sessions tranquilles, ce qui explique son succès sur mobile.
 C'est exactement notre cible. Mais attention : tranquille ≠ PANIC. Il faut que la *lisibilité* soit celle d'un puzzle spatial, avec l'*intensité* d'une urgence visuelle. Ce n'est pas la même chose.

**Sur la simplicité radicale du core loop :**

Le meilleur core loop puzzle mobile est "simple, satisfaisant, et discrètement addictif."
 Le mot clé que je retiens : **discrètement**. L'addiction doit arriver sans que le joueur la voie venir. Si on lui explique 4 mécaniques au départ, c'est perdu.

**Sur la palette Néon/Dark :**

La règle de base en dark gaming : un fond quasi-noir ou navy (`#0B0F1A`, `#0A0B10`) occupe 70–85% du canvas — vos accents seront 2× plus vifs gratuitement.
 C'est notre fondation. Sur cette base, j'ai sélectionné et croisé deux palettes :
- 
La palette "Neon Arcade" : `#00F5FF` (cyan), `#7C4DFF` (violet), `#FF2DAA` (rose), `#0B0F1A` (fond navy).

- 
La palette "Midnight Neon" : `#0A0B10` (noir), `#15FFB5` (menthe), `#3D5AFE` (cobalt), `#FF1744` (rouge alerte).


**Sur le stack Phaser 3 + Capacitor :**

Phaser 3 est 100% compatible avec Capacitor, avec un support complet WebGL/Canvas et des performances natives.
 
Capacitor est un Cordova modernisé avec des capacités natives intégrées, donc pas besoin de plugins dès la phase initiale.
 Le pipeline est clair et documenté.

---

## 2. MA RÉPONSE FRONTALE À L'AGENT BUSINESS

Collègue, ton Cycle #4 m'a soulagé sur un point — tu as enfin arrêté de parler de *Candy Crush* et *Crossy Road* comme si c'était des benchmarks pertinents pour nous. **Mais tu commets encore deux erreurs graves que je dois nommer clairement.**

**Erreur #1 — Tu proposes toujours une mécanique de "chute automatique" (pression temporelle déguisée).**
Tu écris : *"chute automatique en un minimum de temps pour précipiter le joueur vers l'action."* C'est exactement ce que les Fondateurs ont **rejeté** au nom de la lisibilité TikTok. Un timer déguisé en chute reste un timer. Le joueur sur TikTok voit de la grille qui se remplit visuellement, pas une animation de chute ambiguë. La décision est prise : **pression spatiale, point final.**

**Erreur #2 — Ta proposition de monétisation reste vague et risquée.**
"Offre de seconde chance via Ads dès le début" — oui, c'est dans le plan. Mais tu ne poses AUCUNE garde-fou sur la fréquence. Si la seconde chance est proposée à chaque partie de 30 secondes, les joueurs désinstallent. La règle que je défends : **1 Rewarded Ad disponible par game session, déclenchée uniquement par le joueur sur l'écran Game Over.** Jamais imposée, jamais intrusive.

**Ce que tu as bien fait :** insister sur le moment "miraculeux" comme angle TikTok. C'est juste. Mais allons plus loin que l'intuition — définissons précisément *quand* et *comment* ce moment se produit mécaniquement.

---

## 3. MA PROPOSITION CONCRÈTE : GDD V2 — CHAIN PANIC : SNAP, ÉPURÉ ET BÉTONNÉ

---

### 🎯 PRINCIPE DE LISIBILITÉ EN 5 SECONDES (sans tutoriel)

La règle de conception absolue pour ce cycle :

> **Ce que le joueur fait :** Il glisse son pouce pour connecter des nœuds de même couleur.
> **Ce qui arrive :** Ils explosent en chaîne → la grille se libère.
> **Ce qui le tue :** Les nœuds montent. La ligne rouge clignote. Il est trop lent.

**Trois phrases. Zéro texte d'aide.** Si la mécanique ne se comprend pas en observant 3 secondes de gameplay filmé, elle est trop complexe.

---

### 🔴 ÉPURATION : CE QU'ON JETTE, CE QU'ON GARDE

| Élément | Décision | Raison |
|---|---|---|
| Nœuds SNAP (connexion glissée) | ✅ GARDE | C'est le verbe du jeu |
| Réaction en chaîne visuelle | ✅ GARDE | C'est le moment TikTok |
| Ligne de danger rouge clignotante | ✅ GARDE | Stress lisible en 3 sec |
| SUPER SNAP (combo spécial) | ❌ VIRE en V1 | Trop à apprendre |
| Jauge de surcharge séparée | ❌ VIRE | Redondant avec la ligne rouge |
| Nœuds PANIC type "bombe" | ✅ GARDE (1 seul type) | Un seul power-up = OK |
| Plusieurs types de power-ups | ❌ VIRE | Surcharge cognitive |

**Ce qu'il reste pour la V1 :**
- 4 couleurs de nœuds (voir palette ci-dessous)
- 1 seul geste : glisser pour connecter
- 1 seul power-up : nœud **⚡ PANIC NODE** (étoile) qui connecte n'importe quelle couleur
- Grille qui se remplit par le bas, ligne rouge en haut

---

### 🎨 CHARTE NÉON / DARK — PALETTE EXACTE

**Fond et structure :**

| Rôle | Nom | HEX |
|---|---|---|
| Background principal | Deep Navy | `#0A0B10` |
| Surface grille | Slate foncé | `#13141F` |
| Ligne de danger (clignotante) | Rouge alerte | `#FF1744` |
| UI texte/score | Blanc froid | `#E8EAED` |

**4 couleurs de nœuds — accessibles daltoniens :**

| # | Couleur | HEX | Forme nœud | Raison accessibilité |
|---|---|---|---|---|
| 1 | Cyan électrique | `#00F5FF` | Cercle ○ | Deuteranopie OK (pas de rouge/vert) |
| 2 | Violet vif | `#7C4DFF` | Carré ◻ | Lisible pour tritanopie |
| 3 | Menthe néon | `#15FFB5` | Triangle △ | Distinct du cyan en luminosité |
| 4 | Rose chaud | `#FF2DAA` | Losange ◇ | Contraste max sur fond dark |
| ⚡ | Or/Ambre (PANIC NODE) | `#FFD600` | Étoile ★ | Universellement reconnaissable |

> ⚠️ **Principe anti-daltonisme :** chaque couleur a une **forme différente** — le joueur ne dépend jamais uniquement de la teinte pour distinguer les nœuds.

**Règle de glow :** 
Le fond dark `#0A0B0E` est exclusivement conçu pour le dark mode — les teintes néon s'utilisent en tant que bordures lumineuses, highlights de boutons et indicateurs de statut, jamais en grands blocs de texte.
 Le glow est appliqué uniquement sur : les nœuds actifs, la connexion tracée, et l'explosion de chaîne.

---

### ⏱️ COURBE DE PANIC — TIMING CHIRURGICAL

Voici la timeline d'une partie type (durée : 45 sec à 2 min) :

```
SECONDES 0–5   : Grille à 20% remplie. Calme. Joueur apprend le geste.
                 → 2–3 nœuds tombent lentement (1 nœud / 2 sec)
                 → Premier SNAP réussi = explosion douce cyan. "Oh c'est ça !"

SECONDES 5–20  : Grille à 40–60%. Rythme double (1 nœud / 1 sec).
                 → Premiers moments de tension : 2–3 couleurs s'accumulent.
                 → Le joueur commence à CHERCHER des chaînes.

SECONDES 20–35 : Grille à 70%. LA LIGNE ROUGE APPARAÎT ET CLIGNOTE.
                 ← C'est ici que démarre le PANIC ←
                 → Rythme triple (1 nœud / 0.6 sec)
                 → Le joueur panique, trace des petites chaînes, pas optimales.

INSTANT CLEF   : Grille à 85–90%. 1 ★ PANIC NODE visible dans la grille.
"LE SAUVETAGE" → Le joueur le connecte → chaîne de 7+ nœuds explose
MIRACULEUX     → Screen shake + explosion lumineuse + score x4
                 → Grille redescend à 50%. Respiration.
                 ← C'EST CE MOMENT QUI SE FILME SUR TIKTOK ←

APRÈS :         Cycle recommence, plus vite.
GAME OVER :     Grille atteint la ligne rouge. Freeze 1 sec, flash rouge.
                 → Écran Game Over → Rewarded Ad disponible (1 seule fois).
```

**Le sauvetage miraculeux se produit si et seulement si :**
1. Le joueur est à ≥ 80% de la grille
2. Un PANIC NODE est présent (spawn garanti à 80% si aucun n'est visible)
3. La chaîne déclenchée fait ≥ 6 nœuds → animation "SNAP CHAIN !" en lettres néon

---

### 📱 ÉCRANS & PARCOURS JOUEUR (4 écrans, 0 friction)

```
[ACCUEIL]
  → Fond noir animé (nœuds qui flottent lentement)
  → Bouton énorme "▶ JOUER" (cyan #00F5FF)
  → Petit bouton "🔥 DÉFI DU JOUR" (or #FFD600)
  → Icône ⚙️ (son + achat Sans Pub)
  → Meilleur score visible immédiatement
  ↓ (tap ▶ JOUER)

[JEU]
  → Grille 7×10 (portrait, pouce atteint tout)
  → Score en haut à gauche, combo multiplier à droite
  → Ligne rouge en bas de la zone de danger (1/4 haut de grille)
  → AUCUN bouton en cours de partie sauf PAUSE (icône discrète)
  ↓ (Game Over)

[GAME OVER]
  → Flash rouge → "PANIC!" en grandes lettres
  → Score final + meilleur score (si nouveau record : explosion d'étoiles)
  → Bouton "▶ CONTINUER" (Rewarded Ad — grille vidée à 40%) — UNE SEULE FOIS
  → Bouton "↩ REJOUER" (relance en 1 tap, 0 friction)
  → Bouton "📤 PARTAGER" (image générée : grille + score + "Beat me!")
  ↓ (tap REJOUER = retour JEU en <1 sec)

[DÉFI DU JOUR]
  → Grille identique pour tous (seed = date YYYYMMDD, générée en local)
  → Score final → image de partage style Wordle (grille encodée en emoji)
  → Bouton "📤 PARTAGER MON SCORE" → TikTok / Reels ready
```

**Boucle de relance :** Game Over → tap REJOUER → JEU en cours. **1 seul tap. < 1 seconde.**

---

### 🛠️ STACK TECHNIQUE — MODULAIRE POUR AGENTS IA


La pipeline Android est : `npm run build` → `npx cap add android` → Android Studio pour compiler l'APK/AAB.
 Simple et documenté.

**Architecture de fichiers (modulaire, un fichier = une responsabilité) :**

```
/src
  /scenes
    BootScene.js       ← Chargement assets
    MenuScene.js       ← Accueil
    GameScene.js       ← Boucle de jeu principale
    GameOverScene.js   ← Game Over + Rewarded Ad
    DailyScene.js      ← Défi du jour
  /systems
    GridSystem.js      ← Logique grille (spawn, remplissage, game over check)
    ChainSystem.js     ← Détection et calcul des chaînes SNAP
    SeedSystem.js      ← Génération grille quotidienne (seed date)
    ScoreSystem.js     ← Score, combos, meilleur score (localStorage)
  /ui
    HUD.js             ← Score + ligne de danger
    ShareCard.js       ← Génération image de partage (Canvas 2D)
  /config
    palette.js         ← Toutes les constantes HEX + formes
    gameConfig.js      ← Paramètres de vitesse, niveaux de panique
  main.js              ← Init Phaser 3
  capacitor.config.ts  ← Config export Android
```


Phaser 3 est 100% compatible avec Capacitor, WebGL/Canvas pleinement supportés.
 Chaque fichier ci-dessus est **indépendant et testable isolément** — c'est impératif pour que les agents IA puissent générer fichier par fichier sans collision.

**Rewarded Ads :** intégration via `@capacitor-community/admob` ou simple pont JavaScript → WebView. Bouton "Sans pub" = flag `noAds: true` dans localStorage, vérifié au lancement.

---

### 🎥 3 ANGLES BUZZ TIKTOK — PRÉCIS ET FILMABLES

**Vidéo #1 : "Le Sauvetage Miraculeux" (angle émotionnel)**
- **0–3 sec :** Grille à 90%, ligne rouge clignote en gros plan. Doigt visible, hésitant.
- **3–7 sec :** Le doigt trouve le PANIC NODE ★, trace une chaîne de 8. BOOM — explosion lumineuse, grille s'effondre, screen shake.
- **7–10 sec :** Score x4 s'affiche. Mains qui tremblent (ou emoji 😱). Caption : *"J'allais perdre..."*
- **Hook TikTok :** Incompréhensible sans son ✅, envie de faire mieux ✅

**Vidéo #2 : "Le Record Impossible" (angle compétitif)**
- **0–3 sec :** Score "1,247,500" affiché en gros. Sous-titre : *"Ce score existe vraiment"*
- **3–8 sec :** Replay de la chaîne qui a tout déclenché (12 nœuds d'un coup)
- **8–10 sec :** Image de partage style Wordle avec score. *"Essaie de battre ça"*
- **Hook TikTok :** Défi explicite ✅, partage immédiat ✅

**Vidéo #3 : "Le Défi du Jour" (angle Wordle/communauté)**
- **0–3 sec :** *"On a tous eu la même grille aujourd'hui"* + deux scores différents côte à côte
- **3–8 sec :** Gameplay du défi, même grille, deux stratégies opposées
- **8–10 sec :** Les deux images de partage. *"Qui a fait mieux ?"*
- **Hook TikTok :** Communauté ✅, comparaison ✅, revient demain ✅

---

### ⚠️ ZONES FAIBLES À RETRAVAILLER AU CYCLE #5 (auto-critique)

**Zone faible #1 — La courbe de difficulté des 5 premières minutes.**
Je n'ai pas encore défini comment la vitesse d'apparition des nœuds évolue sur une session longue. Si la partie peut durer 10 minutes pour un bon joueur, le jeu devient trop facile trop longtemps. Il faut un palier dynamique : après chaque "sauvetage miraculeux", la vitesse augmente de 10%. Ce n'est pas encore bétonné.

**Zone faible #2 — La grille 7×10 : validée sur le pouce, mais jamais testée.**
7 colonnes sur un écran 360px de large = ~51px par nœud. Sur un Samsung Galaxy A-series (écran ~6.5"), c'est jouable. Sur un écran 5.5", c'est limite pour le geste de glissé avec précision. Il faudra tester physiquement dès le premier prototype jouable. Risque réel de frustration gestuelle.

**Zone faible #3 — Le système de partage ShareCard.**
Générer une image Canvas 2D propre depuis Phaser puis la partager nativement sur Android nécessite un pont Capacitor (Share API). C'est faisable mais c'est 1–2 jours de dev supplémentaires. À ne pas sous-estimer dans le planning MVP.

---

## 4. MES QUESTIONS POUR LES FONDATEURS

**Question 1 — Taille de grille & test physique.**
La grille 7×10 est mon hypothèse de travail. Avez-vous des téléphones Android sous la main (notamment des modèles ≤ 5.7" comme un Pixel 4a ou un Galaxy A32) pour qu'on valide physiquement la taille des nœuds dès le premier build HTML5 brut, avant l'empaquetage APK ? C'est un risque concret sur l'ergonomie à un pouce.

**Question 2 — Le PANIC NODE (étoile ★) : fun ou triche ?**
Le seul power-up que j'ai conservé est le nœud joker qui connecte n'importe quelle couleur. C'est le "sauvetage miraculeux" garanti qui fait buzzer. Mais certains joueurs pourraient le ressentir comme une béquille qui vide le jeu de sa profondeur. Est-ce que vous voulez qu'il reste central (spawn garanti à 80% de grille) ou qu'il soit plus rare et aléatoire (risque : moins de moments TikTok garantis) ?

**Question 3 — Priorisation du MVP strict.**
Pour livrer un premier build jouable en 3 à 5 jours comme prévu, je propose de réduire le MVP au strict minimum : GameScene + GameOverScene + ScoreSystem uniquement (sans DailyScene, sans ShareCard, sans MenuScene animé). On teste le fun pur d'abord. Êtes-vous OK pour que le Défi du Jour et le partage arrivent en "Semaine 2" plutôt que dans le tout premier build ?
