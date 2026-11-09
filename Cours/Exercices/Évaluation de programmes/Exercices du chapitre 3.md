---
type: exercice
matiere: Évaluation de programmes
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Labyrinthes, théorème de Rice et réduction"
liens: ["[[Langage décidable]]", "[[Théorème de Rice]]", "[[Réduction]]", "[[Problème de l'acceptation]]"]
tags: [evalprog, exercice]
---
### Exercice 1 Décidabilité et labyrinthes.

On considère un labyrinthe fini représenté par un graphe $G = (V, E)$ où $V$ est l'ensemble des cases libres et $E$ les arêtes entre cases adjacentes. Soit $S$ la case de départ et $F$ la case d'arrivée.

- a) Le problème “existe-t-il un chemin de $S$ à $F$ dans $G$ ?” est-il décidable ? Justifiez.
- b) Proposez un algorithme qui résout ce problème et analysez sa complexité.
- c) Et si le labyrinthe était **infini** (un graphe avec un nombre infini de sommets) ? Le problème serait-il toujours décidable ?

### Exercice 2 Théorème de Rice en pratique.

Pour chacune des propriétés suivantes, dites si elle est décidable ou indécidable, et justifiez (en utilisant le théorème de Rice si applicable) :

- a) “Le programme $P$ contient exactement 3 boucles `for`.”
- b) “Le programme $P$ accepte le mot vide $\varepsilon$.”
- c) “Le programme $P$ s'arrête sur toutes les entrées.”
- d) “Le programme $P$ a un code source de moins de 1000 caractères.”

### Exercice 3 Réduction.

Montrez que le problème suivant est indécidable : “Étant donné une machine de Turing $M$, est-ce que $L(M) = \emptyset$ (la machine n'accepte aucun mot) ?”

*Indication :* réduisez le problème de l'acceptation à ce problème. Construisez, à partir de $(M, \omega)$, une machine $M'$ telle que $L(M') = \emptyset$ si et seulement si $M$ n'accepte pas $\omega$.

### Exercice 4 Cassez le théorème de Rice ! ⭐

Pour chacune des propriétés suivantes d'un programme $P$, dites si le théorème de Rice s'applique (et donc si la propriété est indécidable) ou non. Justifiez.

- a) “$L(P)$ contient au moins un mot de longueur paire.”
- b) “Le code source de $P$ contient la chaîne `"hello"`.”
- c) “$P$ s'exécute en temps polynomial sur toutes les entrées.”
- d) “Le code source de $P$ est un palindrome.”
- e) “$L(P) = \{0^n 1^n \mid n \ge 0\}$.”

*Indice :* les propriétés *sémantiques* (portant sur le langage reconnu, le comportement) sont indécidables par Rice. Les propriétés *syntaxiques* (portant sur le code source) sont décidables.
