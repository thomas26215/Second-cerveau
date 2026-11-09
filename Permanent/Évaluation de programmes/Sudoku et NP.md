---
type: exemple
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Vérifier une grille est polynomial, la trouver par force brute est exponentiel"
liens: ["[[Classe NP]]", "[[Classe P]]", "[[Vérificateur et certificat]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"]
tags: [evalprog, exemple]
---
Le **Sudoku** est un problème de la classe [[Classe NP|$\mathcal{NP}$]]. Pourquoi ?

**Algorithme non déterministe (version $\mathcal{NP}$) :**

1. “Deviner” (non déterminisme) une valeur pour chaque case vide.
2. Vérifier que la grille obtenue respecte les règles.

La vérification se fait en $O(n^3)$ comparaisons (vérifier chaque ligne, colonne et carré). C'est polynomial. Donc le Sudoku $\in \mathcal{NP}$.

**Algorithme déterministe (version brute force) :** Explorer **toutes** les façons de remplir la grille. Il y a au plus $n^{n^2}$ grilles possibles. Pour chacune, la vérification prend $O(n^3)$. Total : $O(n^{n^2+3})$. C'est **exponentiel** et inutilisable en pratique.

> [!tip] À vous de jouer !
> Cela illustre parfaitement l'écart entre $\mathcal{P}$ et $\mathcal{NP}$ : vérifier une solution de Sudoku est facile (polynomial), mais **trouver** une solution semble beaucoup plus difficile.
