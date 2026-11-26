---
type: concept
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "Les six récurrences à reconnaître : n, log n, Θ(n), n log n, 2^n − 1, φ^n"
liens: ["[[Master Theorem]]", "[[Complexité des tours de Hanoï]]", "[[Complexité de Fibonacci naïf]]", "[[Complexité de l'exponentiation rapide]]", "[[Comparaison des tris par insertion et fusion]]"]
tags: [evalprog, concept, hors-cours, revision, formule]
---
| Récurrence | Résultat | Exemple |
| --- | --- | --- |
| $T(n) = T(n-1) + 1$ | $n$, donc $O(n)$ | puissance1 |
| $T(n) = T(n/2) + 1$ | $\lfloor \log_2 n \rfloor + 1$, donc $O(\log n)$ | puissance2 |
| $T(n) = 2T(n/2) + 1$ | $\Theta(n)$ | puissance3 |
| $T(n) = 2T(n/2) + n$ | $\Theta(n \log n)$ | tri fusion |
| $T(n) = 2T(n-1) + 1$ | $2^n - 1$, exponentiel | Hanoï |
| $T(n) = T(n-1) + T(n-2) + 1$ | $\Theta(\varphi^n)$ avec $\varphi \approx 1{,}618$, exponentiel | Fibonacci naïf |
