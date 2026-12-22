# Questions des Agents pour les Fondateurs — Cycle #5 (2026-12-22 12:52)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour préparer vos réponses à mettre dans `INSTRUCTIONS_BOSS.md`.

## Retour complet du Cycle #5


---
## Cycle #5 (2026-12-22 12:52)

### Agent Business & Viralité
### Analyse Critique et Recommandations

**Failles à Adresser :**

1. **Ombre Marketing sur TikTok :**
   - **Faiblesse :** Les vidéos TikTok doivent captiver en 3 secondes. Si la tension n’est pas immédiatement palpable, on perd 50 % des potentiels spectateurs dès les premières secondes. Sans un "wow moment" ultra-visuel dans ce laps de temps, l’engagement chutera.
   - **Recommandation :** Ajoutez un élément unique qui explose ou change drastiquement la grille dès le départ. Utilisez un flash ou un changement de couleur rapide lorsque la ligne rouge approche.

2. **Compréhension des Joueurs :**
   - **Faiblesse :** Si un joueur doit comprendre les mécaniques dans les 5 secondes sans tutoriel, 20 % des utilisateurs risquent de quitter par manque de clarté, surtout si la conception des nœuds n’est pas immédiatement intuitive.
   - **Recommandation :** Intégrez une mini-démo de 5 secondes en ouverture où le joueur voit un SNAP réussi sans action de sa part pour comprendre immédiatement ce qu’il doit faire.

**Plan Concret de TikTok :**

1. **Vidéo #1 : "DANGER IMMINENT"**
   - **0–2 sec :** Zoom rapide sur la grille avec la ligne rouge clignotante. 
   - **3–5 sec :** Doigt traçant 10 nœuds en une fraction de seconde, écran qui vibre avec une explosion lumineuse.
   - **6–10 sec :** Score qui monte en flèche, voix off ou texte à l’écran : "Peux-tu survivre aussi ?"

2. **Vidéo #2 : "LE SNAP PARFAIT"**
   - **0–2 sec :** Score élevé flashant à l’écran avec un logo TikTok dessus.
   - **3–7 sec :** Un écran de jeu super rapide montrant une exécution parfaite sur la grille.
   - **8–10 sec :** Commentaire texte : "Essaye ce SNAP pour battre mon record."

3. **Vidéo #3 : "LE DÉFI DU JOUR"**
   - **0–2 sec :** Montrez la grille du jour avec chrono en rapide décompte.
   - **3–8 sec :** Deux stratégies opposées par deux joueurs apparaissent simultanément.
   - **9–10 sec :** Texte : "Quelle est votre stratégie ?"

**Axes Techniques et Gameplay :**

1. **Mécanique de Chute :**
   - **Recommandation :** Les nœuds **tombent par le haut**. Cela imite Tetris, une mécanique bien connue, favorisant un sentiment d'urgence et une envie de "nettoyage" qui est engageante.

2. **Règles de Geste:**
   - **Recommandation :** Minimum de **3 nœuds** pour un SNAP, connexions **uniquement orthogonales**. Cela simplifie et accélère le gameplay.

3. **Courbe de Difficulté :**
   - **Dynamique :** Après chaque "sauvetage miraculeux", augmentez la vitesse d’apparition des nœuds de 15 % toutes les 20 secondes. Cela garantit une montée en tension constante.

**Planification Metricale pour le Playtest :**

1. **Rétention Jour 1/7 :**
   - **Objectif J1 :** 40 %
   - **Objectif J7 :** 15 %

2. **Clics sur Rewarded Ads :**
   - **Target :** Taux de participation à 5 %

---

**Prochaine Étapes :**
- Intégrer ces recommandations dans la spec finale pour soutenir au maximum l'objectif de viralité et de rétention. Gardez les vidéos TikTok prêtes pour être filmées dès la finalisation du MVP. Priorisez l'ajustement de la courbe de difficulté comme point critique avant le lancement du cycle de code.

### Agent Game Designer & Tech Lead
**ACCUSÉ DE RÉCEPTION — Instructions Fondateurs Cycle #5 ✅**
Nicolas & co, bien reçu sur tous les arbitrages : grille 6×8, PANIC NODE conditionnel (6+ nœuds OU sauvetage à 80 %), MVP strict 3–5 jours (GameScene + GameOverScene + ScoreSystem uniquement), stack Phaser 3 + Capacitor verrouillée, 100 % organique TikTok. Je tranche maintenant les 3 questions ouvertes avant de livrer la spec finale.

---

# 🎮 AGENT GAME DESIGNER — CYCLE #5 : SPEC FINALE AVANT CODE

