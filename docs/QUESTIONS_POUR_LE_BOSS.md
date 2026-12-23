# Rapport Cycle #34 [MODE=dev] (2026-12-23 16:01)

Copiez-collez ce fichier pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #34 [MODE=dev] (2026-12-23 16:01)

**Statut build :** ✅ `index.html` mis à jour (`patch (10 bloc(s))`, syntaxe OK).
**Syntaxe :** OK (HTML + node --check)
**Claude tokens :** 74614 in / 13412 out | **Application :** `patch (10 bloc(s))`

### 1. Spec & Config Game Design (OpenAI)
*(Modèle GD exécuté : `gpt-6.3-astra` | effort=`high`)*
*(Config JSON : OK (docs/game_config.json mis à jour))*
*(Top modèles détectés : `gpt-6.3-astra, gpt-6.2-sol, gpt-6.2-astra, gpt-6.1-terra, gpt-6.1-sol, gpt-6-sol, gpt-6-luna, gpt-6-astra`)*

- `BootScene.preload()` : charger les 16 assets depuis `assets/sprites/`, vérifier les textures et exposer `window.__SURGE_RENDER_MODE__='sprites'` uniquement après succès ; zéro 404.
- Afficher `bg_arena.jpg` derrière le plateau sombre ; remplacer les formes procédurales par les sprites Street-Pop correspondants.
- Dock : stickers légèrement inclinés, contour `#0D0D12`, ombre dure compacte, `icon_purge`, `icon_freeze_brake`, `icon_clean`, STOCK/TAP ×N sans troncature aux deux formats.
- Superposer `overlay_lock_intact` (2 LED bleues) ou `overlay_lock_fissured` (1 LED orange), pièce visible dessous ; supprimer les cadenas procéduraux en mode sprites.
- `triggerCleanAll()` : retirer exactement 1 cran par verrou, synchroniser les overlays et attribuer les +50 points/cran sans double comptage.
- Surtension : `Math.max(1600, intervalleDéjàBorné / rushSpeedMult)` ; unifier secteurs HUD/gameplay/QA via `score >= minScore && score < maxScore` (1999→2000).

### 2. Résumé Claude (Dev)
**Résumé :** sprites vérifiés après chargement (`'sprites'` seulement si les 16 textures existent, sinon `'procedural'`), dock en stickers inclinés, verrous à LED sans cadenas ni crans dessinés par code, favicon neutre contre le 404.
Le secteur passe par un seul `_syncSector()`, ce qui corrige aussi une SURTENSION immédiate après un changement de secteur via PURGE/CLEAN ; `bg_arena`, CLEAN (−1 cran, +50) et `max(1600, clamp/1.75)` étaient déjà conformes.
Rien n'a été exécuté : à contrôler sur `?qa=1` et `?qa=malus`, ainsi que la présence des 16 fichiers dans `assets/sprites/`.

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
*(Modèle Vision exécuté : `gpt-6.3-astra` | effort=`high`)*

# SURGE — Audit DA & UX Mobile · Cycle #34

**Verdict : vraie mutation artistique, mais transformation encore incomplète.** Le plateau commence enfin à avoir une identité commerciale. Les pièces ne ressemblent plus à celles d'un énième puzzle HTML5. En revanche, l'écran titre appartient toujours à l'ancien jeu, les événements manquent de violence graphique et une partie de l'interface reste prisonnière du dashboard technique.

## 0. Contrôles bloquants

| Capture | Vérification | Verdict |
|---|---|---|
| `02_gameplay.png` | Grille 6 colonnes × 8 lignes, dont 4 lignes occupées | ✅ CONFORME |
| `04_malus.png` | Surtension active, effet ×1,75, compteur 4 s, encadrement rouge | ✅ CONFORME VISUELLEMENT |
| `05_short_390x700.png` | Plateau, SURGE, trois stickers et notification intégralement visibles | ✅ CONFORME |
| 390×844 | Aucun élément manifestement tronqué | ✅ CONFORME |

