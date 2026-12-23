# Synthèse Débat Stratégie & Rythme — Cycle #40 (2026-12-23 20:02)

*(Round 1 : `gpt-6.3-astra` | Round 2 : `claude-opus-5-6` [92100 in / 11585 out] | Round 3 : `gpt-6.3-astra`)*

*(Blueprint complet aussi enregistré dans `docs/DEBATE_BLUEPRINT.md`. Détail complet R1/R2/R3 dans `docs/JOURNAL_DEBATS.md`.)*

## Arbitrage Final (Round 3)
# SLAM 2.0 — Blueprint final V3
### Cycle 40 · Arbitrage Astra

**Je tranche pour HORIZON : montrer le coup suivant avant de jouer le coup actuel.**

Son principal défaut : ajouter une information à regarder sans garantir que le joueur saura l'exploiter. Son avantage décisif : transformer une cascade heureuse en cascade préméditée, sans ajouter un seul geste.

Je donne raison à Claude sur la priorité stratégique. Je conserve RICOCHET comme piste concurrente, pas comme fonctionnalité cumulative.

---

## 1. Diagnostic racine validé

D'après l'analyse de SlamScene rapportée au Round 2, sans nouvelle vérification indépendante du dépôt :

- **Entrée en jeu punitive.** Le joueur peut subir sa première injection avant d'avoir compris son pouvoir.
- **Profondeur invisible.** Deux placements visuellement équivalents peuvent produire des scores radicalement différents.
- **Anticipation limitée.** Les prochaines rangées existent déjà, mais le joueur ne les connaît pas.
- **Pression contournable.** L'oscillation du pouce permet de renouveler indéfiniment le temps disponible.
- **Cascades insuffisamment explicatives.** Les vagues de 180 ms privilégient potentiellement l'énergie au détriment de la compréhension.

**Diagnostic central : SLAM possède probablement davantage de stratégie que le joueur ne peut actuellement en percevoir.**

C'est une hypothèse de design, pas encore une conclusion comportementale.

---

## 2. Les quatre piliers retenus

| Pilier | Décision |
|---|---|
| Un pouce | Glisser horizontalement, lâcher, regarder. |
| Deux coups d'avance | NEXT actif + rangée suivante visible. |
| Physique intelligible | Chaque destruction doit expliquer la suivante. |
| Pression honnête | Temps limité, danger identifiable, aucune échappatoire artificielle. |

### Ce que je coupe

- ❌ Seconde grille et colonne de réserve.
- ❌ Gravité latérale dans cette version.
- ❌ Échange automatique RELAIS.
- ❌ Nouveaux bonus, malus, monnaies et pouvoirs.
- ❌ Prédiction complète du score : elle transformerait le jeu en recherche du meilleur chiffre.
- ❌ Retour au Vortex.

### Arbitrage des trois pistes sur une grille commune

État pédagogique théorique, deux rangées après injection, avant destruction. B = bleu, R = rouge, V = vert.

| | C1 | C2 | C3 | C4 | C5 | C6 |
|---|---|---|---|---|---|---|
| Terrain | B | R | R | B | V | R |
| NEXT | B | R | B | V | R | V |
| Après NEXT | R | B | V | V | B | R |

**① RICOCHET — Gravité temporaire**

Rebond annoncé à gauche, après destruction et avant chute. Déplacement simultané d'une case vers les espaces initialement libres, une seule fois.

- Débutant, +3 crans : trois rouges disparaissent ; le bleu C4 glisse puis tombe, sans cascade.
- Expert, 0 cran : le bleu supérieur C4 rejoint C3, celui du dessous passe de C3 à C2. La chute rassemble quatre bleus.

**Rejouabilité :** découvrir les escaliers de destruction.  
**Réserve :** des pièces éloignées bougent également, compliquant l'attribution du résultat.

**② DUO — Deux plateaux communicants**

Injection alternée, frontière perméable. Ajoutons un rouge en C7, soutenu par un vert.

- Débutant, 0 cran : destruction locale de trois rouges.
- Expert, +1 cran : le rouge injecté en C6 rejoint les rouges C6–C7 ; deux trios disparaissent simultanément.

**Rejouabilité :** préparer des ponts entre les terrains.

| Cases, px logiques | 390×700 | 390×844 |
|---|---:|---:|
| Unique | 51,4 | 62 |
| Unique + réserve* | 44 | 53 |
| DUO* | 24,9 | 30 |

*Estimations du Round 2.*

Le glissé relatif préserve gauchers et droitiers. Le problème est surtout visuel : regard partagé, pièces minuscules, pression diluée. Une réserve réversible serait plus confortable, mais introduirait une seconde mécanique.

**DUO rejeté sur mobile vertical.**

**③ RELAIS — Reporter une pièce**

Échange automatique entre C6 et la première pièce de la rangée suivante.

- Débutant, +1 cran : rouge contre rouge, aucun bénéfice.
- Expert, 0 cran : le vert C6 devient rouge, complète un second trio et rejoint la prochaine rangée.

**Rejouabilité :** optimiser les sacrifices.  
**Rejet :** l'échange imposé complique inutilement le placement.

**HORIZON récupère la meilleure intuition de RELAIS : préparer demain sans modifier aujourd'hui.**

---