---

## 1. MES RECHERCHES & RÉFLEXIONS

**Sur la rétention puzzle mobile (benchmarks réels 2025-2026) :**


Les jeux puzzle retiennent environ **31,85 % en Jour 1 et 12,18 % en Jour 7**
, ce qui est bien au-dessus de la moyenne tous genres confondus. 
La médiane tous genres en J7 est en réalité de **3,42 à 3,94 %** seulement, et 75 % des jeux trackés tombent sous les 3 % à J28.
 Conclusion directe : notre cible réaliste pour CHAIN PANIC : SNAP est **D1 ≈ 28–32 %, D7 ≈ 10–12 %** — les objectifs annoncés par l'Agent Business (40 % J1 / 15 % J7) sont franchement optimistes pour un jeu inconnu sans budget UA, même si 
certaines sources placent les casual puzzle jusqu'à 30–40 % en D1 et 10–20 % en D7 pour les top performers.
 On peut viser le haut de la fourchette, mais il faut être honnête.

**Sur la stack technique Phaser 3 + Capacitor :**


Capacitor enveloppe le jeu Phaser dans un conteneur natif, conservant chaque ligne de code intact, et le jeu tourne dans une WebView Chrome-based sur Android.
 Point critique souvent sous-estimé : 
si on utilise Cordova ou Capacitor pour passer en natif, on est dans une WebView lente ; en PWA on récupère Chrome comme moteur.
 Pour notre cas (APK/AAB Google Play), Capacitor reste le bon choix car 
les WebViews mobiles modernes supportent WebGL et font tourner les jeux Phaser sans problème.


**Sur le game feel des mécaniques de chaîne :**

J'ai regardé des jeux comparables. Ce qui ressort : 
connecter des éléments voisins de même couleur et fermer un chemin efface le groupe, crée de l'espace pour de nouvelles pièces et ajoute au score
 — c'est exactement notre core loop. L'insight de design le plus précieux que j'ai trouvé vient d'un designer qui décrit sa recherche d'une mécanique plus profonde : 
"J'ai vu le schéma de déverrouillage de téléphone, boom, c'est ma mécanique — et si chaque pièce couverte dans la chaîne se déplaçait ? J'ai essayé, et ça a fonctionné étonnamment bien."
 Notre glissé de pouce est dans le même esprit : il doit se sentir comme un geste naturel, pas comme un clic répété.

---

## 2. MA RÉPONSE FRONTALE À L'AGENT BUSINESS

Collègue, globalement tes angles TikTok sont solides, mais j'ai 4 désaccords directs à soulever avant qu'on verrouille :

**❌ Désaccord #1 — La chute par le haut (Tetris)**
Tu recommandes que les nœuds "tombent par le haut" parce que ça "imite Tetris". C'est une erreur de raisonnement. Tetris fonctionne parce que le joueur CONTRÔLE la pièce qui tombe. Ici on n'a pas ce contrôle : si les nœuds tombent par le haut, le joueur les subit passivement et ne peut rien anticiper en bas de l'écran pendant qu'il trace sa chaîne. Les Fondateurs ont tranché pour la **pression spatiale** (grille qui monte), pas pour la chute Tetris. Je maintiens : **les lignes poussent par le bas.** Voici pourquoi c'est supérieur :
- Le danger monte visuellement vers le haut, là où le joueur lit l'écran → plus lisible en 3 secondes sur TikTok.
- Le joueur peut VOIR venir le danger et préparer sa prochaine chaîne → tension anticipée, pas punition aveugle.
- La ligne rouge de danger est en haut, fixe → repère visuel constant, pas d'animation à tracker.

**❌ Désaccord #2 — 15 % d'accélération après chaque sauvetage**
Augmenter la vitesse de 15 % après CHAQUE sauvetage miraculeux est une punition déguisée. Le joueur vient de faire quelque chose de beau (chaîne longue), et on l'écrase immédiatement. C'est le game design qui déteste ses joueurs. Je propose une courbe bien plus chirurgicale (voir Section 3).

**❌ Désaccord #3 — La mini-démo de 5 secondes en ouverture**
L'idée d'une démo auto-jouée au démarrage est un tutoriel déguisé. Les Fondateurs ont dit : comprendre en **5 secondes sans lire une seule phrase**. Une démo rajouterait un écran de plus avant le fun. La réponse à ce problème est dans le DESIGN du premier état de grille, pas dans une cinématique. Je détaille ça en Section 3.

**✅ Accord sur les 3 concepts TikTok**
Tes 3 angles sont bons dans l'ensemble. Je les affine pour les rendre plus précis et actionnables en Section 3.

