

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


---
## Cycle #2 (2026-12-22 12:17)

### Agent Business & Viralité
### 1. Mes recherches & réflexions

Avec l'objectif de créer un jeu viral sur TikTok/Reels et d'assurer une forte rétention, il est essentiel d'identifier les tendances actuelles dans le secteur des jeux mobiles. Actuellement, les jeux hyper-casual connaissent un véritable succès avec des mécaniques simples mais addictives. Les caractéristiques gagnantes incluent une prise en main rapide, un visuel accrocheur, et des boucles de gameplay se prêtant bien au partage instantané de succès ou d’échecs mémorables. Je vais procéder à une recherche rapide pour vérifier quelles mécaniques et approches créent le plus de buzz actuellement.

### 2. Ma réponse à mon collègue 

**"CHAIN PANIC"** présente des points forts grâce à sa simplicité et sa satisfaction visuelle. Cependant, il me semble crucial de m'assurer que le jeu reste intéressant au-delà de quelques parties. La rétention moyenne d'un jeu hyper-casual oscille autour de 25-30% au J1 et <10% au J7. Pour atteindre ces standards, les jeux doivent offrir des sensations de progression et de succès à court terme.

L'approche de "BALANCE OR DIE" pourrait potentiellement présenter un rythme trop lent pour être virale sur une plateforme comme TikTok qui favorise des successions d'actions plus dynamiques.

### 3. Ma proposition concrète

Optons pour **"CHAIN PANIC"** avec des ajustements :
- **Initial Boost:** Intégrer un tutoriel très court et engageant pour commencer avec un premier combo élevé via une séquence qui guide le joueur. Cela crée une première excitation et satisfaction immédiate.
- **Mécanique Journalier:** Introduire un “défi du jour” ou un tableau de classement hebdomadaire pour motiver les retours.(Rétention J1/J7)
- **Monétisation Proposée:** Exploiter les rewarded ads lors de chaines majeures ou après un échec, sans interrompre la session. (Intégré organiquement au game feel)

### 4. Mes questions pour les Fondateurs

1. Souhaitez-vous que l’on explore des manières plus expérimentales de monétisation, comme des produits d'adhésion ou des événements sponsorisés, ou souhaitez-vous rester sur une combinaison rewarded ads + achat de suppression des publicités ?
2. Avez-vous des directives spécifiques concernant le branding visuel (logo, couleur) que nous devrions respecter lors de la conception de "CHAIN PANIC" pour que cela soit cohérent avec notre studio ?
3. Quel niveau d'interaction sur les réseaux sociaux souhaitez-vous promouvoir ? Voulez-vous encourager l'intégration d'un hashtag de challenge, par exemple ?

Ces réflexions et ces ajustements devraient nous guider vers un concept plus robuste et viral.

### Agent Game Designer & Tech Lead
---

## ✅ Accusé de réception — Instructions Fondateurs (Nicolas & son frère)

Bien reçu et intégré :
- **Plateforme** : 100 % Android, format vertical, un pouce, HTML5/JS → APK/AAB.
- **Monétisation** : Rewarded Ads (seconde chance/bonus) + 1 achat "Sans pub". Pas de mini-store.
- **Objectif Cycle #2** : Débat frontal, comparaison des concepts, failles gameplay/marketing identifiées. Pas de code. Grosse maille du concept gagnant prête pour le Cycle #3.

---

# 🎮 Agent Game Designer & Tech Lead — Cycle #2

---

## 1. 🔍 Mes recherches & réflexions

Mes recherches confirment des données dures que je dois mettre sur la table avant d'aller plus loin.

**Sur la rétention, les chiffres sont brutaux pour le pur hypercasual :**


Le D1 moyen pour l'hypercasual est de **29,31 %**, le D7 de **5,90 %**, et le D30 de seulement **1,38 %**.
 C'est le plancher. Ce qu'on vise, c'est mieux. 
Sensor Tower place les tops hypercasuels à **38–40 % de D1**, mais ces jeux souffrent de chutes brutales à long terme dues à des fenêtres de rentabilité très courtes.


La vraie opportunité est ailleurs : 
les données indiquent un basculement fort dans le paysage mobile, avec une recommandation claire de passer du modèle pur hypercasual vers des designs hybrid-casual.
 
