---
type: methode
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "Partir d'une instance de A, construire une instance de B, prouver l'équivalence, prouver que c'est polynomial, conclure"
liens: ["[[Réduction polynomiale]]", "[[Conséquences d'une réduction polynomiale]]", "[[Réduction de la clique à l'ensemble stable]]", "[[Réduction de l'ensemble stable à la couverture de sommets]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Partir d'une instance quelconque de $A$**, par exemple $(G, k)$.
2. **Construire une instance de $B$**, par exemple (graphe complémentaire, $k$) ou $(G, n - k)$.
3. **Prouver l'équivalence** : réponse oui pour $A$ $\Leftrightarrow$ réponse oui pour $B$. On enchaîne souvent des $\Leftrightarrow$.
4. **Prouver que la construction est polynomiale**, par exemple $O(n^2)$ ou $O(1)$.
5. **Conclure** : $A \leq_p B$.