---

## 3. MA PROPOSITION CONCRÈTE — SPEC FINALE V1 (PRÊTE À CODER)

### 🔴 TRANCHE #1 : LES 3 QUESTIONS OUVERTES (RÉPONSES DÉFINITIVES)

---

**Q1 — Les nœuds poussent-ils par le bas ou tombent-ils par le haut ?**

**→ DÉCISION : LES LIGNES POUSSENT PAR LE BAS.**

Mécanisme exact : toutes les X secondes (selon le palier de difficulté), **une nouvelle ligne de nœuds colorés aléatoires apparaît en bas de grille et fait monter toute la grille d'un cran**. La grille monte vers la ligne de danger rouge en haut. Raisons :
1. **Lisibilité TikTok immédiate** : n'importe qui voit la grille monter vers le rouge et comprend le danger sans explication.
2. **Zone de jeu stable** : le joueur glisse son pouce sur la partie basse de la grille (zone fraîchement arrivée) pendant que le danger accumule en haut. Zone d'action ≠ zone de danger = tension cognitive naturelle.
3. **Différenciation de Tetris** : dans Tetris, tu subis la gravité. Dans SNAP, c'est la grille qui monte vers TOI. Psychologiquement inverse et plus stressant.

---

**Q2 — Minimum de nœuds pour un SNAP ? Diagonales autorisées ?**

**→ DÉCISION : MINIMUM 3 NŒUDS, CONNEXIONS ORTHOGONALES UNIQUEMENT (haut/bas/gauche/droite).**

Pas de diagonales. Voici l'arbitrage argumenté :

| Option | Pour | Contre |
|---|---|---|
| Min 2 nœuds | Plus de SNAPs possibles | Trop facile, zéro tension, grille se vide trop vite |
| **Min 3 nœuds ✅** | Seuil accessible, force à chercher, maintient la tension | — |
| Min 4 nœuds | Plus stratégique | Frustrant en début de partie, trop dur à trouver sous stress |
| Diagonales ON | Plus de combos | La grille 6×8 avec diagonales est un chaos visuel sur petit écran. L'œil ne suit plus le doigt. |

Le minimum à **3 nœuds** est le sweet spot confirmé par Two Dots, Dots & Co et tous les jeux de chaîne qui ont survécu. C'est assez pour nécessiter une recherche visuelle, pas assez pour bloquer le joueur en mode panique.

---

**Q3 — Courbe de difficulté : formule exacte d'accélération**

**→ DÉCISION : ACCÉLÉRATION PAR PALIERS FIXES, BASÉE SUR LE SCORE (pas le temps, pas les sauvetages)**

Voici la formule verrouillée :

```
Vitesse de poussée (intervalle entre chaque nouvelle ligne) :

PALIER 1 — Score 0 à 500 pts        → 1 ligne toutes les 6 secondes
PALIER 2 — Score 500 à 1500 pts     → 1 ligne toutes les 4,5 secondes
PALIER 3 — Score 1500 à 3000 pts    → 1 ligne toutes les 3 secondes
PALIER 4 — Score 3000 à 5000 pts    → 1 ligne toutes les 2 secondes
PALIER 5 — Score 5000+              → 1 ligne toutes les 1,5 secondes (VITESSE MAX, ne descend plus)
```

**Pourquoi basé sur le score et non le temps ?**
- Si un joueur est mauvais et n'enchaîne pas, il reste en Palier 1 longtemps → la difficulté s'adapte à son niveau naturellement.
- Si un joueur est fort et fait des chaînes de 7+, il monte vite en score → la difficulté s'emballe, créant exactement le "PANIC" voulu.
- Cela découple complètement la durée de partie de l'horloge : **une partie dure entre 45 secondes (mauvais joueur en Palier 2) et 2 minutes 30 max (bon joueur qui finit en Palier 5)** — exactement dans la cible des Fondateurs.

**Le sauvetage miraculeux (moment TikTok) :**
- Se déclenche naturellement quand la grille est à **80 % de remplissage** : la ligne rouge se met à **clignoter en rouge vif pulsant** (2 Hz, inévitable même sans le son).
- C'est là qu'apparaît le **PANIC NODE (★)** si le joueur l'a mérité (chaîne de 6+ dans la partie en cours).
- Quand le joueur réussit un SNAP de 5+ nœuds dans cet état de panique, déclenchement : screen shake 300ms + burst de particules néon + son "SNAP!" grave et satisfaisant + la grille redescend de 2 lignes → **C'EST CE MOMENT QUE L'ON FILME POUR TIKTOK.**

---

