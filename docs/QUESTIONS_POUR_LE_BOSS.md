# Rapport Cycle #25 [MODE=dev] (2026-12-22 18:54)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #25 [MODE=dev] (2026-12-22 18:54)

**Statut build :** ✅ `index.html` mis à jour automatiquement (syntaxe OK).
**Syntaxe :** OK (HTML + node --check)

### 1. Spec Game Design (OpenAI)
### 1. Règles exactes et chiffrées
- **Bonus Actifs :**
  - **Purge Couleur :** Gain via chaînage de 6+ ou capture d'un Nœud Vortex. Déclenchement : 1 tap sur le dock. Chaque charge permet de détruire tous les nœuds d'une couleur.
  - **Clean Complet :** Rare, obtenu via 2 captures consécutives de Nœud Bonus. Vide la grille avec une pause de 1s. Déclenchement: 1 tap sur le dock.
  - **Frein Thermique :** Acquis lors de chaînes de 8+ ou PANIC NODE activé. Ralentissement de 40% pendant 5s. Déclenchement: 1 tap sur le dock.
- **Bonus Auto-déclenchés :**
  - **Onde de Choc :** Activé lors de l'activation d'un PANIC NODE, fissure immédiate des verrous adjacents ou détruit 1 ligne.
  - **Survoltage :** Initialisé automatiquement après 3 overdrives, chaque SNAP compte double durée : 5s.
  - **Score ×2 :** Augmentation des points durant 6s après une capture difficile (p. ex., 5+ verrous détruits simultanément).

### 2. Affordance Néo-Brutaliste codable
- **Bouton 'JOUER':** Taille police: 24px, couleur: #FFFFFF, bordure: #000000 4px, ombre: offset (4px, 4px). 
- **Grille et orbes:** Bordures noires 3px, aplats couleur (#FFD600 pour PANIC NODE).
- **HUD/Bonus Dock:** Aplats nets, écrans par couches avec ombre dure (offset 3px).
  
### 3. 3 cas limites à sécuriser
1. **Gravité:** Assurer gravité opérationnelle après activation de Clean Complet. Vérification post-activation pour éviter flottement résiduel.
2. **Nettoyage HUD/Textes:** Réinitialisation des textes et compteurs bonus après `scene.restart()` et lors de `resumeAfterAd()`, assurant affichage clair sans résidu.
3. **Reset des Timers:** Garantir la remise à zéro des timers (Frein, Survoltage, Score ×2) sur restart, évitant accumulation ou déface de l’état de partie.

### 2. Résumé Claude (Dev)
**Résumé technique :** Ajout d'un dock Bonus Actifs (3 slots : Purge Couleur, Clean Complet, Frein Thermique) sous la grille sans modifier ses dimensions, de 3 Bonus Auto-déclenchés (Onde de Choc sur PANIC NODE, Survoltage après 3 overdrives, Score ×2 sur 5+ verrous détruits), reset propre de tous les stacks/timers sur `scene.restart()` et `resumeAfterAd()`, bouton JOUER agrandi avec ombre dure décalée Néo-Brutaliste.

### 3. Audit Visuel & UX Mobile (Playwright + OpenAI Vision)
1. **Note visuelle : 6.5/10**
   - **Verdict Avant/Après :** Progrès mineurs dans le contraste des boutons, mais peu de changement notable par rapport au cycle précédent.

2. **Respect du Néo-Brutalisme & Lisibilité 1 seconde :**
   - Les aplats de couleur sont conformes, mais les bordures noires/sombres sont absentes ou trop discrètes. Elles devraient être de 3 px pour mieux correspondre à la charte.
   - Le contraste global est correct, mais le bouton "JOUER" pourrait être encore plus percutant. 
   - Il n'y a pas de chevauchement visible entre le HUD et la grille, cependant, la présence des éléments est à renforcer pour éviter toute confusion.

3. **Top 3 correctifs directement codables :**
   - **Bordures :** Ajouter une bordure noire de `3px` autour du titre et des boutons pour respecter l’aspect brut.
   - **Positionner le texte :** Ajuster le `shadowOffset` du texte à `4px` pour créer un effet d'ombre plus audacieux sans flou.
   - **Couleur fond bouton :** Modifier le bouton "JOUER" en `#FF0040` pour un meilleur contraste et un look plus brutaliste.

4. **Alertes runtime :**
   - Aucune erreur console détectée.
   - Assurez-vous que le jeu maintient un taux de FPS stable pour éviter toute saccade perceptible par l’utilisateur.
