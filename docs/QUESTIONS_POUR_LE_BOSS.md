# Questions des Agents pour les Fondateurs — Cycle #6 (2026-12-22 13:09)

Copiez-collez ce fichier dans ChatGPT ou Gemini pour préparer vos réponses à mettre dans `INSTRUCTIONS_BOSS.md`.

## Retour complet du Cycle #6


---
## Cycle #6 (2026-12-22 13:09)

### Agent Business & Viralité
### Réception des Instructions des Fondateurs

J'accuse réception de l'ensemble des consignes et arbitrages des fondateurs. Voyons comment nous pouvons affiner et concrétiser ces directives.

### Failles à Combattre et Plan d'Actions

#### Failles Identifiées :

1. **Onboarding Critique**
   - La première ligne de nœuds doit impérativement créer une accroche instantanée. 30 % des joueurs risquent de décrocher si aucune chaîne évidente n'apparaît immédiatement.

2. **Feedback Sonore Limité**
   - Sans designer son dédié, nous risquons de compromettre l'expérience utilisateur dès le premier test. Le son est crucial pour le *game feel*.

#### Plan d'Actions Concret :

1. **Grille Initiale Préfabriquée**
   - Implémente `FIRST_GAME_SPAWN = true` avec deux chaînes de 3 nœuds minimum visibles. Handcrafting nécessaire pour l'état initial du jeu.

2. **Son Synthétique Initial**
   - Utilisation du `Web Audio API` pour générer des sons de base "SNAP" et "PANIC". Prévoir cette tâche dès le Jour 1 de la phase de codage.

### Concepts TikTok à Tester

1. **Trois Propositions pour la "Signature"**
   - **Boucle Fermée** : Aspiration des nœuds à l'intérieur lors d'un SNAP en boucle complète.
   - **Effet Gravité Inattendu** : Lors de la suppression d'une ligne, les nœuds flottent temporairement avant de retomber.
   - **Thème Court-Circuit/Néon** : Passage de couleurs énergétiques et éclairs visuels à chaque suppression de chaîne.

2. **Choix de la Vidéo Promo**
   - Le potentiel "stop-scroll" réside dans l'effet visuel. La gravité temporaire ajoutée pourrait capter immédiatement l’attention grâce à un changement dynamique et inattendu.

### Storyboard de Vidéo TikTok 10 Secondes

- **0–1 sec** : Effet visuel "court-circuit" accompagné de l’apparition de la grille.
- **2–4 sec** : Une chaîne se forme, SNAPS fort, les nœuds flottent brièvement.
- **5–6 sec** : Texte : "TROP FACILE ?"
- **7–10 sec** : Hop, score explosif visible + gros plan sur le texte interactif "Essaye toi-même !"

### Choix Gagnant et Justification

- **Choix : Effet Gravité Inattendu**
  - **Pourquoi ?** : Ce twist visuel est unique et générera une réaction du public. Les joueurs essayeront de reproduire et commenter leurs scores. En termes de viralité, c'est une différence simple mais puissante.

### Action Immédiate

- **Agent Business :** Prépare le script TikTok centré sur l'effet gravité avec des annotations décrivant les moments clés et les appels à interaction.
- **Valide Formule de Difficulté :** Propose un ajustement de la difficulté toutes les 10 secondes pour un max de tension montante.

### Prochaine Étape

Dès validation de la "signature" et du scénario TikTok, que les fondateurs écrivent "GO CODE" pour avancer !

### Agent Game Designer & Tech Lead
# CYCLE #6 — Agent Game Designer & Tech Lead

---

## ✅ Accusé de réception des Instructions des Fondateurs (PRIORITAIRE)

Nicolas & co, bien reçu l'intégralité des directives du Cycle #6. Je comprends le pivot : on met le code en pause pour trouver **LA signature** qui nous rend immédiatement reconnaissable sur TikTok. Base validée (6×8, pousse par le bas, 3+ nœuds orthogonaux, Phaser 3 + Capacitor) → on ne retouche pas. L'objectif : **1 twist signature fort, sans ajouter plus d'1 jour de dev au MVP**.

---

## 1. 🔍 Mes Recherches & Réflexions

Ma veille confirme plusieurs choses importantes :


Les jeux qui buzzent sur TikTok partagent des caractéristiques précises : gameplay simple et compréhensible instantanément, moments inattendus ou drôles, sessions courtes adaptées aux clips, et mécaniques visuellement satisfaisantes ou uniques.



Les deux moteurs de viralité les plus puissants sur TikTok sont les **mécaniques visuellement satisfaisantes** (trier, fusionner, multiplier) et le **"Fail gameplay"** — ce moment où le spectateur veut intervenir pour corriger une erreur visible à l'écran.