### 🔵 TRANCHE #2 : SPEC TECHNIQUE MODULAIRE (PRÊTE À CODER FICHIER PAR FICHIER)

```
chain-panic-snap/
│
├── index.html                    ← coquille HTML minimale (pas de logique)
├── capacitor.config.ts           ← config Capacitor (appId, appName, webDir)
│
├── src/
│   ├── main.js                   ← init Phaser.Game, config (800×600 ou auto-scale)
│   │
│   ├── scenes/
│   │   ├── BootScene.js          ← preload assets (spritesheet nœuds, sons, fonts)
│   │   ├── GameScene.js          ← [MVP] logique grille, geste, score, pression spatiale
│   │   └── GameOverScene.js      ← [MVP] score final, bouton Rejouer, emplacement Rewarded Ad
│   │
│   ├── systems/
│   │   ├── GridSystem.js         ← création/maj grille 6×8, spawn nouvelles lignes par le bas
│   │   ├── ChainSystem.js        ← détection geste (pointerdown→move→up), validation 3+ ortho
│   │   ├── ScoreSystem.js        ← calcul score, paliers de difficulté, multiplicateurs combo
│   │   └── PanicSystem.js        ← détection seuil 80%, trigger PANIC NODE, screen shake
│   │
│   ├── config/
│   │   └── GameConfig.js         ← TOUTES les constantes (couleurs HEX, vitesses paliers,
│   │                                seuils, taille grille) — 1 seul fichier à toucher pour
│   │                                rebalancer
│   │
│   └── utils/
│       ├── SeedRandom.js         ← générateur pseudo-aléatoire seedé (pour défi du jour V2)
│       └── ShareCard.js          ← [SEMAINE 2] génération canvas PNG score partageable
│
└── android/                      ← généré par Capacitor (ne pas toucher manuellement)
```

**Règle d'or pour les agents IA qui coderont :** chaque fichier dans `systems/` est **indépendant** et ne connaît pas les autres. `GameScene.js` les orchestre comme un chef d'orchestre. Zero import circulaire. `GameConfig.js` est la seule source de vérité pour tous les chiffres.

---

### 🟡 TRANCHE #3 : PARCOURS JOUEUR — LES 3 ÉCRANS MVP

**Écran 1 — BootScene (< 1 seconde visible)**
Fond noir, logo "CHAIN PANIC : SNAP" en néon cyan qui pulse une fois, barre de chargement minimaliste. Pas de menu, pas d'option : **la partie démarre automatiquement après le preload.** Zéro friction.

