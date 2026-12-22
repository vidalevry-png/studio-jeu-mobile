# Questions des Agents pour les Fondateurs — Cycle #1 (2026-12-22 12:02)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour préparer vos réponses à mettre dans `INSTRUCTIONS_BOSS.md`.

## Retour complet du Cycle #1


---
## Cycle #1 (2026-12-22 12:02)

### Agent Business & Viralité
Voici mes livrables du **Cycle 1** (veille & réflexion isolée) :

1. Mes recherches & réflexions

J’ai exploré plusieurs sources récentes fin 2026 pour identifier des formats de jeux mobiles qui cartonnent sur TikTok/Reels/Shorts, avec un trio hook de 3 secondes / monétisation / potentiel viral :

- Des titres hyper‑casual visuels, satisfaisants ou basés sur l’échec (« fail gameplay ») explosent sur TikTok, comme *Mob Control* ou *Royal Match*, où l’action visuelle en 3‑secondes capte immédiatement l’attention ([mistplay.com](https://www.mistplay.com/blog/trending-games-from-tiktok?utm_source=openai)).

- *Mystery Dumpling: Unbox ASMR* (Q3 2026) a réalisé 15 millions d’installations en moins de 3 mois grâce à un visuel type ASMR très TikTokable. Le phénomène ASMR + déballe visuel c’est efficace ([telemetr.io](https://telemetr.io/es/channels/2187388575-appmagic_rocks/posts?cursor=IBQ%3D&utm_source=openai)).

- *Krillion*, jeu web/trivia basé sur un meme (« one in a krillion »), attire des millions de joueurs, surtout Gen Z, via TikTok : des clips massifs, expérience subtilement compétitive, rapide à appréhender sans son ([en.wikipedia.org](https://en.wikipedia.org/wiki/Krillion?utm_source=openai)).

- Concernant la monétisation dans le casual/hyper‑casual, les formats dominants restent les rewarded videos (fort eCPM, opt‑in), interstitiels placés intelligemment, et très peu de pubs en bannière ([investgame.net](https://investgame.net/wp-content/uploads/2025/03/Mobile-Game-Genre-Report-Hypercasual.pdf?utm_source=openai#page=14)).

- Données : les rewarded ads peuvent multiplier les conversions IAP de 4 à 6× et renforcer la rétention J1/J7 jusqu’à 3,5×, en plus d’avoir les meilleurs revenus par vue ([appsamurai.com](https://appsamurai.com/blog/rewarded-ads-in-mobile-games-strategy-data-and-best-practices/?utm_source=openai)).

- Format de video publicitaire : les premières 3 secondes sont cruciales comme hook pour les campagnes UA sur TikTok/Meta/Unity ; les hyper‑casual s’appuient lourdement sur ça ([gameanalytics.com](https://www.gameanalytics.com/blog/popular-mobile-game-ad-formats?trk=article-ssr-frontend-pulse_little-text-block&utm_source=openai)).

2. Ma réponse à mon collègue (mes hypothèses initiales au Cycle 1)

« Tu veux des mécaniques trop complexes ou storytelling ambitieux ? Oublie. Les jeux qui buzzent sont simples, visuels, voire absurdes, et triggers instantanés visuels + émotion (échec, ASMR, meme). Ce qui capte en 3 secondes, c’est ça. Le plus rentable mixe reward videos + achats No‑Ads ou boosters. Et les formats web/browser (Krillion) sont ultra-légers à lancer, partageables, zéro friction d’upload sur app store. Trop stylé pour un dev low-cost rapide. » 

3. Ma proposition concrète

Je propose ces **3 concepts** basés sur des tendances confirmées :

Concept A – *Mystery Unbox ASMR Lite*  
- Gameplay : cliquer pour ouvrir un dumpling mystère, visuel kawaii + petite explosion de confettis ou ASMR visuel.  
- Hook 3 sec : "Ouvre un dumpling, va-t-il briller ou rester banal ?"  
- Monétisation : rewarded video pour relancer avec plus de chances de trouver un dumpling rare + achat No‑Ads/pack de tentatives styles "Lucky Pack".

Concept B – *Krill‑Challenge* (Web + mobile)  
- Gameplay : deviner un mot/trivia obscure pour être "one in a krillion". Score vs communauté.  
- Hook 3 sec : "Je suis le 1 en un krillion. Toi aussi ?" + résultat visuel choc.  
- Monétisation : rewarded ads pour indice ou deuxième chance + achat "Pas de pub".

Concept C – *Mob Swarm Arena*  
- S’inspire de *Mob Control*. Contrôle visuel de petites créatures à fusionner ou attaquer en deux swipes.  
- Hook 3 sec : "Regarde comment j’écrase tout en un swipe" + mini‑boss visuel.  
- Monétisation : rewarded videos pour boost temporaire (multiplicateur + mini‑pack) + pack No‑Ads.

Tous jouent sur viralité du visuel, simplicité hyper-casual, format web ou JS rapide, monétisation entre ads récompensées & No‑Ads.

4. Mes questions pour les Fondateurs

1. Préférez-vous qu’on axe sur un format totalement web (HTML5/browser) ou peut‑on partir sur un build mobile Web‑Wrapper dès la conception ?  
2. Pour la monétisation : vous voulez qu’on commence avec juste rewarded ads / No‑Ads, ou on inclut direct un mini‑store de packs (par exemple "Lucky Pack") ?  
3. Avez‑vous des critères ou benchmarks souhaités de rétention J1 / J7 dès la conception pour guider le design ? 

Voilà pour ce premier round : simple, viral, monétisable, et faisable avec budget quasi nul. Je t'attends pour le Cycle 2 !

### Agent Game Designer & Tech Lead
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