**Aucune alerte bloquante sur les trois contrôles demandés.**

Réserve : la capture du malus démontre l'affichage du compteur, pas son décrément effectif. Le viewport court passe le contrôle de visibilité, mais mérite une optimisation de lisibilité.

---

## 1. Notes du cycle #34

| Critère | Note | Diagnostic |
|---|---:|---|
| Identité Street-Pop | 8,2/10 | Enfin une direction artistique identifiable |
| Personnalité des pièces | 8,6/10 | Excellente rupture avec les anciennes formes |
| Arène et composition | 7,7/10 | Bonne séparation décor/plateau |
| Écran titre | 5,2/10 | Ancienne DA encore omniprésente |
| Dock stickers | 7,8/10 | Très bon concept, détails trop petits |
| Punch des événements | 5,8/10 | Trop sage sur les captures fournies |
| Ergonomie mobile | 7,4/10 | Fonctionnelle, perfectible en format court |
| Compréhension des bonus | 6,5/10 | Disponibilité claire, effets insuffisamment expliqués |
| Compréhension des malus | 7,1/10 | Surtension explicite, autres états ambigus |

### Notes finales

# **Visuel : 7,4/10**
# **Compréhension Bonus & Malus sans tuto : 6,8/10**

**Statut : production prometteuse, pas encore prête Play Store / TikTok.**

Le plateau seul approche le niveau commercial. C'est désormais la cohérence de l'ensemble qui tire la note vers le bas.

---

## 2. Avant / Après — Cycle précédent vs Cycle #34

| Élément | Cycle précédent | Cycle #34 | Évolution |
|---|---|---|---|
| Pièces | Boutons glossy géométriques | Illustrations graffiti expressives | 🟢🟢🟢 |
| Verrous | Cadenas génériques cyan/orange | Châssis métalliques individualisés | 🟢🟢 |
| Auto-bonus ×2 | Carré jaune typographique | Explosion comic jaune | 🟢🟢 |
| Arène | Dashboard bleu marine | Tôle, peinture, bandes industrielles | 🟢🟢 |
| Dock | Trois cartes applicatives | Stickers inclinés et détourés | 🟢🟢 |
| FREIN disponible | TAP · 1/3 | TAP ×1 | 🟢 |
| HUD supérieur | Sobre, très lisible | Plus incarné mais plus chargé | 🟡 |
| Panneau SURGE | Fiche technique | Quasiment inchangé | 🟠 |
| Lisibilité miniature | Excellente grâce aux aplats simples | Plus de détails à décoder | 🔴 |

### Progrès majeur

Avant, le joueur reconnaissait une **couleur et une forme**. Maintenant, il reconnaît un **personnage et une silhouette**.

C'est une amélioration fondamentale pour :
- la mémorisation du jeu ;
- la reconnaissance périphérique ;
- les captures promotionnelles ;
- la construction d'une marque ;
- la différenciation face aux autres puzzles mobiles.

Le crâne enflammé et l'étoile narquoise pourraient déjà servir de base à une icône d'application.

### Régressions identifiées

**1. Perte de lisibilité de certains détails.**  
Les nouvelles illustrations possèdent davantage de micro-informations. Cela fonctionne sur les pièces principales, moins bien dans les petites icônes du dock et sur les pièces affectées par un malus.

**2. Le HUD supérieur est plus chargé.**  
Le score blanc se superpose désormais à une tôle texturée, à des bandes jaunes et à de la peinture rose. Il reste lisible, mais sa hiérarchie est moins propre.

**3. La capacité maximale de FREIN disparaît lorsqu'il est disponible.**  
`TAP ×1` est nettement plus actionnable que `TAP · 1/3`, mais on perd l'information de plafond. Ce n'est pas grave si elle reste accessible ailleurs.

---

## 3. Audit Street-Pop / Cel-Shading & UX

