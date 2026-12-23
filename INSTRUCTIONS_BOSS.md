# SURGE — Direction artistique et animations après le cycle 30

## Art puis développement
Le mode manuel art utilise docs/ART_BIBLE.md et docs/art_manifest.json. Générer les 16 visuels en deux lots de huit. Examiner docs/art_sheet_preview.png et docs/art_qa_report.md. La note de verrouillage automatique est 8,5/10. Ne pas régénérer les visuels verrouillés sans demande.
Le lancement manuel de dev par les fondateurs après revue de la planche vaut validation de l’intégration. Partir de la dernière version de main. OpenAI définit la direction et contrôle le rendu. Claude intègre les visuels et anime le jeu. Si les visuels manquent, garder le rendu procédural et signaler les éléments absents. Préserver les améliorations des cycles 29 et 30, dont le suivi du doigt et les effets déjà présents. Ne pas réécrire les mécanismes fonctionnels.
Vérifier sur 390×700 et 390×844 le dock, une boucle, les trois bonus et les malus. Rapporter les erreurs et les tests non exécutés.

## Invariants (NE PAS CASSER)
- `index.html` unique en entrée (Phaser 3.60 via CDN, sprites locaux dans `assets/sprites/` avec fallback procédural si fichier absent).
- Grille **6×8**, 8 directions, ray-casting (`py + 1e-9`), poussée par le bas, gravité effective, reprise après pub (-3 lignes), `isAnimating` sécurisé.
- Lecture `window.SURGE_CONFIG` (ne pas modifier `<script id="surge-config">`), verrous 2 temps, malus, bonus actifs/auto, hooks `?qa=1` et `?qa=malus` (`window.__SURGE_SCENE__`).

## Objectif — Rendre le jeu visuellement "Waouh", fluide au pouce et électrique
Utilise les sprites disponibles dans `assets/sprites/` et donne une vraie charge nerveuse aux animations.

### 1. Intégration Sprites & Layout Mobile Propre
- Dans `BootScene.preload()`, charger `assets/sprites/` (`tile_c1..c4`, `overlay_lock_intact`, `overlay_lock_fissured`, `overlay_freeze`, `node_panic`, `node_overcharge`, `bonus_double`, `bonus_volt`, `bonus_shock`, `icon_purge`, `icon_freeze_brake`, `icon_clean`, `bg_arena.jpg`), avec fallback procédural 3D propre si un sprite manque.
- **Fix troncature dock web :** `touch-action: none; overscroll-behavior: none; user-select: none; 100dvh` (+ fallback `100vh`), `env(safe-area-inset-*)`, `Scale.FIT`, DPR plafonné à `2`, `cellSize` calculé **après** réservation du HUD haut et du dock bas (aucune coupure sur `390×700` ni `390×844`).
- Abandonner les contours blancs 3px autour des 48 tuiles : fond `bg_arena` + plateau sombre encaissé `#0E1426` + dock translucide compact qui s'illumine franchement quand une charge est prête.

### 2. Fluidité & Charge Nerveuse des Glisses
- Hitbox circulaire magnétique (`~0.60 × cellSize`) pour des diagonales instantanées.
- Dernier segment de chaîne collé **exactement** à `(pointer.x, pointer.y)` (double couche halo + cœur blanc fin).
- Montée en tension : plus la chaîne grandit (`3 → 6+`), plus les tuiles connectées grossissent légèrement, micro-vibrent, crépitent d'arcs électriques et montent en pitch Web Audio. À la boucle fermable : zoom subtil caméra (`1.00 → 1.03`) + flash clair.
- Gravité quadratique accélérée + *squash & stretch* élastique à l'atterrissage (`scaleX 1.20 / scaleY 0.80` → `1.0`).

### 3. VFX Signatures (différence franche entre Bonus et Malus)
- **VORTEX (320 ms, 3 temps) :** pré-gel `60 ms` + flash blanc `setTintFill` → **spirale logarithmique** avec traînées colorées → double onde de choc `BlendModes.ADD` + éclats radiaux + screen-shake sec.
- **PURGE (Actif) :** éclairs en zigzag sautant en cascade d'une tuile cible à la suivante (`35–45 ms` d'écart) + flash avant destruction.
- **FREIN (Actif) :** vague de froid cyan ascendante + barre de poussée givrée.
- **CLEAN (Actif) :** scanner laser EMP horizontal (`350 ms`) vaporisant chaque ligne exactement à son passage.
- **SURTENSION (Malus) :** rubans diagonaux rouge/noir défilant sur les bords gauche/droite (`TileSprite`).
- **TASSEMENT (Malus) :** chevrons `▼▼▼` télégraphiés `0.5 s` puis tassement sec + shake vertical.
- **Repos vivant :** reflet spéculaire occasionnel traversant une tuile, battement accéléré sur `Surcharge` `<= 2`, légère vibration rangée haute au-dessus de 70 %.