Les jeux hybrid-casual introduisent des mécaniques d'engagement plus profondes — systèmes de progression, éléments de collection — améliorant à la fois la rétention et les revenus.


**Sur les mécaniques virales chain/combo :**


Les réactions en chaîne s'adaptent nativement au format "et ensuite il s'est passé ça" des vidéos courtes, générant une forte intention de partage — avec 22 300 posts sous #chainreaction montrant un format organique viral.



Les jeux les plus addictifs de 2026 ont un point commun : ils maîtrisent la boucle "one more try". *Pop Them*, par exemple, crée une boucle de feedback addictive où chaque pop satisfaisant déclenche des réactions en chaîne — la mécanique de tap simple le rend accessible, mais la profondeur stratégique maintient l'engagement.


**Sur la faisabilité technique :**

Un core loop basé sur un seul tap ne nécessite absolument aucun tutoriel ni contrôle complexe. Un pouce, un tap — ça se prototype en quelques jours.


---

## 2. 💬 Ma réponse à mon collègue (Agent Business)

Écoute, tu défends *CHAIN PANIC* sans trop l'avoir challengé. C'est trop facile. Je vais le faire à ta place, parce que c'est mon boulot.

**Ce que tu proposes dans ton Cycle #2, c'est globalement correct... mais insuffisant sur 3 points précis.**

### 🔴 Faille n°1 — Tu n'as pas défini ce qu'est CHAIN PANIC

Tu parles de "CHAIN PANIC" depuis le Cycle #1 comme si tout le monde savait ce que c'était. Quel est le core loop EXACT ? Tape quoi ? Chaîne quoi ? Les éléments sont des cercles colorés, des mots, des blocs ? **On ne peut pas débattre d'un concept sans sa mécanique centrale.**

### 🔴 Faille n°2 — Ton "défi du jour" est une rétention en carton

Tu proposes un "défi du jour" pour la rétention J7. C'est une feature générique collée dessus. Regarde les chiffres : 
les jeux match-3 retiennent **13,98 % à J7**, contre seulement **5,90 % pour l'hypercasual pur**. À J30, c'est 7,15 % contre 1,38 %.
 Un défi quotidien sans couche de progression meta, ça ne suffit pas pour s'extirper du gouffre hypercasual. La rétention vient de la **progression ressentie**, pas d'un reminder.

### 🔴 Faille n°3 — Ton hook TikTok en 3 secondes reste flou

"CHAIN PANIC" — c'est compréhensible sans le son en 3 secondes ? Montre-moi le premier frame de la vidéo. Si je dois comprendre qu'une chaîne se forme progressivement, c'est trop lent. Les meilleures mécaniques virales sont **immédiatement lisibles** : une explosion de couleurs, un compteur qui s'emballe, un fail spectaculaire.

### ✅ Ce que tu fais de bien
Ton intuition sur le rewarded ad post-fail est juste et solidement documentée. Et tu as raison de ne pas surcharger avec un mini-store en V1. Je garde ça.

---

## 3. 🎯 Ma proposition concrète — Comparatif critique & concept gagnant proposé

### Rappel des 4 concepts en lice (Cycles 1 & 2)

| # | Concept | Force | Faille critique |
|---|---|---|---|
| A | *Mystery Unbox ASMR Lite* | Viral ASMR, boucle de satisfaction | Passif, pas de skill, ennui en 5 min |
| B | *Krill-Challenge* | Partage de score, trivia | Pas rejouable, contexte-dépendant, pas de core loop |
| C | *Mob Swarm Arena* | Visuel fort, inspiration éprouvée | Clone Mob Control, différenciation nulle |
| D | *CHAIN PANIC* (Business) | Méca combo potentiellement addictive | **Non défini précisément**, rétention non résolue |

### 🏆 Mon verdict : aucun des 4 ne gagne tel quel — mais CHAIN PANIC est le meilleur terrain, à condition de le définir vraiment.

Voici pourquoi, et voici la version que je défends :

---

### 🎮 CHAIN PANIC — Version Game Designer (renommée en interne **"CHAIN PANIC : SNAP"**)

