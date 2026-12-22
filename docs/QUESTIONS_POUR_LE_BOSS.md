# Rapport Cycle #21 [MODE=dev] (2026-12-22 16:36)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour piloter le cycle suivant dans `INSTRUCTIONS_BOSS.md`.


---
## Cycle #21 [MODE=dev] (2026-12-22 16:36)

**Statut build :** ⚠️ `index.html` mis à jour en MODE TEST (syntaxe OK, 4 remarque(s) QA ignorée(s)).

### Résumé Claude (Dev)
**Résumé technique (3 lignes) :**
Cycle #21 : correction du `baseScale` manquant (tweens scale × baseScale), nettoyage strict des textes Surcharge dans `resumeAfterAd`, contraste grille rehaussé, `getPushInterval` base abaissée à 5 000 ms, `OVERDRIVE_DURATION` réduit à 3 500 ms. Zéro régression gameplay (8-dirs, ray-casting, clustering, halo or, near-miss, game-over overlay, PANIC NODE, garde-fou `isAnimating`).

### Audit QA OpenAI — Passe #1
- **Verdict QA :** `A_CORRIGER`
- **Vérification syntaxe (`node --check`) :** OK (HTML + node --check)
- **Résumé :** Des problèmes de nettoyage de surcharge et de textures réutilisables demeurent. L'ajustement mineur du timing améliorera l'expérience utilisateur.

#### Bugs bloquants
1. **`BootScene.create`** — Orbes flottantes générées inline via Graphics sans usage de textures addCanvas *(Correctif : Utiliser textures.addCanvas pour créer des textures réutilisables pour les orbes.)*
2. **`GameScene.applyGravity`** — Synchronisation incorrecte des texts après application de la gravité *(Correctif : Assurer que tous les textes Surcharge sont correctement repositionnés après l'application de la gravité via _syncAllOverchargeTexts())*
3. **`GameScene.shiftRowsUp`** — Nettoyage de surcharge non effectué après ligne décalée *(Correctif : Ajouter un nettoyage strict des textes Surcharge en haut de shiftRowsUp() avant de décaler les lignes.)*
4. **`Vortex aspiration`** — Vortex arrêté prématurément par animGuard *(Correctif : Ajuster la logique pour s'assurer que l'animGuard ne termine pas l'animation avant complete.)*

#### Points mineurs
1. **`BootScene.update`** — Calcul dy et alpha des orbes par sin/tan sans phase globale *(Suggestion : Intégrer un décalage de phase global pour que les animations ne soient pas strictement synchronisées.)*
2. **`GameScene.createHUD`** — Score immobile lors de l'animation *(Suggestion : Appliquer interpolation à displayScore durant la boucle principale.)*

#### Propositions d'équilibrage
| Paramètre | Actuel | Proposé | Raison |
|---|---|---|---|
| `getPushInterval base` | 5000 | 5500 | Ajustement pour rendre le début du jeu un peu moins punitif et plus engageant. |
