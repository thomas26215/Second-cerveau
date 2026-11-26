---
type: concept
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "On compare f(n) à n^(log_b a) : plus petit donne n^(log_b a), même ordre donne n^(log_b a) × log n"
liens: ["[[Récurrence de type diviser pour régner]]", "[[Notation Thêta]]", "[[Analyser un algorithme récursif]]", "[[Récurrences classiques]]"]
tags: [evalprog, concept, hors-cours, revision, theoreme, formule]
---
**Le Master Theorem.** Soit $a \geq 1$, $b > 1$ et :

$$C(n) = a \cdot C\!\left(\frac{n}{b}\right) + f(n)$$

1. Si $f(n) = O(n^{\log_b a - \varepsilon})$ pour un $\varepsilon > 0$, alors $C(n) = \Theta(n^{\log_b a})$.
2. Si $f(n) = \Theta(n^{\log_b a})$, alors $C(n) = \Theta(n^{\log_b a} \times \log n)$.

En français : on compare $f(n)$ à $n^{\log_b a}$.

- Si $f(n)$ est plus petit (d'un facteur $n^\varepsilon$), ce sont les appels récursifs qui coûtent le plus : le résultat est $n^{\log_b a}$.
- Si $f(n)$ est du même ordre, on multiplie par $\log n$.

Un 3e cas existe ($f(n)$ plus grand donne $\Theta(f(n))$), mais il n'est pas dans le TD 5.
