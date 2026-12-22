# Rapport QA — Cycle #22 (2026-12-22 17:30)

⚠️ `index.html` mis à jour en MODE TEST (syntaxe OK, 3 remarque(s) QA ignorée(s)).

### Audit QA OpenAI — Passe #1
- **Verdict QA :** `A_CORRIGER`
- **Vérification syntaxe (`node --check`) :** OK (HTML + node --check)
- **Résumé :** Le build est fonctionnel avec quelques bugs impactant le gameplay. Des ajustements visuels et logiques sont nécessaires pour améliorer la lisibilité et la fluidité.

#### Bugs bloquants
1. **`renderChain`** — Effet de chaîne presque invisible sur certaines diagonales *(Correctif : Augmenter l'opacité de la chaîne lors des liaisons diagonales pour plus de lisibilité)*
2. **`applyGravity`** — Les nœuds de surcharge ne sont pas toujours correctement synchronisés *(Correctif : Assurez-vous que _syncAllOverchargeTexts est appelé après chaque application de gravité)*
3. **`triggerPurgeColor`** — Le bonus de purge couleur ne purge pas toujours les nœuds correctement *(Correctif : Vérifier que la couleur cible est bien déterminée avant de purger)*

#### Points mineurs
1. **`drawShape`** — Les nœuds verrouillés en état fissuré ne sont pas assez distincts visuellement *(Suggestion : Ajouter une couleur supplémentaire plus contrastante pour les nœuds fissurés)*
2. **`spawnPanicStar`** — Le spawn du Panic Node est parfois trop fréquent *(Suggestion : Limiter l'apparition du Panic Node à des moments de haute tension uniquement)*

#### Propositions d'équilibrage
| Paramètre | Actuel | Proposé | Raison |
|---|---|---|---|
| `COMBO_DURATION` | 3000 | 3500 | Prolonger la fenêtre de combo pour encourager des chaînes plus longues |
| `ACCEL_MALUS_FACTOR` | 0.45 | 0.40 | Réduire légèrement la pénalité de vitesse pour rendre le malus moins punitif |
