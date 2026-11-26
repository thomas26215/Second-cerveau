---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "1 < log n < n < n log n < n² < n³ < 2ⁿ < n! < nⁿ, avec les valeurs pour n = 20 et la formule de Stirling"
liens: ["[[Hiérarchie des vitesses]]", "[[Notation grand-O]]", "[[Règles de calcul sur la notation O]]", "[[Gain d'un processeur plus rapide]]"]
tags: [evalprog, concept, hors-cours, revision, formule]
---
$$O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2) < O(n^3) < O(2^n) < O(n!)$$

Les deux dernières ($2^n$ et $n!$) sont **superpolynomiales** : elles explosent si vite qu'aucun processeur ne peut les compenser, même pour des entrées modestes.

Pour $n = 20$ :

| Fonction | Valeur |
| --- | --- |
| $2^{20}$ | $1\,048\,576 \approx 10^6$ |
| $20!$ | $\approx 2{,}43 \times 10^{18}$ |
| $20^{20}$ | $\approx 1{,}05 \times 10^{26}$ |

On a donc $2^n \ll n! \ll n^n$. Pour estimer $n!$, on utilise la formule de Stirling :

$$n! \approx \sqrt{2\pi n}\left(\frac{n}{e}\right)^n$$
