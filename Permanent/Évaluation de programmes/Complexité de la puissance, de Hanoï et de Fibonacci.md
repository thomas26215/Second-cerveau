---
type: concept
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "puissance1 O(n), puissance2 O(log n), puissance3 Θ(n) ; Hanoï 2^n − 1 ; Fibonacci naïf Θ(φ^n), itératif O(n)"
liens: ["[[Complexité de l'exponentiation rapide]]", "[[Complexité de puissance3]]", "[[Complexité des tours de Hanoï]]", "[[Complexité de Fibonacci naïf]]"]
tags: [evalprog, concept, hors-cours, revision]
---
- **Puissance** : puissance1 est en $O(n)$, puissance2 (exponentiation rapide) est en $O(\log n)$, et puissance3 retombe en $\Theta(n)$.
- **Hanoï** : il faut $2^n - 1$ mouvements. Pour 64 disques, c'est environ $1{,}8 \times 10^{19}$.
- **Fibonacci** : la version naïve est en $\Theta(\varphi^n)$, où $\varphi = (1 + \sqrt{5})/2 \approx 1{,}618$ est le nombre d'or. La version itérative est en $O(n)$ en temps et $O(1)$ en mémoire. Avec les matrices, on descend à $O(\log n)$.
