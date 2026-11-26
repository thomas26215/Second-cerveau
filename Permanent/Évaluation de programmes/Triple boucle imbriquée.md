---
type: exemple
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "pour i de 1 à n, j de 1 à i, k de 1 à j : n(n+1)(n+2)/6 opérations, donc O(n³)"
liens: ["[[Compter les opérations de boucles imbriquées]]", "[[Sommes usuelles]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
```
pour i de 1 à n :
  pour j de 1 à i :
    pour k de 1 à j :
      effectuer une opération élémentaire
```

1. **Une somme par boucle** : $S = \sum_{i=1}^{n} \sum_{j=1}^{i} \sum_{k=1}^{j} 1$.
2. **Boucle sur $k$** : $\sum_{k=1}^{j} 1 = j$.
3. **Remonter** : $\sum_{j=1}^{i} j = \dfrac{i(i+1)}{2}$, puis $S = \sum_{i=1}^{n} \dfrac{i(i+1)}{2} = \dfrac{n(n+1)(n+2)}{6}$.
4. **Vérifier pour $n = 2$** : 1 opération pour $i = 1$, puis $1 + 2 = 3$ pour $i = 2$, soit 4. La formule donne $\dfrac{2 \times 3 \times 4}{6} = 4$ ✓.
5. **Terme dominant** : $S = \dfrac{n^3 + 3n^2 + 2n}{6} = O(n^3)$.