### A. Écran titre — 🔴 Non conforme à la charte

C'est la plus grosse incohérence du cycle.

Le logo SURGE jaune acide avec décalage rose fonctionne. Le CTA JOUER possède une excellente visibilité. Mais les quatre jetons roses avec triangles noirs appartiennent littéralement à l'ancienne direction artistique.

**Le joueur apprend à manipuler des pièces qui n'existent plus dans le gameplay actuel.**

Autres problèmes :
- fond à petits points trop générique ;
- absence de tôle taguée ;
- absence des mascottes ;
- chaîne blanche scolaire ;
- boutons encore très « application mobile ».

La démonstration de boucle reste pédagogiquement pertinente. Il faut conserver son principe et remplacer son habillage.

**Exigence : zéro triangle glossy dès l'écran d'accueil.**

---

### B. Pièces — 🟢 Le meilleur résultat du cycle

| Pièce | Note | Analyse |
|---|---:|---|
| 💀 Crâne enflammé | 8,8 | Expressif, agressif, immédiatement identifiable |
| ⚡ Éclair | 8,4 | Silhouette extrêmement efficace, excellent contraste |
| ⭐ Étoile narquoise | 9,0 | Meilleure personnalité du casting |
| 👑 Couronne-œil | N/V | Absente des captures, impossible à certifier |

Les contours noirs et les ruptures de tons donnent enfin le traitement illustré attendu.

L'étoile est particulièrement réussie : sa grimace apporte une attitude sans compromettre sa silhouette.

L'éclair est plus simple que les deux autres, mais cette simplicité sert la lecture rapide du plateau.

**Ne pas réintroduire de socles carrés colorés derrière les sprites.** Le contraste actuel entre les illustrations et l'ardoise sombre est précisément ce qui fait fonctionner cette nouvelle DA.

#### Verrous

Très bonne évolution visuelle :

- intact : cadre métallique, cadenas supérieur, deux LED cyan ;
- fissuré : structure endommagée, éclairage orange, une LED ;
- couleur de la pièce sous-jacente toujours identifiable.

La lecture des deux états est convaincante. La transition animée jusqu'à la libération reste à vérifier.

#### Réserve technique

Certains contours paraissent légèrement crénelés et plusieurs détails internes sont très fins. Il faudra contrôler la qualité des textures à leur taille réelle d'affichage, notamment sur les écrans à forte densité.

---

### C. Arène — 🟢 Bonne direction, finition incomplète

Le choix d'un centre sombre et d'un décor périphérique plus expressif est juste.

Les bandes industrielles, les rivets et les projections de peinture donnent un contexte urbain sans saturer la zone de jeu.

**Ce qui fonctionne :**
- plateau suffisamment calme ;
- couleurs des pièces très détachées ;
- ZONE DANGER constamment visible sur les captures ;
- grille toujours lisible ;
- absence de halo permanent envahissant perceptible.

**Ce qui reste trop dashboard :**
- les trois losanges du compteur VORTEX ;
- les cellules arrondies façon interface logicielle ;
- le panneau SURGE ;
- la barre de poussée très discrète.

La barre `↑ POUSSÉE` ressemble actuellement davantage à un séparateur qu'à un indicateur de menace.

Elle devrait devenir une véritable jauge de tension : remplissage directionnel, chevrons industriels et changement de couleur à l'approche de la prochaine montée.

---

### D. Gameplay en action — 🔴 Pas assez électrique

La capture du glissé est décevante au regard de la charte.

On distingue essentiellement :
- un trait bleu rectiligne ;
- un cœur blanc ;
- un point lumineux terminal.

C'est lisible, mais ce n'est pas encore **SURGE**.

Il manque sur cette image la signature électrique promise.

| Élément | Attendu | Observé |
|---|---|---|
| Liaison | Éclair brisé, nerveux | Segment presque droit |
| Sélection | Accent graphique fort | Peu perceptible |
| Extrémité | Étincelle comic | Point lumineux |
| Énergie | Sensation de tension | Faible |

