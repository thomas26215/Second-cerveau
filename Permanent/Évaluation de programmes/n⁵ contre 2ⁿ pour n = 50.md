---
type: exemple
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "50⁵ ≈ 3 × 10⁸ et 2⁵⁰ ≈ 10¹⁵ : n⁵ est négligeable devant 2ⁿ dès n = 50"
liens: ["[[Comparer deux ordres de grandeur]]", "[[Hiérarchie des complexités]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Calculer $n^5$** : $50^5 = 3\,125 \times 10^5 = 3{,}125 \times 10^8$.
2. **Calculer $2^n$** avec $2^{10} \approx 10^3$ : $2^{50} = (2^{10})^5 = 1\,024^5 \approx 1{,}126 \times 10^{15}$.
3. **Rapport** : $\dfrac{1{,}126 \times 10^{15}}{3{,}125 \times 10^8} \approx 3{,}6 \times 10^6$, soit plus de 3 millions.
4. **Conclure** : $n^5$ est totalement négligeable devant $2^n$ dès $n = 50$, et l'écart ne fait que se creuser.
