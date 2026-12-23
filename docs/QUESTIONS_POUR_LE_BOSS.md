# Synthèse Débat Stratégie & Rythme — Cycle #41 (2026-12-23 20:24)

*(Round 1 : `gpt-6.3-astra` | Round 2 : `claude-opus-5-6` [92170 in / 24681 out] | Round 3 : `gpt-6.3-astra`)*

*(Blueprint complet aussi enregistré dans `docs/DEBATE_BLUEPRINT.md`. Détail complet R1/R2/R3 dans `docs/JOURNAL_DEBATS.md`.)*

## Arbitrage Final (Round 3)
# SLAM 2.0 — Cycle #41 · Blueprint final V3
## Arbitrage Astra — RICOCHET local passe devant HORIZON

**Je tranche : tester RICOCHET local en premier, conserver HORIZON comme concurrent et SLAM classique comme témoin.**

Je révise ma proposition initiale : Claude a raison sur l'impulsion globale. Déplacer des pièces éloignées de la destruction affaiblit la causalité visible, précisément ce que RICOCHET devait améliorer.

Mon hypothèse décisive : **préparer une cascade visible est plus engageant que préparer une arrivée future.** Si les joueurs ne savent pas annoncer cette cascade avant le lâcher, HORIZON repasse devant.

Aucun développement autorisé à ce stade.

---

## 1. Diagnostic racine validé

- **La profondeur existe déjà.** En classique, détruire trois pièces peut rapporter davantage qu'en détruire six. Le problème est sa lisibilité.
- **L'aperçu actuel valorise la première vague**, pas nécessairement le meilleur placement.
- **Le chrono ne constitue pas une contrainte uniforme** puisque chaque cran le réinitialise, selon l'analyse de SlamScene.
- **La gravité inversée n'apporte aucun choix supplémentaire** sans destruction intermédiaire : le retour vertical restitue les mêmes empilements.
- **Le spectacle n'est pas la maîtrise.** Une cascade automatique spectaculaire ne démontre ni compréhension ni motivation à rejouer.

## 2. Les quatre piliers retenus

| Pilier | Décision | Ce que je coupe |
|---|---|---|
| Contrôle | Glissé horizontal à un pouce | Bouton, deuxième geste |
| Anticipation | Direction connue avant contact | Direction aléatoire ou pilotée par le dernier cran |
| Causalité | Impulsion limitée aux brèches ouvertes | Déplacement global, diagonales, inversion |
| Lisibilité | Une information stratégique supplémentaire | Cumul HORIZON + RICOCHET |

**Deux directions suffisent.** Le bas reste la gravité naturelle, pas un événement spécial.

## 3. Règles exactes et lecture en une seconde

### Les trois variantes isolées

| Variante | Information supplémentaire | Résolution |
|---|---|---|
| A — Classique | Aucune | Verticale |
| B — HORIZON | Rang suivant passif | Verticale |
| C — RICOCHET | Alternance fixe ← → | Impulsion locale puis verticale |

Même graine, mêmes arrivées, mêmes règles économiques.

### Résolution définitive proposée pour C

1. Afficher la direction avant le glissé.
2. Rotation circulaire de NEXT, injection classique.
3. Détruire les premiers groupes valides.
4. Photographier les cases détruites. Seuls leurs voisins horizontaux survivants situés du côté source peuvent entrer simultanément dans ces cases, d'une case maximum.
5. Bords fermés. Aucun transfert vers une colonne qui dépasserait la capacité après compactage ; priorité aux transferts les plus bas.
6. Appliquer la chute verticale normale.
7. Rechercher les groupes contenant une pièce effectivement déplacée, horizontalement ou verticalement.
8. Résoudre les cascades suivantes verticalement, puis contrôler le débordement sans supprimer silencieusement les excédents.

Aucune impulsion sans destruction. Une seule par injection. Chaque vague élimine au moins trois pièces : pas de boucle.

### Vérification tactique complémentaire

Recalcul manuel théorique du cycle 40 avec la nouvelle règle locale :