Attention : cette capture peut montrer uniquement le segment libre entre le dernier nœud et le doigt. Elle ne permet donc pas de conclure à l'absence totale des zigzags sur une chaîne validée.

Mais même le segment libre mérite davantage de personnalité.

**La chaîne doit devenir le geste visuel signature du jeu.** C'est elle que le spectateur doit remarquer instinctivement dans une vidéo de quinze secondes.

Impossible en revanche de noter sérieusement le Vortex de 320 ms, le squash, les slams ou la gravité sur ces seules images fixes.

---

### E. Dock stickers — 🟢 Très nette amélioration

Les trois stickers inclinés produisent enfin une rupture avec les cartes du dashboard précédent.

#### PURGE

- Crâne enflammé cohérent avec l'univers.
- Rose immédiatement identifiable.
- Progression `Combos 2/3` compréhensible.

Mais le joueur ne peut pas deviner que PURGE effacera la couleur dominante.

#### FREIN

C'est le meilleur sticker du dock.

- Chrono givré conforme.
- Aucun aimant.
- Cyan très identifiable.
- `TAP ×1` parfaitement actionnable.
- Encadrement disponible bien différencié.
- Notification `Poussée −40% · 5s` excellente.

La présence simultanée de `Vortex 0/2` et `TAP ×1` est cohérente avec la séparation jauge/stock. C'est un bon point.

#### CLEAN

La bombe de peinture est présente mais trop petite pour être reconnue immédiatement, particulièrement sur le viewport court.

`Crans 0/4` explique comment charger le bonus, mais ne dit pas ce qu'il fera.

#### Problème transversal

Les trois stickers expliquent principalement **comment gagner** un bonus plutôt que **pourquoi l'utiliser**.

Le joueur doit anticiper sa décision stratégique.

Je recommande les formulations suivantes pour les notifications de disponibilité :

| Bonus | Message recommandé |
|---|---|
| PURGE | **PURGE PRÊTE ! Efface la couleur dominante** |
| FREIN | **FREIN PRÊT ! Poussée −40 % · 5 s** |
| CLEAN | **CLEAN PRÊT ! Nettoyage + −1 cran par verrou** |

Conserver les 2,2 secondes non bloquantes prévues. Les précisions de scoring peuvent rester dans l'aide.

---

### F. Malus — 🟠 Fonctionnel, trop administratif

Le malus actif est indiscutablement visible.

> ⚡ SURTENSION · POUSSÉE ×1,75 · 4s

C'est explicite. Le joueur comprend qu'il va subir une accélération pendant quatre secondes.

L'encadrement rouge périphérique renforce efficacement le danger.

**Mais le bandeau ressemble encore à une notification technique.** Il n'a pas la personnalité des nouveaux sprites.

La direction artistique attendue serait plutôt :

> **⚡ SURTENSION !**  
> POUSSÉE ×1,75 — **4 s**

Avec une apparition inclinée, une découpe irrégulière, une ombre noire dure, puis un repli en indicateur compact.

#### Problème plus sérieux : les états locaux

Sur la capture du malus :
- un crâne est encadré de rouge avec un petit `1` ;
- une étoile est emprisonnée dans la glace ;
- de petites illustrations supplémentaires apparaissent dans leurs angles.

Sans explication, le joueur ne sait pas si le `1` indique :
- une seconde restante ;
- une poussée avant explosion ;
- un cran de résistance ;
- une action nécessaire.

La glace se comprend intuitivement, mais sa durée n'est pas identifiable sur la pièce.

L'accumulation de petites illustrations dans les angles crée également une impression de superposition parasite.

**Un état = un langage graphique = une information prioritaire.**

La Surtension est claire. Les malus locaux ne le sont pas encore suffisamment.

---

### G. Ergonomie pouce et 390×700 — 🟠 Acceptable, pas optimisée

