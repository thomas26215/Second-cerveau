---
type: exemple
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Le rapport 3ⁿ/2ⁿ = (3/2)ⁿ tend vers l'infini : aucune constante C ne le borne"
liens: ["[[Prouver ou réfuter f = O(g)]]", "[[Règles de calcul sur la notation O]]"]
tags: [evalprog, exemple, hors-cours, revision, piege-qcm]
---
1. **Définition** : il faudrait $C > 0$ tel que $3^n \leq C \cdot 2^n$ pour $n$ assez grand.
2. **Diviser par $2^n$** : $\left(\dfrac{3}{2}\right)^n \leq C$.
3. **Étudier le rapport** : $(3/2)^n$ est une exponentielle de base plus grande que 1, elle tend vers l'infini.
4. **Aucune constante** ne peut la borner.
5. **Conclure** : $3^n \neq O(2^n)$.