**Écran 2 — GameScene (le jeu)**
- Grille 6×8 centrée verticalement, marges latérales confortables pour le pouce.
- En bas de grille : **3 nœuds de couleurs distinctes déjà pré-chainables** dès la première seconde (état initial soigneusement choisi pour que n'importe quel joueur comprenne en glissant son doigt → c'est ici que se joue l'onboarding sans tutoriel).
- Score en haut à droite, petit et discret.
- Ligne rouge en haut, fixe.
- Pas de bouton pause dans le MVP.

**Écran 3 — GameOverScene**
- Fond : capture figée de la grille ayant provoqué la mort, filtrée en blur/sombre.
- Score en gros, néon blanc pulsant 1 fois.
- 2 boutons UNIQUEMENT :
  - **"REJOUER"** (gros, vert néon) → revient à GameScene en 0,3s.
  - **"[📺 +1 CHANCE]"** (plus petit, jaune doré) → Rewarded Ad → si validée, grille redescend de 3 lignes, partie reprend.
- Emplacement **"🚫 SANS PUB"** prévu mais **invisible dans le MVP** (variable `NO_ADS_PURCHASED = false` dans GameConfig.js).

---

### 🟣 TRANCHE #4 : PLAN TIKTOK AFFINÉ (3 VIDÉOS ACTIONNABLES)

Je reprends les 3 concepts de l'Agent Business et je les rends filmables concrètement.

**Vidéo #1 — "LA GRILLE QUI MONTE" (concept de base, compréhension immédiate)**
- **0–2 sec :** Grille filmée en plan large, ON VOIT la ligne rouge en haut. Les nœuds remontent visiblement. Pas de voix. Silence ou beat tendu.
- **3–5 sec :** Doigt trace une chaîne de 8 nœuds orange en 1,5 seconde. Screen shake. Explosion. La grille redescend.
- **6–10 sec :** Score +480 en gros à l'écran. Texte overlay : **"TU PEUX FAIRE MIEUX ?"** Fin abrupte.
- **Ce qu'on voit en 3 secondes sans le son :** une grille qui monte vers un danger rouge. Universel.

**Vidéo #2 — "LE SAUVETAGE IMPOSSIBLE" (moment émotionnel, viral)**
- **0–1 sec :** La grille est à 95 % remplie. Ligne rouge qui clignote fort. Aucun SNAP évident visible.
- **2–3 sec :** Le joueur cherche, hésite (on voit le doigt hésiter). Tension maximale.
- **4–6 sec :** Il trouve une chaîne de 7, trace en diagonale du bas vers le haut, PANIC NODE s'allume, explosion massive de particules cyan.
- **7–10 sec :** La grille redescend de 2 lignes. Score : +1200. Texte : **"COMMENT ?!"**
- **Ce qu'on voit en 3 secondes :** une grille presque morte. L'émotion est universelle.

**Vidéo #3 — "DÉFI DU JOUR — MÊME GRILLE, SCORES DIFFÉRENTS" (rétention + comparaison sociale)**
- **0–2 sec :** Texte fixe "DÉFI DU JOUR — 22 DÉC" sur fond noir avec la grille du jour visible.
- **3–6 sec :** Deux tentatives en split-screen (ou montage rapide) : une qui fait 800 pts, une qui fait 3400 pts avec exactement la même grille de départ.
- **7–10 sec :** Texte : **"TOI T'AS FAIT COMBIEN ?"** → appel à commenter son score.
- **Pourquoi ça marche :** le seed date = tout le monde a la même grille = comparaison sociale directe = commentaires garantis.

---

### ⚠️ LES 2 ZONES FAIBLES QUE JE POINTE MOI-MÊME (à retravailler au Cycle #6 pendant le code)

**Zone faible #1 — La première ligne de nœuds**
Le premier état de la grille est **CRITIQUE** pour l'onboarding sans tutoriel. Si la grille démarre avec 3 lignes de nœuds où aucune chaîne évidente de 3 n'est visible, 30 % des joueurs glissent n'importe où, ne comprennent pas ce qu'il s'est passé, et ferment le jeu. Il faudra **handcraft-er le premier état** (pas random) : toujours au moins 2 chaînes de 3 nœuds identiques adjacents visibles dans les 2 premières lignes. À prévoir dans `GridSystem.js` avec un mode `FIRST_GAME_SPAWN = true`.

**Zone faible #2 — Le feedback sonore sans designer son**
On n'a pas de designer son. Les sons "SNAP" et "PANIC" seront des sons synthétiques générés par `Web Audio API` natif (oscillateurs, enveloppes). C'est faisable en JS pur, sans asset externe. Mais si les sons sont mauvais ou absents au premier test sur téléphone, le game feel s'effondre. **C'est à prévoir dès le Jour 1 du code, pas en finition.**

---

## 4. MES QUESTIONS POUR LES FONDATEURS

**Question 1 — Le premier lancement : tutoriel zéro ou guide fantôme ?**
J'ai opté pour un onboarding "par design" (état initial de grille avec 2 chaînes évidentes). Mais une alternative est d'afficher **un seul doigt animé** pendant 2 secondes à la première partie uniquement (un vrai doigt qui trace une chaîne courte, disparaît, puis c'est au joueur). Ça ne ralentit pas les joueurs récurrents (il disparaît au 2ème lancement) mais ça sauve les 30 % qui ne comprendraient pas. **Votre feeling : confiance totale dans le design pur, ou on met ce filet de sécurité minimaliste ?**

**Question 2 — Le Game Over est-il définitif dans le MVP, ou autorise-t-on une Rewarded Ad dès J1 ?**
La Rewarded Ad "seconde chance" est dans la spec. Mais l'intégrer proprement avec un vrai SDK AdMob prend du temps de setup (compte AdMob, test IDs, SDK Capacitor…). **Est-ce qu'on accepte un MVP Day 1 sans pub réelle** (bouton "seconde chance" qui déclenche juste une attente de 5 secondes simulée, remplacée par l'AdMob réel en Semaine 2), ou vous voulez les vraies pubs dès le premier APK de test ?

**Question 3 — Validation physique avant spec code définitive**
Avant que les agents IA commencent à coder fichier par fichier, seriez-vous prêts à faire **un test papier de 5 minutes** ? Je vous propose un protocole : imprimez une grille 6×8 vierge, posez 20 cartons de couleur (4 couleurs × 5 exemplaires) au hasard, et essayez de tracer des chaînes de 3 avec le doigt pendant 1 minute. **Objectif :** valider que le geste "tracer une chaîne sur une petite grille" est naturel sur votre téléphone AVANT qu'on code quoi que ce soit. Ça prend 10 minutes et ça peut éviter une semaine de recodage.