La télémétrie révèle un point important :

| Mesure | Valeur |
|---|---:|
| Largeur viewport | 390 px |
| Largeur canvas utile | 323 px |
| Largeur inutilisée | 67 px |
| Marge latérale moyenne | 33,5 px |
| Réduction de l'interface | 17,2 % |
| Hauteur canvas | 700 px |
| Débordement inférieur | 0 px |

Le jeu tient entièrement dans le viewport. C'est bien.

Mais il semble essentiellement réduit proportionnellement, plutôt que véritablement recomposé pour les écrans courts.

Conséquences observables :
- deux bandes latérales sombres ;
- icônes du dock minuscules ;
- libellés de progression très petits ;
- informations secondaires du SURGE difficiles à parcourir rapidement ;
- sensation de surface disponible gaspillée.

Les pièces conservent un pas approximatif de 51 px sur le format court, ce qui reste favorable à la sélection tactile.

Les cartes du dock sont également suffisamment grandes **si toute leur surface est interactive**, ce que les captures ne permettent pas de vérifier.

En revanche, si seule la petite zone `TAP ×1` reçoit les interactions, la cible tactile devient insuffisante.

**Objectif : cible interactive minimale de 44 à 48 px de hauteur, indépendamment de la taille du libellé.**

Vérifier également les marges de sécurité système : `bottom: 700` confirme l'absence de débordement, mais pas la protection contre une barre gestuelle native.

---

## 4. Top 3 correctifs prioritaires — Cycle #35

### P0 — Unifier le titre et le gameplay

**Impact : très élevé — Cohérence de marque**

Remplacer intégralement la démonstration géométrique de l'accueil.

#### Direction artistique

- Quatre étoiles narquoises ou quatre crânes enflammés.
- Chaîne électrique animée formant la boucle.
- Mini-déclenchement Vortex.
- Fond arène assombri.
- Logo actuel conservé, avec contour encre et ombre dure.
- CTA JOUER traité comme un sticker découpé.
- Suppression définitive des anciens triangles.

#### Implémentation

| Modification | Intervention |
|---|---|
| Activation des sprites externes | `game_config.json` — déjà activée selon la télémétrie |
| Utilisation des sprites dans la scène titre | **JS** |
| Démonstration animée de boucle | **JS** |
| Habillage des boutons | **JS / assets** |
| Réemploi du fond d'arène | **JS** |

**Critère de validation :** une capture du titre et une capture du gameplay doivent sembler provenir du même jeu, même sans le logo SURGE.

---

### P1 — Donner du punch à la chaîne et aux événements

**Impact : très élevé — Sensation de jeu et potentiel vidéo**

#### Chaîne

- Zigzags intermédiaires espacés de 8 à 14 px.
- Déviation latérale de 2 à 4 px.
- Sous-trait noir épais.
- Trait coloré saturé.
- Cœur blanc fin.
- Étincelle terminale.
- Nœuds sélectionnés agrandis d'environ 8 %.

Les variations doivent rester contrôlées : pas de tremblement aléatoire illisible à chaque frame.

#### Événements

| Phase | Comportement |
|---|---|
| 0–80 ms | Entrée brutale, léger dépassement d'échelle |
| 80–350 ms | Slam comic incliné |
| 350–450 ms | Repli vers le HUD |
| Ensuite | Indicateur compact avec décompte réel |

Le slam doit être indépendant de la durée logique du malus. Il ne doit pas suspendre arbitrairement le gameplay.

#### Implémentation

| Modification | Intervention |
|---|---|
| Géométrie du zigzag | **JS** |
| Gestion des nœuds sélectionnés | **JS** |
| Chronologie des slams | **JS** |
| Décompte synchronisé avec l'état réel | **JS** |
| Couleurs, amplitudes et durées | JSON si paramètres exposés, sinon **JS + exposition JSON** |

