# Gros Débat Stratégique — Rythme, Agence Joueur & Profondeur Hardcore de SURGE

> **MODIFICATION CODE INTERDITE** sur ce cycle (`mode: debate`). Objectif : repenser froidement la logique de jeu et trancher un **Blueprint V3** avant toute nouvelle ligne de code.

## Retour terrain du fondateur (constat central à résoudre)
Visuellement, la direction **Street-Pop / Cel-Shading** tient enfin la route. En revanche, **manque cruel de rythme et de stratégie** :
> *"Le potentiel hardcore gamer est là, mais pas assez logique / stratégique. On subit, que ce soit les bonus ou les arrivées, plus qu'autre chose."*

## Invariants à préserver (sauf recommandation argumentée de suppression/fusion)
- Mobile Android vertical **1 pouce**, grille **6×8**, 8 directions, boucle fermée **Vortex** (ray-casting `py + 1e-9`).
- Compréhensible en **3 secondes sans son sur TikTok**, mais **haut plafond de maîtrise** pour les gros joueurs (parties 60 s – 3 min, forte rejouabilité / *one more run*).
- DA **Street-Pop / Cel-Shading** (`assets/sprites/` + slams comic) et contraintes de coût/perf (60 FPS Android milieu de gamme, pas de serveur V1).

## Les 6 questions de fond à trancher (zéro langue de bois)

1. **Autopsie du « on subit » :** qu'est-ce qui, dans le `index.html` et le `game_config.json` actuels, pousse le joueur à réagir au hasard au lieu d'anticiper et de décider ? (RNG non télégraphié, spawn d'auto-bonus, poussées aveugles, bonus actifs qui chargent « tout seuls », malus inévitables ?)
2. **Télégraphie des arrivées (anticiper plutôt qu'encaisser) :** comment montrer à l'avance la **prochaine rangée** (ex. bande fantôme / icônes des verrous et surcharges à venir sous le plateau, rythme de poussée en vagues prévisibles, contrôle volontaire du tempo / *fast-drop* ou « push anticipé » récompensé) ? Compare au moins 2 options concrètes.
3. **Vraie agence sur les Bonus (outils tactiques vs cadeaux aléatoires) :**
   - Comment rendre **PURGE**, **FREIN**, **CLEAN** et **SURGE** réellement stratégiques (choix de cible, timing de crise, combos/chaînes entre pouvoirs, coût/risque d'en garder vs les claquer) ?
   - Faut-il transformer ou supprimer les **auto-bonus (`×2`, `⚡`, `💥`)** s'ils ajoutent plus de hasard que de logique ?
   - Est-ce que **forcer ou construire** un bonus précis via un geste / une couleur / une taille de boucle rend le jeu beaucoup plus logique qu'une jauge passive ?
4. **Contre-jeu logique sur les Malus (skill expression) :** pour chaque menace (**Verrous 2 temps**, **Surcharge**, **Surtension**, **Tassement**, **Gel**), quelle action précise et juste permet au bon joueur de la **désamorcer, retarder, ou retourner à son avantage** (ex. détruire une Surcharge = récompense / recul poussée ; jouer dans une Surtension = multiplicateur de score risk/reward) ?
5. **Rythme, Tension & « Flow » (finir la monotonie linéaire) :** compare **3 architectures de rythme** (ex. *Vagues / Cycles d'assaut + répit*, *Tempo joueur contrôlable type Tetris/Meteos push-your-luck*, *Escalier de secteurs à règles/contrats clairs*) et recommande **la seule** qui maximise à la fois le fun hardcore et les clips TikTok de 10 secondes.
6. **Élagage radical (Anti-Bloat) :** quelles mécaniques actuelles proposent trop de bruit pour trop peu de décisions intéressantes — et doivent être **fusionnées ou supprimées** ? (On veut **peu de règles**, mais de vraies interactions émergentes à la *Balatro / Tetris / Threes*.)

## Contraintes de sortie obligatoires
- Chiffrer les propositions (secondes, ratios, multiplicateurs, seuils).
- Distinguer à chaque fois **ce qu'un débutant comprend en 3 s** et **ce qu'un joueur hardcore optimise à sa 50e partie**.
- Terminer par un **plan strict** : 1 passe `balance` (0 token Claude) + max 2–3 lots `dev` courts (`<= 6` tâches chacun) + **2–3 arbitrages humains** pour Nicolas.
