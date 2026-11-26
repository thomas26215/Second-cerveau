---
type: methode
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Écrire la définition, diviser par g, regarder si f/g reste borné : une constante C prouve, une limite infinie réfute"
liens: ["[[Notation grand-O]]", "[[Règles de calcul sur la notation O]]", "[[Prouver par contraposée ou par l'absurde]]", "[[n³ n'est pas un O(n²)]]", "[[3ⁿ n'est pas un O(2ⁿ)]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Écrire la définition** : on cherche $C > 0$ tel que $f(n) \leq C \cdot g(n)$ pour $n$ assez grand.
2. **Diviser par $g(n)$** : la condition devient $\dfrac{f(n)}{g(n)} \leq C$.
3. **Étudier le rapport** $\dfrac{f(n)}{g(n)}$ quand $n$ grandit.
4. **Deux cas.** Le rapport reste borné : on donne la constante $C$. Le rapport tend vers l'infini : aucune constante ne marche (on peut le rédiger par l'absurde).
5. **Conclure** : $f = O(g)$, ou $f \neq O(g)$.