Ne pas utiliser de `postFX.addGlow()` permanent sur les 48 pièces. Privilégier les tracés réutilisés, les sprites d'étincelles mutualisés et les effets limités à la sélection active.

**Critère de validation :** une image arrêtée pendant un glissé doit déjà évoquer une décharge électrique, pas une ligne de sélection.

---

### P2 — Recomposer le bas d'écran et le viewport court

**Impact : élevé — Compréhension et confort mobile**

Le panneau SURGE doit arrêter de ressembler à un encart de documentation.

#### Proposition de hiérarchie

```text
↑ POUSSÉE   ▰▰▰▰▰▱▱▱▱▱

⚡ SURGE    ▰▰▰▱▱▱▱▱▱▱  30 %
   +22 / VORTEX       PAUSE 3,5 s

┏━━━━━━━━┓ ┏━━━━━━━━┓ ┏━━━━━━━━┓
┃💀 PURGE┃ ┃❄ FREIN ┃ ┃🎨 CLEAN┃
┃  2/3   ┃ ┃  0/2   ┃ ┃  0/4   ┃
┃STOCK 0/3┃┃ TAP ×1 ┃ ┃STOCK 0/2┃
┗━━━━━━━━┛ ┗━━━━━━━━┛ ┗━━━━━━━━┛
```

Maquette de hiérarchie uniquement : conserver les sprites et les contours illustrés, pas les pictogrammes système.

#### Cibles format court

- Cartes du dock interactives sur toute leur surface.
- Icônes agrandies de 15 à 20 %.
- Libellés secondaires d'au moins 11–12 px CSS.
- HUD supérieur compact.
- Panneau SURGE moins haut.
- Exploitation d'une largeur utile supérieure à 323 px lorsque la géométrie du plateau le permet.
- Conservation impérative des huit lignes.

#### Implémentation

| Modification | Intervention |
|---|---|
| Recalcul responsive du layout | **JS** |
| Adaptation au ratio 390×700 | **JS** |
| Hitboxes indépendantes des visuels | **JS** |
| Gestion des safe areas | **JS / CSS** |
| Tailles, espacements, typographie | JSON si exposés |
| Simplification graphique de SURGE | **JS / assets** |

**Critère de validation :** les informations des trois bonus doivent rester lisibles à distance normale sur un véritable téléphone de 390×700, sans zoom.

---

## 5. Alertes runtime et conformité System Design

### Télémétrie

| Indicateur | Valeur | Verdict |
|---|---|---|
| `capture_ok` | `true` | 🟢 |
| `scene` | `GameScene` | 🟢 |
| `malus_scene` | `GameScene` | 🟢 |
| `has_surge_config` | `true` | 🟢 |
| Version | `v3.0-streetpop` | 🟢 |
| `render_mode` | `sprites` | 🟢 |
| Erreurs console JS | 0 | 🟢 |
| Débordement 390×700 | 0 px | 🟢 |
| FPS estimés | 30 | 🟠 |
| Requêtes HTTP 404 | Non documentées | ⚪ |
| Chargement exhaustif des sprites | Non certifié | ⚪ |

### Validation des sprites externes

**Le rendu illustré est désormais confirmé visuellement pour les éléments présents dans les captures.**

On observe effectivement :
- crâne enflammé ;
- éclair ;
- étoile narquoise ;
- verrous illustrés ;
- explosion ×2 ;
- chrono givré ;
- bombe de peinture ;
- décor d'arène.

La déclaration `render_mode: sprites` est donc cohérente avec le résultat visible.

Toutefois, la certification complète du pipeline reste ouverte : aucune preuve réseau du chargement de tous les fichiers, aucune couronne-œil visible et aucune vérification du comportement de fallback.

### Performance — 🟠 Vigilance

30 FPS estimés ne constituent pas automatiquement une panne. La limite peut provenir du système de capture, du navigateur ou d'un plafonnement volontaire.

Mais pour un puzzle basé sur le glissé, viser **60 FPS sur mobile intermédiaire** reste préférable.

