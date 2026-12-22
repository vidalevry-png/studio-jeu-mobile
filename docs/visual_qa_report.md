# Audit Visuel & UX — Cycle #27 (2026-12-22 20:55)

*(Modèle Vision exécuté : `gpt-5.2` | effort=`high`)*
*(Fallback : gpt-5.4 (RuntimeError: Réponse vide (status=incomplete)))*

## ALERTE BLOQUANTE (assets)
**La 02_gameplay.png ne montre pas la grille 6×8 : c’est encore un écran titre (ancien cycle).**  
Donc ton “Avant/Après gameplay (cycle précédent)” n’est **pas vérifiable** sur pièce. Je peux auditer le **title (avant/après)** et le **gameplay actuel (images 3–4)** uniquement.

---

## 1) Notes
### Visuel (Néo-brutalisme, finition UI)
**6.8/10**  
- Title **cycle actuel** : enfin des **aplats**, des **cadres**, une vraie vibe néo-brutaliste.  
- Gameplay : bonne intention (cadre blanc + accents), mais tu retombes dans du **néon/glow** et des **texts trop gris** → ça “proto”.

### Compréhension sans tuto (en 1 seconde)
**4.9/10**  
- **Dock bonus** : on comprend qu’il y a 3 cartes, mais **pas** le “stack=3”, ni quand c’est utilisable (le “Prêt x1” est ambigu et mal intégré).
- **Verrous 2 temps** : l’état **intact/fissuré/libéré** n’est **pas auto-évident** (l’orange n’est pas un langage systématique partout).
- **HUD secteur** : visible (SEC-02), mais **incohérence** possible : on voit “BEST 0” et aucun score affiché, pourtant SEC-02 implique score ≥1500.
- **Auto-bonus sur la grille** : impossible d’identifier clairement “1 tuile spéciale max” (au moins 2 tuiles “différentes” visibles : orange pictogramme + tuile blanche “=”). Si c’est volontaire, c’est **contre ton system design**.

---

## 2) Verdict Avant/Après (progrès vs régressions)
### Écran Titre (cycle précédent → actuel)
**Progrès réels :**
- Tu as **supprimé** le fond “bulles floues / glow” (look néon cheap) → énorme gain.
- Boutons avec **shadow hard offset** + contour : beaucoup plus “brutal”.

**Régressions / à corriger :**
- Les petits éléments flottants (formes) restent “décoratifs” et pas assez “système”. Ils n’installent pas les codes couleurs officiels (daltoniens).

### Gameplay
Impossible de comparer au “cycle précédent” (asset manquant). Sur l’actuel : base solide mais lisibilité/harmonie système pas encore au niveau.

---

## 3) Audit Néo-Brutalisme & ergonomie pouce (390×844)
### Contraste bordures/ombres sur fond sombre
- Le **cadre de grille** blanc fonctionne.  
- Les **lignes internes** de la grille (bleu sombre) sont **trop timides** : sur fond #0E0E12, ça devient “gris sale” → perte de lecture spatiale.
- Les tuiles ont un rendu “néon/halo” (soft) qui trahit la charte (“INTERDIT glow flou générique”).

### HUD / Dock / Grille : collisions et hiérarchie
- Le dock prend beaucoup de hauteur, et les infos importantes en haut (“Ferme 3 boucles”, “BEST”) sont **trop peu contrastées** → tu crames ta hiérarchie : *on voit SEC-02, mais pas le contexte*.
- Ergonomie pouce : les 3 cartes sont OK, mais le CTA “SURGE” (barre cyan à droite) ressemble à un bouton secondaire, et sa relation avec l’overdrive/push n’est pas claire.

### Conformité system design (visuel)
- **Palette daltoniens attendue** (C1 #FF4D4D, C2 #2D7BFF, C3 #C8FF00, C4 #B84DFF) : **non respectée** (tu es sur vert/magenta/cyan). Ça casse le “design contract”.
- **CLEAN** : tu affiches “VERROU 0/3” alors que la spec dit **jauge 0..4**. Bug UI/spec.
- **Verrous 2 temps** : tu montres un “2” sur une tuile (ok pour lockedCrans=2), mais l’état **fissuré=orange #FF9900** doit être **un langage visuel constant** (bordure + crack), pas juste une variation.

---

## 4) Top 3 correctifs directement codables (chiffrés)
### Correctif #1 — Remettre la charte brutaliste (stop glow, contours lisibles)
**Objectif :** tout doit “claquer” en aplats + stroke 3px + ombre dure 4px, sans halo.
- `strokeThickness`: **3**
- `strokeColor`: **#F5F5F0**
- `shadowOffset`: **(4, 4)**
- `shadowBlur`: **0**
- `shadowColor` (au choix mais constant par composant) : **#00E5FF** (UI) ou **#C8FF00** (accent)
- Supprimer tout “outerGlow/blur filter” sur tuiles et UI.

### Correctif #2 — Palette daltoniens + règle S1/S2 (contrat couleur)
**Objectif :** 3 couleurs en SEC-01, 4 en SEC-02+ avec les HEX imposés.
- Remplacer tes fills tuiles par :
  - C1 **#FF4D4D**
  - C2 **#2D7BFF**
  - C3 **#C8FF00**
  - C4 **#B84DFF** (débloquée score ≥1500)
- Contraste pictos internes : `iconFill` **#0E0E12** sur tuiles claires, sinon **#F5F5F0**.
- Bonus : ajoute une micro-différence de forme (petit coin/encoche) par couleur pour daltonisme *en plus* de la couleur (mais sans dégradé).

### Correctif #3 — Lisibilité HUD + dock (1 seconde)
**Objectif :** lecture immédiate objectifs + états jauges/charges.
- Text HUD (haut) :
  - `fontSize`: **14–16**
  - Couleur texte : **#F5F5F0**
  - Texte secondaire (BEST, objectif) : **#F5F5F0** à **70% alpha** (pas gris bleuâtre)
- Lignes grille internes :
  - `gridLineColor`: **#2A2A33** (ou **#303042**) au lieu du bleu sombre actuel
  - `gridLineThickness`: **2**
- Dock :
  - Hauteur carte : vise **~120–132 px** (actuellement trop massif)
  - Labels (“COMBO 2/4”, “VORTEX 0/2”, “VERROU 0/4”) en **13 px** min
  - “Prêt x1” : mets-le **dans la carte FREIN** (pas en sticker flottant) avec un vrai état :
    - prêt: fond **#C8FF00**, texte **#0E0E12**
    - pas prêt: fond **#2A2A33**, texte **#F5F5F0**

---

## 5) Alertes runtime
### Perf (bloquant)
- `fps_estimate: 7` → **INJOUABLE**, même pour un puzzle lent. Cible : **≥45 FPS**, idéal 60.
- Causes probables (vu le rendu) : filtres glow/blur, trop d’éléments alpha, redraw texte/shape non batché.
- Quick wins (code) :
  - Désactiver **tous** les filters blur/glow en jeu.
  - Mettre en cache (bitmap) : **grille**, **cadre**, **HUD** statiques.
  - Revenir à un rendu interne plus cohérent : tu as `canvas 390×706` mais `internal 420×760` → évite le sur-rendu si tu n’as pas un pipeline optimisé.

### Console
- `error_count: 0` et aucune erreur détectée : OK.

---

Si tu renvoies **la vraie 02_gameplay.png (cycle précédent)** + un screen où l’on voit clairement **verrou fissuré (#FF9900)** + un moment où une **tuile auto-bonus** est activée, je te fais le comparatif gameplay “Avant/Après” au scalpel (et je vérifie la règle “1 spéciale max”).
