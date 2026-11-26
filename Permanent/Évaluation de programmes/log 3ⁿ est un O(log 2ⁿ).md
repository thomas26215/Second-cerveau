---
type: exemple
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "log 3ⁿ = n log 3 et log 2ⁿ = n log 2 : le rapport vaut la constante log 3 / log 2 ≈ 1,585"
liens: ["[[Prouver ou réfuter f = O(g)]]", "[[Règles de calcul sur la notation O]]", "[[Règles de calcul sur les puissances et les logs]]"]
tags: [evalprog, exemple, hors-cours, revision, piege-qcm]
---
1. **Simplifier** avec $\log(a^n) = n \log a$ : $\log 3^n = n \log 3$ et $\log 2^n = n \log 2$.
2. **Définition** : on cherche $C$ tel que $n \log 3 \leq C \cdot n \log 2$.
3. **Diviser par $n \log 2$** : $C = \dfrac{\log 3}{\log 2} \approx 1{,}585$.
4. **Cette constante existe** et l'inégalité est vraie pour tout $n \geq 1$.
5. **Conclure** : $\log 3^n = O(\log 2^n)$.