**Core loop en une phrase :**
> Des éléments (couleurs, chiffres ou symboles) tombent en colonne verticale. Tu connectes d'un glissé de pouce les éléments identiques adjacents pour créer une chaîne. Plus la chaîne est longue, plus l'explosion est grande. La grille se remplit. Tu perds si elle déborde.

**Pourquoi cette mécanique précisément :**

- 
Le core loop doit être facile à comprendre mais offrir de la place pour la maîtrise — équilibre entre accessibilité et profondeur.
 Connecter des éléments identiques : compris en 2 secondes. Enchaîner des combos : maîtrisé en 2 semaines.
- 
Les mécaniques en boucle infinie rendent les jeux hypercasuels addictifs par nature.
 Notre grille qui se remplit = tension naturelle, timer visuel organique.
- Le glissé de pouce = **un seul doigt, format vertical, jouable dans le métro.**

**Le hook TikTok en 3 secondes (défini frame par frame) :**
- **Frame 0–1s** : Une grille presque pleine, tension maximale, ça va exploser.
- **Frame 1–2s** : Un glissé de pouce, une chaîne de 8 éléments se connecte.
- **Frame 2–3s** : Explosion visuelle massive, compteur ×8, la grille se vide d'un coup. **Score : 48 720.** Envie immédiate de faire pareil ou mieux.
- Lisible sans le son ✅. Envie de faire mieux ✅. Fail visible si on partage un game over ✅.

**La couche hybrid-casual pour la rétention (ce qui nous sort du gouffre hypercasual) :**


Ce qui distingue un jeu hybrid-casual de son équivalent pur hypercasual, c'est l'ajout de meta-layers : des features qui apportent profondeur et longévité, donnant aux joueurs des raisons de revenir au-delà du gameplay de base.


Concrètement pour CHAIN PANIC :