| Terrain `BRRBVR`, NEXT `BRBVRV` | 0 | +3 droite |
|---|---|---|
| Après destruction | `B..BVR / B.BVRV` | `B..BVR / V.VBRB` |
| Après ← | `B.B.VR / BB.VRV` | `B.B.VR / VV.BRB` |
| Après chute | `B...VR / BBBVRV` | `B...VR / VVBBRB` |
| Score classique | 30 | 30 |
| Score RICOCHET | **110** | 30 |

Meilleur cumul théorique après `RBVVBR`, six rotations examinées :

| Règle | Départ 0 | Départ +3 |
|---|---:|---:|
| Classique | 140 | **150** |
| Local ← puis → | **200** | 130 |
| Local ← puis ← | 200 | **210** |

Le dernier résultat est instructif : à +3 puis +2, la seconde injection produit trois bleus, puis trois verts, puis trois rouges. **La séquence directionnelle change réellement la stratégie.**

### Signaux visuels et rythme

- **Avant :** chevrons directionnels fixes au-dessus du terrain ; surbrillance des premières destructions identique dans A/B/C.
- **Pendant :** rappel directionnel sur les brèches, déplacement latéral distinct de la chute.
- **Après :** multiplicateur bref, puis respiration avant NEXT.
- **Danger :** signal de débordement prévisible commun aux trois variantes.

**Bonus :** uniquement la cascade, déclenchée par le placement et routée par les brèches choisies.

**Malus :** aucun ajouté. Le débordement reste contrable par destruction et compactage.

## 4. Économie indicative — futurs paramètres `game_config.json`

Plages de calibration proposées, non appliquées.

| Paramètre | Référence | Plage |
|---|---:|---:|
| Points par pièce | 10 | 8–12 |
| Groupe minimal | 3 | 3 fixe |
| Multiplicateur | × numéro de vague | Inchangé |
| Temps par injection | 3,5 s | 3–4,5 s |
| Impulsion | 160 ms | 120–200 ms |
| Respiration | 300 ms | 200–450 ms |

Aucune prime RICOCHET, monnaie ou monétisation supplémentaire. Pour le comparatif, chrono commun non réinitialisé par les crans.

## 5. Premier coup et validation

**Trois secondes, sans texte :** terrain `BRRVBR`, NEXT préorienté `RBVRBB`, chevrons gauche, démonstration fantôme d'un cran vers la droite. Le joueur reproduit le geste : trois rouges disparaissent, un bleu rejoint la paire, cascade ×2. Pas de récompense optimale par simple attente.

Vérifier physiquement dans SlamScene l'occultation de NEXT, des chevrons et d'HORIZON sur téléphone. Les captures GameScene sont exclues.

**Test exploratoire :** 12 débutants et 12 experts, six ordres A/B/C équilibrés, cinq essais par variante, mêmes grilles et orientations initiales.

Mesurer :

- prédiction expliquée avant lâcher, puis exactitude ;
- score cumulé sur cinq essais et progression ;
- temps de décision, erreurs directionnelles ;
- relance spontanée après chaque bloc.

**Seuils proposés :** C doit gagner au moins 15 points de pourcentage d'anticipations correctes face à A, sans dégrader les relances face à B. Sinon priorité à HORIZON.

Le potentiel TikTok repose sur la cascade compréhensible ; la rétention J7 et les revenus restent à mesurer ultérieurement. Aucune donnée humaine disponible aujourd'hui.

## 6. Plan strict après autorisation

| Passe | Périmètre |
|---|---|
| `balance` — 0 token Claude | Figer économie, grilles, séquences, seuils |
| `dev 1` — 5 tâches | Sélecteur A/B/C, impulsion locale, éligibilité, protection capacité, tests déterministes |
| `dev 2` — 5 tâches | Chevrons, animation horizontale, HORIZON, danger, lisibilité mobile |
| `dev 3` — 4 tâches | Chrono comparatif, instrumentation, validation tactile, corrections bloquantes |

## 7. Deux décisions pour Nicolas

1. **Autoriser RICOCHET local ← → comme premier candidat**, sans cumul avec HORIZON ?
2. **Autoriser le chrono non réinitialisable uniquement pour le comparatif**, afin d'isoler la maîtrise ?

**Recommandation : oui aux deux. Production inchangée jusqu'aux résultats.**
