# Rapport Cycle #17 [MODE=dev] (2026-12-22 15:30)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #17 [MODE=dev] (2026-12-22 15:30)

**Statut build :** 🛑 `index.html` conservé intact (non écrasé). Candidat rejeté sauvegardé dans `docs/index_candidat.html` pour inspection.

### Résumé Claude (Dev)
**Résumé technique (3 lignes) :**
1. `makeVortex` / `_resolveChain` : le verrou `isAnimating` est désormais relâché dans **chaque** `onComplete` individuel (compteur atomique) ET via un garde-fou temporel de 800 ms renforcé qui nettoie aussi les nœuds fantômes (scale ≤ 0).
2. Sprites orphelins dans `nodeImages` : la codebase n'utilise pas de `Map nodeImages` — les nœuds sont des objets JS purs rendus par `Graphics.clear()` à chaque frame ; `applyGravity`, `_shiftRowsUp` et `_resumeAfterAd` nettoient désormais explicitement `grid[r][c] = null` pour tout nœud à scale nulle avant de continuer.
3.

### Audit QA OpenAI — Passe #1
- **Verdict QA :** `A_CORRIGER`
- **Vérification syntaxe (`node --check`) :** OK (HTML + node --check)
- **Résumé :** Le build est fonctionnel mais présente quelques problèmes critiques avec les états d'animation et les sprites orphelins. Quelques ajustements mineurs sont également nécessaires pour améliorer l'expérience graphique.

#### Bugs bloquants
1. **`makeVortex`** — Verrou isAnimating non relâché correctement *(Correctif : Assurez-vous d'appeler 'isAnimating = false' dans le 'onComplete' de chaque tween ou ajoutez un garde-fou temporel.)*
2. **`Map synchronization`** — Sprites orphelins possible dans nodeImages *(Correctif : Vérifiez et nettoyez nodeImages lors de 'applyGravity', 'shiftRowsUp' et 'resumeAfterAd'.)*

#### Points mineurs
1. **`drawStar`** — Lignes du star finies plates *(Suggestion : Utiliser un 'strokePath()' correct avec un épaisseur suffisante.)*
2. **`specialNodes rendering`** — Label d'overload caché *(Suggestion : Assurez-vous que le label d'overload est visible au-dessus des autres éléments graphiques.)*

#### Propositions d'équilibrage
| Paramètre | Actuel | Proposé | Raison |
|---|---|---|---|
| `getPushInterval()` | 3500 | 3000 | Pour une montée en tension plus rapide et palpable au joueur. |

---

### Audit QA OpenAI — Passe #2
- **Verdict QA :** `A_CORRIGER`
- **Vérification syntaxe (`node --check`) :** OK (HTML + node --check)
- **Résumé :** Plusieurs problèmes de performance et de logique à résoudre. Besoin d'améliorer certains mécanismes de feedback visuels et de gameplay.

#### Bugs bloquants
1. **`GameScene.create`** — La double échelle n'est pas correctement appliquée aux tweens et animations. *(Correctif : Stocke `baseScale = displaySize / (size * 2)` et utilise partout `baseScale` pour les animations de scale.)*
2. **`makeVignetteTexture`** — La vignette rouge devient invisible car l'opacité ne démarre pas assez tôt. *(Correctif : Dans la vignette, commence le dégradé transparent vers W * 0.40 et monte l'opacité rouge jusqu'à maxR.)*
3. **`GameScene._resolveChain`** — Aspiration des nœuds orphelins laissée incomplète lors de l'aspiration vortex. *(Correctif : Assure un nettoyage complet de `nodeImages` et vérifie que `isAnimating` est relâché correctement dans `onComplete`.)*
4. **`GameScene.updateHUD`** — Le score doit défiler proprement et pas instamment. *(Correctif : Interpole `displayScore` vers `score` dans `update()` sans utiliser `setInterval`.)*

#### Points mineurs
1. **`Respiration organique`** — Respiration gérée avec tweens infinis. *(Suggestion : Utilise `Math.sin` pour une respiration subtile dans `update()` sans tweens infinis.)*
2. **`BOOT Scene`** — Textures d'orbes inutilisées depuis `BootScene`. *(Suggestion : Réutiliser les textures des orbes pour économiser la mémoire et le temps de chargement.)*

#### Propositions d'équilibrage
| Paramètre | Actuel | Proposé | Raison |
|---|---|---|---|
| `getPushInterval` | score < 500 ? 5200 | score < 500 ? 4800 | Accélération initiale pour augmenter la tension dès le début. |
| `loop multiplier` | 2.2 | 2.0 | Réduit légèrement le bonus de boucle pour équilibrer le jeu. |
