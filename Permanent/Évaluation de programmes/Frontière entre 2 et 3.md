---
type: concept
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "1-SAT, 2-SAT et 2-COLORATION sont dans P ; 3-SAT, 3-COLORATION, TSP et sac à dos sont NP-complets ; χ(G) est NP-difficile"
liens: ["[[3-SAT]]", "[[Coloration de graphe]]", "[[Graphe 2-coloriable]]", "[[Complexité pseudo-polynomiale]]", "[[Règles de logique usuelles]]", "[[Frontière entre P et NP]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
| Problème | Classe | Pourquoi |
| --- | --- | --- |
| 1-SAT | P | Chaque clause impose une variable. On vérifie qu'il n'y a pas de contradiction, en $O(m)$ |
| 2-SAT | P | Graphe d'implications, en $O(n + m)$ |
| 3-SAT, SAT | NP-complet | [[Théorème de Cook-Levin\|Cook-Levin]] |
| 2-COLORATION | P | Parcours BFS en alternant les couleurs, en $O(n + m)$ |
| 3-COLORATION | NP-complet | [[NP-complétude de la 3-coloration]] |
| $k$-coloration avec $k = n$ | toujours possible | Une couleur différente par sommet |
| TSP (version décisionnelle) | NP-complet | |
| Sac à dos (version décisionnelle) | NP-complet | $O(nW)$ n'est que pseudo-polynomial |
| Nombre chromatique $\chi(G)$ | NP-difficile | |