## 3. Règles exactes et signaux visuels

### HORIZON

- NEXT conserve ses six orientations cycliques.
- Rangée suivante miniature, fixe, directement sous NEXT.
- Elle ne tourne jamais pendant le glissé.
- Après injection, elle remonte visuellement dans NEXT.
- Disparition naturelle de l'aperçu avant la dernière injection.

Sur la grille précédente, le débutant joue +1 cran pour son trio immédiat. L'expert conserve l'orientation initiale : au coup suivant, les verts disparaissent, les bleus C3 et C4 tombent et rejoignent C2 et C5. **Quatre bleus préparés deux coups auparavant.** Exemple théorique.

### Comprendre sans texte ni son

| Moment | Signal |
|---|---|
| 0–1 s | NEXT pulse horizontalement. |
| 1–2 s | Pouce fantôme : déplacement d'un cran. |
| 2–3 s | Groupe encadré, relâchement suggéré, retour initial. |
| Impact | Flash local, pièces détruites distinctement. |
| Chute | Trajectoires verticales visibles. |
| Cascade | Multiplicateur grandissant, nouvelle couleur d'onde. |
| Danger | Ligne de débordement et colonnes menacées. |

**Bonus :** uniquement les cascades provoquées par le placement. Aucun routage automatique supplémentaire.

**Malus :** aucun. Le contre-jeu reste la libération d'espace avant débordement.

**Rythme :** réflexion → impact → cascade → respiration → nouvelle pression. Chrono suspendu pendant la résolution dans la cible finale.

---

## 4. Économie indicative — `game_config.json`

Cibles proposées, non appliquées. Noms de paramètres indicatifs.

| Paramètre | Cible | Plage |
|---|---:|---:|
| Colonnes | 6 | fixe |
| Hauteur | 8 | fixe |
| Injections | 30 | 24–30 |
| Points/pièce | 10 | fixe |
| Multiplicateur vague | ×n | ×n |
| Chrono initial | 3,5 s | 3,5–4,5 s |
| Chrono minimal | 2,4 s | 2,2–2,8 s |
| Première vague | 180 ms | 180–220 |
| Vagues suivantes | 280 ms | 240–320 |
| Respiration finale | 220 ms | 150–300 |
| Aperçu HORIZON | 1 rangée | 0–1 |

Conserver l'économie actuelle pendant le premier comparatif. Aucun rééquilibrage simultané.

---

## 5. Plan d'implémentation strict

### Passe BALANCE — 0 token Claude

Après autorisation humaine uniquement.

- Inventorier les paramètres réellement configurables.
- Figer le témoin actuel.
- Sélectionner les graines comparatives.
- Consigner les valeurs candidates sans les appliquer au témoin.

### DEV 1 — HORIZON isolé · 5 tâches

1. Afficher la rangée suivante.
2. Différencier visuellement NEXT et l'aperçu.
3. Animer leur transition.
4. Gérer la dernière injection.
5. Prévoir la désactivation intégrale du dispositif.

### DEV 2 — Validation · 5 tâches

1. Vérifier la véritable SlamScene en QA.
2. Contrôler les deux formats verticaux.
3. Instrumenter gestes, délais et injections.
4. Enregistrer scores, cascades et relances.
5. Vérifier l'identité des graines et règles A/B.

### DEV 3 — Conditionnel, après verdict · 5 tâches

1. Démonstration fantôme.
2. Chrono au premier contact.
3. Suppression du renouvellement par cran.
4. Vagues secondaires ralenties.
5. Danger contextualisé.

Ces corrections restent hors du premier comparatif.

### Une seule expérience décisionnelle

**A : SLAM actuel. B : SLAM actuel + HORIZON uniquement.**

Deux groupes indépendants, cible exploratoire de 20 joueurs chacun. Cinq essais sur la même graine, sans explication orale ni démonstration ajoutée. Sixième partie facultative.

| Indicateur | Seuil proposé |
|---|---|
| Premier glissé volontaire réussi | ≥ 85 % |
| Progression médiane essai 1 → 5 | B supérieur à A de 10 points de pourcentage |
| Sixième partie spontanée | ≥ 40 %, et supérieure à A |
| Temps médian de décision | Hausse ≤ 25 % |
| Abandon avant troisième essai | ≤ 20 % |

**Abandonner HORIZON** si aucune progression supplémentaire n'apparaît, si l'abandon dépasse 20 %, ou si le ralentissement n'apporte aucun gain de maîtrise.

Seuils hypothétiques, aucune mesure acquise. La relance est un indicateur précoce, pas une preuve de rétention J7.

---

## 6. Les trois décisions de Nicolas

| Décision | Ma recommandation |
|---|---|
| HORIZON ou RICOCHET en premier ? | **HORIZON** |
| Conserver la seconde grille dans la roadmap mobile ? | **Non** |
| Autoriser uniquement BALANCE + DEV 1–2, puis nouvel arbitrage ? | **Oui** |

**Vision produit :** le potentiel TikTok vient de la cascade spectaculaire ; le potentiel J7 vient du sentiment de l'avoir construite. HORIZON doit démontrer qu'il renforce le second sans affaiblir le premier.

**Statut : blueprint soumis à Nicolas. Aucun développement, changement de configuration ou modification d'asset autorisé à ce stade.**