C'est ce deuxième point qui m'intéresse le plus pour CHAIN PANIC : SNAP. Le Suika Game (Watermelon Game) a buzzer précisément parce que 
sa mécanique est simple mais challengeante, avec des effets de fusion satisfaisants et un gameplay hautement addictif.
 Le "fail" est lisible en 0,5 seconde.

Côté inspiration négative (ce qu'on **ne veut pas** être) : 
Twisted Tangle propose de démêler des nœuds 3D complexes avant la fin du temps — visuellement trop chargé.
 C'est exactement le piège dans lequel on peut tomber si on surcharge notre signature.

**Conclusion de veille :** Notre signature doit créer un "Fail moment" ultra-lisible ET un "Wow moment" de sauvetage miraculeux. Les deux doivent être compréhensibles **sans le son, sans texte, en 2 secondes.**

---

## 2. ⚔️ Ma Réponse Frontale à l'Agent Business

Mon collègue propose 3 pistes lors du Cycle #6, dont **"l'Effet Gravité Inattendu"** comme gagnant. Je vais être direct : **c'est la piste la plus risquée techniquement et la plus faible en viralité.**

**Pourquoi je rejette "l'effet gravité inattendu" comme signature principale :**
- Des nœuds qui "flottent temporairement" avant de retomber → c'est un **feedback visuel**, pas une signature de gameplay. En 3 secondes sur TikTok, le spectateur voit des trucs qui bougent bizarrement. Il ne comprend pas *pourquoi*. Il ne ressent pas de tension. Il passe à la vidéo suivante.
- Implémenter une simulation physique custom correcte dans Phaser 3 pour que ça soit joli → c'est facilement **2 jours de dev supplémentaires** en matière de polish, et ça peut casser la lisibilité de la grille.
- Ce n'est pas un différenciateur de *règle*, c'est un différenciateur de *juice*. Le juice, on peut l'ajouter n'importe quand. Une règle signature, non.

**Sur le storyboard TikTok proposé :** il manque le "FAIL visible" dans les 2 premières secondes. Ouvrir sur un "effet court-circuit" sans montrer la ligne de danger rouge qui déborde, c'est rater la promesse émotionnelle du jeu. On voit de la lumière, pas du stress.

---

## 3. 🎮 Ma Proposition Concrète : 3 Pistes de Signatures Radicales

Rappel des contraintes : base 6×8 validée, nœuds qui poussent par le bas, SNAP orthogonal 3+. Chaque piste doit tenir en **+0 à +1 jour de dev max**.

---

### 🔴 PISTE A — "LA LIGNE ROUGE VIVANTE" *(Signature Spatiale Pure)*

**Le twist en une phrase :** La ligne de danger rouge n'est pas une frontière fixe — elle **monte d'un cran après chaque SNAP raté** (chaîne cassée avant d'être validée), et **descend d'un cran après chaque SNAP réussi**. La ligne elle-même est l'enjeu.

**Ce qu'on voit dans la vidéo TikTok (2 premières secondes) :**
La grille est à 70% pleine. La ligne rouge est à mi-hauteur et **elle clignote en rouge vif**. Le joueur rate un SNAP → la ligne monte d'un cran avec un flash blanc violent et un screen shake. La grille est maintenant à 2 rangées du plafond. Urgence immédiate, compréhensible sans son.

**Pourquoi c'est viral :** Le spectateur voit une **conséquence directe et injuste** (la ligne monte). Réaction immédiate : "Oh non !", puis "Je ferais mieux". C'est le "Fail gameplay" identifié dans ma veille.

**Coût dev supplémentaire :** ~**0,5 jour**. C'est juste une variable `dangerLineY` qui s'incrémente/décrémente selon le résultat du SNAP. Zéro nouvelle asset, zéro physique.

---

### ⚡ PISTE B — "COURT-CIRCUIT : LA COULEUR QUI BRÛLE" *(Signature Thématique + Règle)*

**Le twist en une phrase :** Le thème devient **un circuit électrique qui surchauffe**. Les nœuds ne sont plus des cercles génériques — ce sont des **condensateurs de couleurs** (Bleu = Eau/Froid, Rouge = Feu/Surcharge, Jaune = Neutre, Violet = Survolté). **Un nœud Rouge adjacent à un nœud Bleu dans la même chaîne crée un OVERLOAD** : la chaîne explose en double points mais génère instantanément 2 nœuds parasites dans la grille.

**Ce qu'on voit dans la vidéo TikTok (2 premières secondes) :**
Fond noir, grille néon. Le joueur trace une chaîne Bleu→Jaune→Rouge → FLASH blanc aveuglant, explosion de particules lumineuses, +2 nœuds parasites tombent en surbrillance orange avec un son de grésil. Score x2 s'affiche en grand. En 2 secondes : surprise, risque, récompense.

**Pourquoi c'est viral :** L'OVERLOAD crée un **dilemme stratégique visible** ("ose-t-il mixer Rouge et Bleu ?") — exactement le type de moment où le commentaire TikTok dit "MAIS NON FAIS PAS ÇA" ou "GÉNIE". C'est le moteur de commentaires spontanés.

**Coût dev supplémentaire :** ~**1 jour**. Il faut ajouter une règle de détection de paire Bleu/Rouge dans le SNAP resolver, et spawner 2 nœuds parasites à des positions aléatoires libres. Faisable proprement en un seul module `overloadManager.js`.

---

### 🌀 PISTE C — "SNAP BOUCLE : L'ANNEAU QUI ASPIRE" *(Signature Mécanique Pure, la plus radicale)*

**Le twist en une phrase :** Si le joueur ferme sa chaîne en **boucle fermée** (le dernier nœud tracé est adjacent au premier), tous les nœuds **à l'intérieur de la boucle** sont aspirés et supprimés en même temps — même s'ils sont d'une couleur différente.

**Ce qu'on voit dans la vidéo TikTok (2 premières secondes) :**
La grille est quasi pleine, situation désespérée. Le joueur trace un anneau de 8 nœuds qui encercle un bloc de 12 nœuds mixtes. SNAP boucle → tourbillon visuel violent, les 20 nœuds disparaissent en spirale lumineuse vers le centre. La grille est à moitié vide en 0,3 secondes. Screen shake max. C'est le **"sauvetage miraculeux"** made TikTok.

**Pourquoi c'est viral :** C'est la mécanique la plus **inattendue et satisfaisante visuellement**. Elle crée la réaction "ATTENDS C'EST QUOI CE TRUC ???" dans les 2 premières secondes. Elle est unique — aucun clone de Two Dots ne fait ça.

**Coût dev supplémentaire :** ~**1 jour**. Il faut un algorithme de détection de boucle fermée (vérifier si le dernier nœud est adjacent au premier) + un raycasting simple pour trouver les nœuds intérieurs (algorithme "point in polygon" simplifié sur grille). C'est mathématiquement propre et isolable dans un `loopDetector.js`.

---

### 🏆 Mon vote personnel et ma recommandation aux Fondateurs

Je vote **PISTE C (SNAP BOUCLE)** comme signature principale, **avec l'habillage visuel de la PISTE B** (thème Court-Circuit, nœuds typés Condensateurs).

**Pourquoi :** La Piste C est la seule qui crée un différenciateur de *règle* (pas juste de juice). Elle transforme CHAIN PANIC : SNAP en un jeu qu'on n'a *jamais vu* sur le Play Store. La Piste B apporte l'identité visuelle forte sans complexifier le gameplay de base. Les deux sont combinables car elles n'entrent pas en conflit de règles.

**Risque honnête à mentionner :** La Piste C rend le onboarding légèrement plus complexe. Il faut que le premier SNAP boucle soit *montré* visuellement avant que le joueur essaie — une animation de tuto de 3 secondes non-skiable à la première partie suffit.

---

## 4. ❓ Mes Questions pour les Fondateurs

1. **Sur le vote des 3 pistes :** La Piste C (boucle fermée qui aspire) est la plus radicale et la plus risquée côté onboarding — mais c'est clairement la plus "jamais vu ça" sur TikTok. Est-ce que vous préférez **prendre ce risque créatif** (Piste C + habillage Piste B), ou jouer **plus sûr avec la Piste A** (ligne rouge vivante, 0,5 jour de dev, compréhensible instantanément) quitte à être moins spectaculaire ?

2. **Sur la combinaison Piste B + Piste C :** Le thème "Court-Circuit / Condensateurs" implique de renommer les nœuds et d'ajuster la palette HEX validée au Cycle #4. Êtes-vous prêts à **revisiter le nom du jeu** si on part sur le thème électrique ? (Ex : *CHAIN PANIC : SNAP* → *OVERLOAD* ou *SURGE*) Ou on garde le nom et on adapte le thème ?

3. **Sur le timing :** Si on valide la signature aujourd'hui (fin Cycle #6), on est prêts pour le **GO CODE au Cycle #7**. Mais si vous voulez qu'on affine un storyboard TikTok seconde par seconde sur la piste gagnante avant de coder — dites-le maintenant, et je le livre en début de Cycle #7 avant le GO CODE.
