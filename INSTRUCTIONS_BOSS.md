# SURGE V3 — Lot 1 uniquement · NEXT / APPEL / RUN 30
Décision Nicolas après débat #36. Claude assure la critique indépendante et relève les risques. OpenAI API réalise le patch ciblé. Aucun lot 2 ou 3 avant playtest. Conserver Street-Pop, sprites, grille 6×8, gravité, poussée par le bas, ray-casting py + 1e-9, verrous deux temps, sécurité isAnimating, reprise pub −3 lignes, hooks QA et lecture de SURGE_CONFIG sans modifier le bloc injecté ni game_config.json. Désactiver les anciens pouvoirs pour ce test, sans suppression définitive. Pas encore d’énergie, de nouveaux pouvoirs ou de nouveaux malus.

## Lot dev 1 — `V3 · Fair Puzzle & APPEL`

**Priorité absolue : prouver que le puzzle est intéressant sans les pouvoirs.**

| # | Tâche |
|---:|---|
| 1 | Unifier les lectures de configuration et désactiver les événements parasites, anciens bonus, gestes et pouvoirs dans le prototype |
| 2 | Corriger le Vortex : proie obligatoire, suppression de l'explosion vide, dégâts déterministes des verrous et nouveau barème |
| 3 | Installer la génération déterministe et la rangée NEXT exacte |
| 4 | Installer RUN 30, la progression par rangées, l'horloge unique et la résolution hors déplacement tactile |
| 5 | Installer APPEL, le marquage des pièces, le Vortex ×2 et ses protections |
| 6 | Adapter le HUD minimal et vérifier débordement, fin de run, absence de coup et priorités de résolution |

**6 tâches.**

### Gate de sortie obligatoire

- Un carré vide ne provoque plus d'explosion.
- NEXT correspond toujours à la rangée introduite.
- Le plateau ne monte plus sous un tracé actif.
- Le ×2 exige réellement une capture utilisant la ligne appelée.
- Un joueur peut comprendre et rechercher volontairement cette combinaison.

**Si le jeu n'est pas déjà plus intéressant à ce stade, arrêt du chantier.**

Les pouvoirs ne doivent pas servir à sauver un cœur de gameplay insuffisant.

---

### Règles définitives

- Une chaîne valide relie au moins trois pièces de même couleur.
- Les huit directions restent autorisées.
- Une boucle vide est résolue comme une chaîne normale.
- Une boucle fermée contenant au moins une pièce valide strictement à l'intérieur devient un Vortex.
- Le Vortex efface son contour et les pièces libres capturées.
- Les verrous encerclés subissent deux crans de dégâts.
- Aucun effacement automatique du voisinage extérieur.

NEXT montre les six pièces exactes alignées sur les colonnes, obstacles compris. Grille et suite rejouables à graine identique. APPEL fait monter NEXT et marque en or les pièces appelées, suivies après gravité. Chaque montée compte dans les 30. Aucune remise à zéro du chrono ni modification de l’intervalle en cours.

### Règles exactes

| Paramètre | Règle V3 |
|---|---|
| Déclenchement | TAP sur APPEL |
| Insertion | Immédiate, sans nouveau tirage |
| Horloge automatique | Continue sans remise à zéro |
| Fréquence | 1 APPEL maximum par intervalle automatique |
| Récompense | ×2 sur un Vortex éligible |
| Condition | Au moins une pièce appelée sur le contour |
| Chaîne normale | Score normal, pari conservé |
| Vortex non éligible | Score normal, pari conservé |
| Expiration | Prochaine poussée automatique |
| Après réussite | Retour à ×1 |
| Dernières 1,2 s | APPEL indisponible hors suspension |
| Plateau incapable d'absorber la ligne | APPEL refusé |
| Cumul de multiplicateurs | Impossible |

### La solution V3 : **RUN 30**

- Départ : quatre rangées occupées, soit 24 pièces.
- 30 rangées supplémentaires.
- 180 pièces introduites pendant le run.
- **204 pièces proposées au total.**
- Défaite si une montée automatique provoque un débordement.
- Victoire de parcours après résolution de la fenêtre suivant la dernière arrivée.
- Objectif principal : le meilleur score.

Une fois la trentième ligne introduite, NEXT affiche `FINISH`. L'échéance suivante termine la partie sans introduire de rangée supplémentaire.

Si la trentième ligne est appelée volontairement, le joueur conserve uniquement le temps restant dans l'intervalle en cours.

Aucun bonus de survie artificiel. Aucune conversion automatique des pièces restantes en points.

**Chaque joueur dispose du même budget de matière. L'excellence consiste à mieux le transformer.**

---

## 4.3. Courbe de pression V3

| Rangées déjà introduites | Intervalle automatique | Couleurs | Distribution des menaces |
|---|---:|---:|---|
| 0–5 | 5,4 s | 3 | Aucune |
| 6–13 | 4,8 s | 4 | 1 verrou toutes les 3 rangées |
| 14–23 | 4,2 s | 4 | Alternance verrou / neutre / surcharge / neutre |
| 24–29 | 3,6 s | 4 | 2 rangées menacées sur 3 |
| 30 | Fenêtre finale de 3,6 s si arrivée automatique | — | FINISH |

## 5.3. Paramètres de score

| Action | Points |
|---|---:|
| Pièce du tracé effacée | 10 |
| Pièce libre strictement capturée | 20 |
| Fermeture d'un vrai Vortex | 30 |
| Cran de verrou détruit manuellement | 10 |
| Surcharge encerclée | +30 en plus de sa valeur de capture |
| Effet direct de PURGE | 0 |
| Résolution éligible à APPEL | ×2 sur le total du coup |

Une pièce ne compte jamais simultanément comme pièce du tracé et comme capture intérieure.

Pendant un tracé, différer la montée de 450 ms maximum. Résoudre au relâchement ou valider le tracé légal à expiration, sinon annuler. Déduire la grâce consommée de l’intervalle suivant. Refuser APPEL durant la résolution. Montée en 150 ms.

QA 390×700 et 390×844, HUD et dock sans troncature. Vérifier les critères ci-dessus, ×2 unique puis expiration, fin après la fenêtre suivant la 30e rangée, débordement, absence de coup et console. Distinguer preuves et hypothèses. Test humain ultérieur sans son, compréhension en 3 s, délai premier Vortex, score sur grille rejouée et relance volontaire. Rapport court.
