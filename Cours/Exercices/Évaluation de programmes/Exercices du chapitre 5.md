---
type: exercice
matiere: Évaluation de programmes
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Labyrinthes, réductions en chaîne et factorisation"
liens: ["[[Classe P]]", "[[Classe NP]]", "[[Réduction polynomiale]]", "[[Problème NP-complet]]", "[[Prouver qu'un problème est NP-complet]]"]
tags: [evalprog, exercice]
---
### Exercice 1 — Le labyrinthe simple ($\mathcal{P}$).

On considère un labyrinthe fini $n \times n$ représenté comme un graphe $G = (V, E)$ où $V$ est l'ensemble des cases libres et $E$ les arêtes entre cases adjacentes. Soit $S$ le départ et $F$ l'arrivée.

- a) Montrez que le problème “existe-t-il un chemin de $S$ à $F$ dans $G$ ?” est dans $\mathcal{P}$. Proposez un algorithme polynomial et analysez sa complexité.
- b) Quel est le certificat pour montrer que ce problème est dans $\mathcal{NP}$ ? Vérifiez que sa vérification est polynomiale.
- c) Montrez que le problème “quel est le **plus court** chemin de $S$ à $F$ ?” est aussi dans $\mathcal{P}$.

### Exercice 2 Le labyrinthe à clés ($\mathcal{NP}$).

On ajoute maintenant des **portes** (arêtes bloquées) et des **clés** (objets à ramasser sur certaines cases). Une porte ne peut être franchie que si la clé correspondante a été collectée **auparavant** sur le chemin.

- a) Proposez un certificat pour montrer que ce problème est dans $\mathcal{NP}$. Montrez que sa vérification est polynomiale.
- b) Esquissez une réduction depuis le problème du chemin hamiltonien (Ham-Path) vers ce problème de labyrinthe à clés. (Indication : chaque sommet du graphe original devient une case avec une clé unique, et l'arrivée est protégée par une porte nécessitant *toutes* les clés.)
- c) Que peut-on conclure sur la complexité du labyrinthe à clés ?

### Exercice 3 Réductions en chaîne.

On sait que SAT est $\mathcal{NP}$-complet. On sait que 3-Sat $\le_p$ Clique $\le_p$ Ensemble Indépendant. On sait aussi que 3-Sat $\le_p$ 3-Coloration.

- a) En déduire que Ensemble Indépendant et 3-Coloration sont $\mathcal{NP}$-complets (en supposant qu'ils sont dans $\mathcal{NP}$, ce qu'on admet).
- b) Pourquoi suffit-il de montrer la réduction depuis *un seul* problème $\mathcal{NP}$-complet connu, et non depuis *tous* les problèmes de $\mathcal{NP}$ ?
- c) Si demain on découvre un algorithme polynomial pour 3-Coloration, quelles seraient les conséquences ?

### Exercice 4 Réflexion ouverte.

Le problème de la factorisation (décomposer un entier en facteurs premiers) est dans $\mathcal{NP}$ mais n'est pas connu comme $\mathcal{NP}$-complet.

- a) Quel serait le certificat ? Est-il vérifiable en temps polynomial ?
- b) Si quelqu'un prouvait que la factorisation est $\mathcal{NP}$-complète, quelles seraient les conséquences pour la cryptographie RSA ?
- c) Si quelqu'un trouvait un algorithme polynomial pour la factorisation, cela prouverait-il que $\mathcal{P} = \mathcal{NP}$ ? Pourquoi ?
