---
type: exemple
matiere: Évaluation de programmes
theme: Outils mathématiques
cours: "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"
td: "5 à 8"
resume: "Par l'absurde : n³ ≤ C × n² donnerait n ≤ C pour tout n assez grand, faux pour n = C + 1"
liens: ["[[Prouver par contraposée ou par l'absurde]]", "[[Notation grand-O]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Énoncé** : $n^3$ n'est pas un $O(n^2)$.
2. **Technique** : l'absurde.
3. **Hypothèse** : il existe $C$ tel que $n^3 \leq C \times n^2$ pour $n$ assez grand.
4. **Conséquence** : en divisant par $n^2$, on obtient $n \leq C$, ce qui est faux pour $n = C + 1$. Contradiction.
5. **Conclusion** : $n^3 \neq O(n^2)$.
