---
type: exemple
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "CLIQUE ≤p ENSEMBLE STABLE : même k sur le graphe complémentaire, construit en O(n²)"
liens: ["[[Construire une réduction polynomiale]]", "[[Graphe complémentaire]]", "[[Problème de la clique]]", "[[Problème de l'ensemble indépendant]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Instance de $A$** : un graphe $G$ et un entier $k$.
2. **Instance de $B$** : le graphe complémentaire de $G$, avec le même $k$.
3. **Équivalence** : $S$ est une clique dans $G$ $\Leftrightarrow$ tous les sommets de $S$ sont reliés dans $G$ $\Leftrightarrow$ aucun n'est relié dans le complémentaire $\Leftrightarrow$ $S$ est stable dans le complémentaire.
4. **Polynomial** : on parcourt toutes les paires de sommets et on inverse l'arête, en $O(n^2)$.
5. **Conclusion** : CLIQUE $\leq_p$ ENSEMBLE STABLE.