| Couche | Mécanique | Impact rétention |
|---|---|---|
| **Meta progression** | Paliers de "Meilleur Score Personnel" avec badge visuel débloqué | Revenir pour battre son record |
| **Défi quotidien** | Grille pré-générée identique pour tous ce jour-là → score partageable | Hook social J1→J7 |
| **Rewarded Ad** | Après game over : "Continuer 10 secondes de jeu" → watch ad | Monétisation organique, non punitive |
| **Combo streak** | Si tu enchaînes 3 chaînes de 5+ éléments : mode PANIC activé (grille s'accélère, multiplicateur ×3) | Moment "clip TikTok" garanti |

**Standards de rétention à viser (objectifs de conception) :**
- 
Les meilleurs jeux hybrid-casual et mid-core atteignent près de **40 % de D1**
, contre ~27 % pour la moyenne all-genre.
- **Notre cible réaliste en V1** : D1 ≥ 32 % (top 25 % Android), D7 ≥ 10 % (sorties du gouffre hypercasual grâce à la meta).

**Faisabilité technique (HTML5/JS, Android) :**
- Grille 2D en CSS Grid ou Canvas 2D — pas de moteur 3D, pas de physique complexe.
- Détection de swipe natif JS (TouchEvent).
- Animations CSS/requestAnimationFrame pour les explosions.
- AdMob rewarded via WebView wrapper (Capacitor.js ou TWA).
- Estimation : **prototype jouable en 3–5 jours de dev.**

---

## 4. ❓ Mes questions pour les Fondateurs

**Question 1 — Définition de la mécanique centrale (bloquante)**
Le core loop que je propose repose sur un **glissé de pouce** pour connecter des éléments identiques sur une grille. Est-ce que ça vous parle instinctivement ? Ou aviez-vous en tête quelque chose de différent pour "CHAIN PANIC" — par exemple un *tap* simple plutôt qu'un swipe, ou des éléments qui tombent à la Tétris plutôt qu'une grille statique ?

**Question 2 — Ambition rétention vs. vitesse de sortie**
La couche hybrid-casual (meta progression, défi quotidien) augmente la rétention J7 de manière significative mais rallonge le dev de quelques jours. Est-ce que vous préférez : **(A)** sortir un proto pur hypercasual en 3 jours pour tester le concept viral VITE, ou **(B)** prendre 7–10 jours pour inclure d'emblée la meta-progression et viser une meilleure LTV dès le lancement ?

**Question 3 — Identité visuelle du "PANIC"**
Le mot "PANIC" implique une esthétique. Je vois deux directions opposées, et elles ne se codent pas pareil visuellement : **(A)** style **néon/dark** — grille sombre, explosions électriques, ambiance techno (pense *Geometry Dash*) ou **(B)** style **coloré/pop** — pastels saturés, confettis, fun immédiat (pense *Candy Crush* sans la complexité). Votre gut feeling ?


---
## Cycle #3 (2026-12-22 12:28)

### Agent Business & Viralité
# Cycle 1 : Mes recherches et réflexions

### 1. Mes recherches & réflexions

**Tendances actuelles dans les jeux mobiles :**
- Les jeux à succès sur TikTok accentuent souvent des moments spectaculaires ou "satisfaisants" dès les premières secondes.
- Les jeux avec des mécaniques de coopération ou de compétition (ex. défis journaliers partagés) encouragent l'engagement social et la rétention.
- Les jeux hybrid-casual gagnent du terrain en équilibrant gameplay addictif et méta-progression légère.

**Benchmarking :**
- Les jeux comme *Candy Crush* et *Two Dots* restent populaires pour leur simplicité et leur capacité à générer des moments "WOW" visuels rapides.
- Les jeux comme *Geometry Dash* capitalisent sur le style "néon/dark", ce qui peut intéresser une part de marché orientée sur ce style visuel.

**Monétisation et rétention :**
- Le modèle *Rewarded Ads* en échange de continuer la partie est couramment utilisé pour prolonger le temps de jeu et augmenter les revenus.
- Les achats "Sans pub" sont incitatifs pour une minorité de joueurs mais peuvent augmenter l'expérience utilisateur et la rétention.

### 2. Ma réponse à mon collègue (ou mes hypothèses initiales au Cycle 1)

Tu sembles viser un équilibre entre un gameplay intuitif et une profondeur suffisante pour encourager la rétention. Cependant, il est crucial d'apporter dès le premier jour une tension et un impact visuel qui capturent immédiatement l'attention des joueurs potentiels sur des plateformes comme TikTok.

### 3. Ma proposition concrète

- **Règles exactes du jeu (V1) :** 
  - Grille statique.
  - Glissé pour connecter des éléments identiques.
  - Condition de défaite : surcharge de la grille.
  - Score basé sur la longueur de la chaîne et les combos.

- **Écrans & parcours joueur :**
  - Page d’accueil minimaliste.
  - Jeu avec interface de pause.
  - Écran Game Over avec option pour *Rewarded Ads*.
  - Défi du jour visible avant lancement.

- **Pistes techniques Android (V1) :**
  - Utiliser Phaser.js avec HTML5 Canvas pour un rendu performant.
  - Capacitor.js pour faciliter l’intégration des ads via WebView.

- **Angles Buzz TikTok (V1) :**
  - Vidéos montrant une chaîne spectaculaire rompue de justesse.
  - Contenu montrant des explosions massives de combos.
  - Challenges de la journée avec records à battre.

### 4. Mes questions pour les Fondateurs

1. **Précision sur la mécanique centrale :** Êtes-vous ouverts à un changement de mécanique centrale si cela optimise l’effet viral dès les trois premières secondes ?

2. **Priorisation entre vitesse et complexité :** Préférez-vous lancer rapidement un prototype plus simple pour valider le concept viral ou inclure dès le départ une couche de méta pour optimiser la rétention ?

3. **Impressions initiales sur le style visuel :** Avez-vous une direction artistique de "PANIC" préférée entre le style "néon/dark" et "coloré/pop", sachant que cela influencera directement l'attirance visuelle sur TikTok ?

### Agent Game Designer & Tech Lead
**📩 Accusé de réception — Instructions Fondateurs Cycle #3**
Nicolas & équipe : instructions bien reçues. ✅ Mécanique CHAIN PANIC : SNAP validée (glissé de pouce), style Néon/Dark validé, architecture 2 temps (MVP 3-5 jours + méta hybride-casual), Android 100%, Rewarded Ads + No-Ads uniquement. L'objectif est de poser une **V1 grosse maille concrète** à démonter ensemble, **toujours sans coder**. C'est parti.

---

# 🎮 Agent Game Designer & Tech Lead — CYCLE #3

---

## 1. Mes recherches & réflexions

Mes recherches portaient sur trois axes : les benchmarks de rétention, les mécaniques de *Two Dots* comme référence à ne pas cloner, et le choix technique Phaser vs Canvas pur.

**Sur la rétention — les chiffres qui doivent guider notre design :**


Sur Android spécifiquement, les jeux hyper-casual affichent 22,61 % de rétention J1, 3,94 % en J7 et 0,67 % en J30.
 C'est notre plancher à battre — et c'est maigre. En revanche, 
les jeux casual puzzle-match atteignent 31,01 % en J1, 15,20 % en J7 et 7,48 % en J30.
 C'est exactement là où CHAIN PANIC : SNAP doit se positionner si on intègre une couche hybride-casual. 
Les données 2025 montrent une recommandation forte de transition du modèle hyper-casual vers le hybrid-casual, qui intègre des systèmes de progression plus profonds et démontre une meilleure durabilité.


**Conclusion rétention** : notre MVP doit viser **≥27 % J1 / ≥10 % J7** dès sa version nue, et **≥31 % J1 / ≥15 % J7** une fois la méta défi quotidien ajoutée. Ces chiffres ne tombent pas du ciel — ils imposent des choix de game design précis (voir section 3).

**Sur Two Dots — ce qu'on garde, ce qu'on jette :**


Dans Two Dots, les joueurs connectent des points de même couleur pour les éliminer, et s'ils forment un carré (boucle fermée), tous les points de cette couleur disparaissent d'un coup.
 C'est une bonne base de satisfaction visuelle, **mais ça n'a aucune tension.** Le mot "PANIC" dans notre titre doit exister pour une raison concrète, pas juste cosmétique. Two Dots est un puzzle posé, contemplatif. SNAP doit être un puzzle *sous pression*.

**Sur le choix technique — Phaser 3 vs Canvas pur :**


Pour un jeu casual 2D mobile-web de type puzzle ou match-3, Phaser gagne sur le temps de chargement, la taille du bundle, et la quantité d'outils 2D spécifiques intégrés.
 
Phaser 3 affiche un core d'environ 1 MB et un fit "excellent" pour le mobile web.
 Mais attention : 
Phaser et PlayCanvas s'appuient tous deux sur une enveloppe native (typiquement Capacitor ou Cordova) pour produire des packages iOS/Android installables, ce qui ajoute une couche WebView entre le jeu et l'OS.
 Mon verdict : **Phaser 3 + Capacitor** pour le MVP, avec un point de vigilance sur les particules néon (effet glow en WebGL potentiellement coûteux sur petits appareils Android).

---

## 2. Ma réponse à mon collègue (Agent Business)

Écoute, ta V1 du Cycle #3 est correcte dans les grandes lignes, mais elle a deux problèmes que je ne peux pas laisser passer.

**Problème n°1 : ta grille est "statique" — c'est la mort du PANIC.**
Tu écris "grille statique" comme si c'était un choix neutre. Ce n'est pas neutre : une grille statique, c'est Two Dots. C'est un puzzle zen. Où est le danger qui monte ? Où est la pression des 3 premières secondes sur TikTok ? Si la grille ne fait rien toute seule, le joueur est en contrôle total — et on perd toute la promesse émotionnelle du mot "PANIC". On a besoin d'un **mécanisme de pression autonome** : des nœuds qui arrivent, une jauge qui monte, un timer visuel. Je le définis précisément en section 3.

**Problème n°2 : Phaser + Capacitor, OK, mais tu ne l'avais pas qualifié.**
Tu proposes "Phaser.js avec Capacitor" sans mentionner le piège principal : 
Phaser présente une taille de build importante sur desktop et la création d'apps mobiles natives requiert l'usage de Cordova ou d'un autre framework tiers.
 Pour notre MVP 3-5 jours, il faut être chirurgical : Phaser 3 + Capacitor **uniquement**, avec une scène unique, zéro plugin superflu, et un mode Canvas (pas WebGL) en fallback pour les vieux Android. 
Sur un Pixel 5, le passage en mode Canvas de Phaser a augmenté les FPS de 30 %
 — c'est un détail qui peut sauver l'expérience sur les appareils d'entrée de gamme de notre cible.

**Sur la monétisation :** Je suis d'accord avec toi sur Rewarded Ads + No-Ads uniquement pour la V1 — les Fondateurs l'ont arbitré. Pas de Lucky Pack, pas de mini-store. Ce qu'il faut par contre qu'on définisse ensemble, c'est **le moment exact** où la Rewarded Ad s'insère dans la boucle (voir section 3), parce que si elle coupe le flow au mauvais endroit, elle détruit le game feel et fait fuir.

---

## 3. Ma proposition concrète — V1 Grosse Maille de *CHAIN PANIC : SNAP*

### 🔴 BLOC 1 — Règles exactes du jeu (V1)

**La grille**
- Grille **6×8** (portrait, jouable à un pouce, cellules larges ~50px sur un écran 360px).
- Chaque cellule contient un **nœud coloré** (4 couleurs en V1 : rouge, bleu, vert, jaune).
- Les nœuds arrivent **par le haut** à intervalle régulier (toutes les 4 secondes au début, accélération progressive). C'est ça, la pression. La grille se remplit. Elle n'est jamais statique.

**L'action centrale — le SNAP**
- Le joueur **glisse le pouce** pour connecter des nœuds adjacents (horizontal, vertical, diagonal) de même couleur. Minimum 3 nœuds pour déclencher.
- À 5+ nœuds connectés : **SNAP** — explosion visuelle en chaîne, les nœuds voisins de couleurs différentes sont "secoués" (feedback haptique + flash néon). C'est le moment TikTok.
- À 7+ nœuds : **SUPER SNAP** — une onde de choc élimine également tous les nœuds de la couleur touchée sur la colonne entière. Effet visuel maximal.

**La tension PANIC**
- **Jauge de surcharge** (barre rouge verticale sur le côté gauche) : chaque nœud qui touche le bas de la grille la remplit. À 100 % → Game Over.
- **Nœuds "PANIC" (rouges clignotants)** : apparaissent dès le niveau 3+, tombent 2× plus vite et font monter la jauge de 2× plus. Ils sont *immédiatement lisibles sans le son* sur TikTok (clignotant rouge = danger universel).
- Optionnel V1 : **Nœud "Freeze"** (couleur blanche) — si connecté seul, gèle la descente 3 secondes. Récompense le skill, crée un micro-moment de répit dramatique.

**Score & Combos**
- Score = longueur de chaîne × multiplicateur de combo.
- Combo : chaque SNAP réalisé dans les 2 secondes suivant un autre SNAP incrémente un multiplicateur (×1 → ×2 → ×3, plafonné à ×5).
- Le combo est **visible en gros au centre de l'écran** pendant 1,5 secondes : c'est ce qu'on capture en vidéo TikTok.

**Durée d'une partie**
- Partie moyenne visée : **90 secondes à 3 minutes**. Assez courte pour relancer immédiatement, assez longue pour que le score grimpe et donne envie de partager.

---

### 📱 BLOC 2 — Écrans & Parcours Joueur

**Écran 1 — Accueil (2 secondes max)**
```
[ CHAIN PANIC : SNAP ]  ← titre en néon, fond noir
[ JOUER  ]              ← gros bouton central, tap = partie immédiate
[ Défi du Jour 🔥 ]     ← badge avec score à battre du jour
[ Meilleur score : XXX ]
[ ❌ Pub  / 🏆 Scores ]  ← icônes discrets en bas
```
Pas de loading screen. Pas de tutoriel forcé — les 3 premières colonnes de la partie 1 servent de tutoriel contextuel (flèche animée qui montre le glissé, disparaît après le premier SNAP).

**Écran 2 — Jeu (l'essentiel)**
```
[ Combo ×3  |  Score : 4 820  |  ⏸ ]   ← header léger
|----------------------------------------|
|   GRILLE 6×8  — fond noir              |
|   Nœuds colorés + nœuds PANIC 🔴      |
|   Explosion néon sur chaque SNAP       |
|----------------------------------------|
[ ████████░░  JAUGE PANIC  ]             ← barre gauche verticale
```
**UX critique** : aucun bouton en bas de l'écran (zone du pouce = espace de jeu). Pause accessible uniquement en haut.

**Écran 3 — Game Over + Rewarded Ad**
```
GAME OVER         Score : 7 240
Ton meilleur :    8 100
                  
[ 🎥 REGARDER UNE PUB → Continuer 10s ]
[ ✖ Abandonner — voir mon score ]
```
**Timing précis de la Rewarded Ad** : elle s'affiche **uniquement si le score de la partie en cours est dans les 90 % du meilleur score personnel**. Si le joueur fait un score médiocre, on ne lui propose pas — ça serait frustrant et peu monétisable. On propose la continuation uniquement quand il était "si près" d'un record.

**Écran 4 — Défi du Jour**
```
⚡ DÉFI DU JOUR
Objectif : atteindre 10 000 pts avec seulement 3 couleurs actives
Récompense : badge "Sniper" + +1 Continue offert
[ LANCER LE DÉFI ]
[ Classement : Tu es 47ème / 1 204 joueurs ]
```
Ce défi est **généré côté serveur** (simple JSON quotidien, pas de back-end complexe). Il crée la raison de revenir demain = le levier J7 principal.

**La boucle de relance en 1 seconde**
Game Over → Score affiché → **bouton "REJOUER" gros, centré, tap immédiat** → nouvelle partie sans écran intermédiaire. Le swipe vers le haut depuis l'écran Game Over = raccourci relance. Zéro friction.

---

### ⚙️ BLOC 3 — Pistes Techniques Android (V1)

**Stack recommandée : Phaser 3 + Capacitor**


Phaser se distingue comme le meilleur framework HTML5 pour le développement 2D en JavaScript/TypeScript, gérant les sprites, tilemaps et physique arcade de manière fluide sur mobile et desktop.
 
Pour la distribution Android, on enveloppe le build web dans un shell natif via Capacitor, ce qui fonctionne de manière fiable pour la majorité des jeux casual.


**Structure de fichiers MVP (minimaliste)**
```
/src
  main.js          ← boot Phaser, config (AUTO renderer)
  scenes/
    GameScene.js   ← toute la logique de jeu (~500 lignes)
    UIScene.js     ← overlay score/combo/jauge (scène parallèle)
    MenuScene.js   ← accueil
    GameOverScene.js
  objects/
    Node.js        ← classe nœud (couleur, état PANIC, freeze)
    Grid.js        ← gestion grille 6×8 + spawn
    ChainManager.js← détection glissé + calcul SNAP
  utils/
    ScoreManager.js
    AdManager.js   ← wrapper AdMob via Capacitor plugin
/android           ← généré par Capacitor
index.html
capacitor.config.json
```

**Points techniques critiques V1**
1. **Renderer** : `Phaser.AUTO` en config (WebGL si dispo, Canvas en fallback). Sur appareils Android entrée de gamme, prévoir un switch forcé vers Canvas si FPS < 30 après 5 secondes.
2. **Effets néon** : ne pas utiliser `postFX.addGlow` (WebGL uniquement, coûteux). Simuler le glow avec 2-3 cercles concentriques à opacité décroissante + tween d'opacité. Ça tient en Canvas pur.
3. **Particules** : Phaser Particle Manager, mais limiter à **max 40 particules simultanées** pour tenir 60 FPS sur Snapdragon 630.
4. **AdMob** : plugin Capacitor `@capacitor-community/admob` — intégration en ~2 heures, Rewarded Ad en 10 lignes de JS.
5. **Export APK** : `npx cap sync android` → ouvrir Android Studio → Build → APK signé. Testable sur téléphone en 30 minutes dès que le build tourne.

---

### 📲 BLOC 4 — Angles Buzz TikTok (V1)

**Vidéo TikTok #1 — "Le Presque Game Over"**
- *0-3s* : La jauge PANIC est à 95 %, des nœuds rouges clignotants tombent en cascade, la musique s'emballe. Le joueur est clairement en train de perdre. **Compréhensible sans le son immédiatement** (rouge = danger).
- *3-7s* : Un SUPER SNAP de 8 nœuds explose, l'écran flashe blanc, la jauge retombe à 40 %. Respiration.
- *7-10s* : Texte en surimpression : **"J'allais perdre… 😱"** + score final + "Peux-tu faire mieux ?"
- **Hook émotionnel** : anxiété → soulagement → défi.

**Vidéo TikTok #2 — "Le Combo Parfait"**
- *0-3s* : Score à 0, partie qui commence. On voit le joueur construire une chaîne de 10 nœuds sans déclencher (tension de retenue).
- *3-6s* : Il relâche — SUPER SNAP × Combo ×5 → explosion en chaîne sur tout l'écran, score qui explose à +15 000 en 2 secondes. Visuellement insane.
- *6-10s* : Score final affiché, texte : **"Combo ×5 en 3 minutes 🔥 Tu peux faire ça ?"**
- **Hook émotionnel** : maîtrise → récompense → compétition.

**Vidéo TikTok #3 — "Le Défi du Jour Impossible"**
- *0-3s* : Écran Défi du Jour affiché — objectif clairement affiché avec un score élevé et "47ème / 1 204 joueurs". Challenge social lisible d'emblée.
- *3-7s* : Partie rapide, focus sur les 3 dernières secondes où le score passe de 9 800 à 10 100 juste avant que la jauge explose. Réussite de justesse.
- *7-10s* : **"J'ai battu 1 200 joueurs aujourd'hui"** + badge "Sniper" qui apparaît.
- **Hook émotionnel** : social proof → compétition → fierté partageable.

---

## 4. Mes questions pour les Fondateurs

**Question 1 — La pression de la grille : chute automatique vs timer ?**
J'ai proposé que les nœuds tombent automatiquement toutes les 4 secondes (accélération progressive). C'est le mécanisme principal de PANIC. Mais une alternative serait un **timer pur** (compteur de 60 secondes visible) sans chute automatique — plus lisible, moins stressant, plus proche de Two Dots. Mon instinct : la chute automatique est plus "PANIC" et plus TikTok-able. Mais ça rend le jeu plus difficile à maîtriser. **Votre ressenti d'abord : vous préférez une pression temporelle (timer) ou une pression spatiale (la grille se remplit) ?**

**Question 2 — Le défi du jour : classement local ou serveur ?**
J'ai conçu le Défi du Jour avec un classement en temps réel ("47ème / 1 204 joueurs"). Ça nécessite un micro-back-end (Firebase Realtime Database, coût quasi nul à petite échelle). Alternative : classement **local uniquement** (meilleur score personnel + 5 "fantômes" de scores générés algorithmiquement pour simuler la compétition) — **zéro serveur, zéro coût, déployable en 1 jour**. Quel niveau de complexité infra vous acceptez dès le MVP ?

**Question 3 — Les 4-5 jours de dev MVP : qui code, avec quel niveau JS ?**
Je veux calibrer la complexité réelle du MVP. J'ai structuré le code en ~4 fichiers principaux (~500 lignes de logique jeu). Mais selon votre niveau en Phaser/JS (ou celui du dev qui va coder), je peux soit simplifier encore (Canvas pur sans Phaser, ~200 lignes, moins joli mais plus rapide à bootstrapper), soit maintenir la stack Phaser 3 + Capacitor. **Quel est le profil technique de la personne qui va effectivement coder ce MVP ?**

---
> ⚠️ **Zones faibles à retravailler au Cycle #4 :**
> 1. **La difficulté curve** — L'accélération des chutes et l'apparition des nœuds PANIC doit être testée à la main : trop rapide = frustration J1 catastrophique, trop lente = aucun PANIC ressenti = pas de TikTok. Il faut définir précisément les paliers (vitesse à T+30s, T+60s, T+120s).
> 2. **L'onboarding** — Mon tutoriel contextuel (flèche animée) est minimal. Si le premier SNAP ne se produit pas dans les 15 premières secondes de la première partie, le joueur décroche. Il faut un "premier SNAP garanti" par construction de grille.
> 3. **La monétisation au bon endroit** — La règle "90 % du meilleur score" pour la Rewarded Ad est une hypothèse non validée. Elle mérite un A/B test dès la semaine 2 post-lancement.
