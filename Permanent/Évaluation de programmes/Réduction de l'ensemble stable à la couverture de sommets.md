---
type: exemple
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "ENSEMBLE STABLE ≤p COUVERTURE DE SOMMETS : même graphe avec n − k, car V \\ S couvre toutes les arêtes"
liens: ["[[Construire une réduction polynomiale]]", "[[Problème de l'ensemble indépendant]]", "[[Problèmes de graphes classiques]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Instance de $A$** : un graphe $G$ à $n$ sommets et un entier $k$.
2. **Instance de $B$** : le même graphe $G$, avec l'entier $n - k$.
3. **Équivalence** : $S$ est stable de taille $\geq k$ $\Leftrightarrow$ aucune arête n'a ses deux bouts dans $S$ $\Leftrightarrow$ toute arête a au moins un bout hors de $S$ $\Leftrightarrow$ $V \setminus S$ (les sommets hors de $S$) est une couverture de taille $\leq n - k$.
4. **Polynomial** : il suffit de calculer $n - k$, en $O(1)$.
5. **Conclusion** : ENSEMBLE STABLE $\leq_p$ COUVERTURE DE SOMMETS.
