

---
## Cycle #1 (2026-12-22 12:02)
Je vais faire plusieurs recherches en parallèle pour m'inspirer des meilleures mécaniques du moment.
Très bien. J'ai de quoi construire une analyse solide. Voici mon rapport de Cycle 1.

---

# 🎮 Agent Game Designer & Tech Lead — Cycle 1 : Veille Isolée

---

## 1. Mes Recherches & Réflexions

La veille me confirme plusieurs vérités fondamentales que je veux garder en tête comme boussole :

**Ce qui fait buzzer sur TikTok** (source Mistplay & everything-pr.com) :
- 
Les mécaniques visuellement satisfaisantes (merger, trier, multiplier), le "fail gameplay" qui donne envie au spectateur de jouer mieux, et les boucles rapides et répétitives — voilà exactement ce qui performe sur TikTok.

- 
Les jeux indés vont viral sur TikTok quand le jeu lui-même produit des clips dignes d'être partagés — et les hits intègrent le clip dans le jeu lui-même : des moments drôles ou partageables, sans aucune compétence de montage requise.


**Ce qui rend un jeu addictif** :
- 
Un jeu hyper-casual est une app légère construite autour d'une mécanique qu'un joueur comprend en trois secondes. Pas de tutoriel, pas de compte, pas de meta layer à apprendre. Les sessions sont courtes, l'échec arrive vite, et la boucle redémarre avant que quiconque ait le temps de décider d'arrêter.

- 
Les jeux qu'on ne peut littéralement pas poser sont ceux avec le cycle de récompense le plus court : une main de poker toutes les quelques secondes (Balatro), un run complet en 30 minutes (Vampire Survivors), trois secondes du crash au restart (Subway Surfers).

- 
Les jeux mobiles addictifs activent plusieurs moteurs comportementaux à la fois : accomplissement via des boucles de maîtrise, ownership via des collections, influence sociale via la compétition entre amis, et imprévisibilité via des récompenses aléatoires.


**Ce qui est rapide à coder en HTML5** :
- 
Les jeux hyper-casual sont particulièrement bien adaptés au développement en HTML5, rendant les prototypes web-friendly et parfaits pour un déploiement rapide.

- 
Une stack type pour ce genre de jeu : un full-stack dev, 2 artistes 2D, un animateur — tech stack : Cocos2D, HTML5, JavaScript.
 En mini-studio à 2, on peut réduire ça drastiquement avec des assets minimalistes.

**Ma conviction centrale :** 
Écrire le brief tient en une phrase, c'est le piège — tout le monde peut écrire la phrase, presque personne ne sait construire les 3 secondes qui font que ça marche.
 C'est là que je dois apporter de la valeur.

---

## 2. Ma Réponse à mon Collègue (Hypothèses Initiales — Cycle 1)

Je ne vois pas encore le travail de l'Agent Business, mais je peux déjà poser mes hypothèses défensives :

⚠️ **Ce que je vais probablement devoir contrebalancer :**
- Une tentation de copier-coller Suika Game ou un endless runner déjà vu 100 fois
- Une envie de bourrer l'écran de pubs interstitielles toutes les 30 secondes qui détruisent le game feel
- Un scope trop large ("et si on ajoutait un système de personnages, des saisons, un chat intégré…")

🛡️ **Mon credo pour ce projet :**
> *Une mécanique. Un pouce. Trois secondes pour comprendre. Vingt minutes pour ne plus pouvoir s'arrêter.*

La monetisation doit être **organique au game feel** : la pub récompensée ne doit jamais interrompre le flow, elle doit être proposée au moment exact où le joueur *veut* une seconde chance. C'est un design choice, pas un afterthought business.

---

## 3. Ma Proposition Concrète : 3 Concepts

---

### 🎯 Concept A — **"CHAIN PANIC"**
*Timing × Score Chain × Satisfaction visuelle*

**Core Loop :**
Des formes colorées tombent en flux continu depuis le haut de l'écran. Le joueur tape une forme, et si elle correspond à la forme suivante (couleur OU type, au choix), c'est un **CHAIN** : combo visuel explosif, son satisfaisant, score x2, x3, x4... Si tu rates ou touches la mauvaise, le combo explose et repart à zéro. Pas de vie. Pas de game over. Juste : *peux-tu battre ton record de chain ?*

**Pourquoi c'est addictif :**
- Le danger constant de rompre le combo = tension de Candy Crush sans le côté paywall
- 
Les mécaniques de tap/timing requièrent que les joueurs touchent l'écran à des moments précis — c'est la fondation de nombreux jeux hyper-casual parce que c'est intuitif et réactif sur mobile.

- Le score visible + le combo visible = **clip TikTok parfait** (on voit le x12 exploser à l'écran)
- La règle des 3 secondes : on comprend sans son, on voit immédiatement l'enjeu

**Twist "âme" :** Le feedback visuel est intentionnellement satisfaisant — shockwave, couleurs qui se propagent en cascade. On vise le côté ASMR-gaming, pas l'arcade froide.

**Faisabilité HTML5/JS :**
- Pas de physique complexe, juste un spawner de formes + détection de tap + logique de combo
- Un Canvas 2D suffit (Phaser.js ou vanilla JS)
- **Estimation : 3-5 jours** pour un prototype jouable. Assets : formes géométriques uniquement.

---

### 🌊 Concept B — **"BALANCE OR DIE"**
*Physics one-thumb × Score croissant × Moments viraux naturels*

**Core Loop :**
Un personnage minimaliste (bonhomme, tour, créature) **empile des objets** qui arrivent aléatoirement depuis les côtés. Le joueur incline la pile gauche/droite
