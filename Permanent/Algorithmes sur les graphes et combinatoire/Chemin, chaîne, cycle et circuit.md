---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Chemin (orienté) et chaîne (non orienté), longueur = nombre d'arcs, élémentaire, circuit et cycle ; infinité de chemins s'il y a un circuit"
liens: ["[[Distance, diamètre et degré]]", "[[Connexité et forte connexité]]", "[[Cycles eulériens et postier chinois]]"]
tags: [agc, concept, definition, hors-cours, revision]
---
- **Chemin** (graphe orienté) : suite de sommets $(x_0, x_1, \dots, x_p)$ où chaque sommet est relié au suivant par un arc, $(x_i, x_{i+1}) \in E$.
- **Chaîne** : la même chose dans un graphe **non orienté**, avec des arêtes.
- **Longueur** : le **nombre d'arcs** utilisés. Un chemin de 2 sommets a la longueur 1.
- **Descendant / ascendant** : $y$ est descendant de $x$ s'il est sur un chemin issu de $x$. Avec des circuits, $y$ peut être à la fois ascendant et descendant de $x$.
- **Élémentaire** : les sommets sont deux à deux distincts (sauf si le dernier est égal au premier). Il y a un nombre **fini** de chemins élémentaires.
- **Distincts** : deux chemins de mêmes extrémités qui n'ont en commun que ces extrémités.
- **Circuit** (orienté) / **cycle** (non orienté) : chemin ou chaîne **fermé** ($x_0 = x_p$) de longueur non nulle. Élémentaire s'il ne repasse par aucun sommet.

S'il existe un circuit, il y a une **infinité** de chemins : on peut faire le tour du circuit autant de fois qu'on veut.