À titre indicatif :

| Animation | À 30 FPS | À 60 FPS |
|---|---:|---:|
| Vortex 320 ms | ~10 images | ~19 images |
| Slam 400 ms | ~12 images | ~24 images |
| Double poussée 650 ms | ~20 images | ~39 images |

Le ressenti tactile peut fortement bénéficier du passage à 60 FPS.

À mesurer avant d'ajouter davantage d'effets :
- temps de frame médian et P95 ;
- comportement pendant une longue chaîne ;
- coût du Vortex et des particules ;
- plateau presque intégralement occupé ;
- accumulation des tweens après plusieurs minutes ;
- consommation mémoire des textures.

### Matrice de conformité fonctionnelle

| Règle | État vérifiable |
|---|---|
| 1500 → SEC-02 | ✅ Visible |
| 3800 → SEC-04 | ✅ Visible |
| 1999 → SEC-02 | ⚪ Non testé |
| 2000 → SEC-03 | ⚪ Non testé |
| PURGE 3 combos | ✅ Objectif affiché |
| FREIN 2 Vortex | ✅ Objectif affiché |
| CLEAN 4 crans | ✅ Objectif affiché |
| Stocks 3/3/2 | ✅ Affichage conforme |
| FREIN disponible sans activation automatique | ✅ État affiché cohérent |
| FREIN −40 % pendant 5 s | ✅ Explication affichée |
| SURGE +22 / pause 3,5 s | ✅ Explication affichée |
| Verrous 2 LED / 1 LED | ✅ Visible |
| Surtension ×1,75 pendant 4 s | ✅ Affichage conforme |
| Décompte réel | ⚪ À tester |
| Surcharge 5→0 | ⚪ À tester |
| Tassement / Gel / Double poussée | ⚪ À tester |
| Probabilités des auto-bonus | ⚪ À tester |
| Respiration et reprise −3 lignes | ⚪ À tester |
| Temporisations et plafonds des stocks | ⚪ À tester |
| Scoring PURGE et CLEAN | ⚪ À tester |
| Zéro 404 | ⚪ Vérification réseau nécessaire |

Une capture prouve un état d'interface, pas l'exécution correcte de toute la mécanique sous-jacente.

---

## 6. Décision de direction artistique

### À conserver impérativement

- Les trois sprites principaux observés.
- L'expression de l'étoile narquoise.
- Les verrous métalliques à LED.
- L'explosion comic du ×2.
- Les stickers inclinés du dock.
- Le cyan d'activation de FREIN.
- Le centre sombre de l'arène.
- La séparation jauge de charge / stock disponible.

### À interdire au prochain cycle

- Les triangles glossy de l'accueil.
- Les nouvelles cartes rectangulaires façon dashboard.
- Les notifications de malus uniquement typographiques.
- Les effets lumineux permanents sur toutes les pièces.
- La multiplication des mini-badges illisibles.
- Une réduction supplémentaire de l'interface sur écran court.

---

# Verdict final — Cycle #34

| Indicateur | Résultat |
|---|---:|
| Visuel | **7,4/10** |
| Compréhension sans tutoriel | **6,8/10** |
| Direction artistique | **Validée dans son principe** |
| Cohérence globale | **Incomplète** |
| Contrôles visuels bloquants | **0** |
| Certification runtime exhaustive | **En attente** |
| Publication commerciale | **NO-GO en l'état** |
| Potentiel après corrections | **8,5 à 8,8/10** |

**Le cycle #34 a résolu le problème des pièces. Le cycle #35 doit résoudre le problème de l'expérience.**

Ne perdez surtout pas un cycle à redessiner les crânes et les étoiles. Ils fonctionnent. Investissez maintenant dans le titre, la sensation électrique du geste et la mise en scène des événements.

C'est là que SURGE peut passer d'un puzzle propre avec de beaux assets à un jeu mobile qui possède réellement sa propre signature.
