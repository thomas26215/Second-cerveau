---
type: methode
matiere: Évaluation de programmes
theme: Outils mathématiques
cours: "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"
td: "5 à 8"
resume: "Écrire A ⇒ B, puis prouver ¬B ⇒ ¬A, ou supposer A et ¬B jusqu'à une contradiction"
liens: ["[[Règles de logique usuelles]]", "[[Contraposée dans une réduction]]", "[[n³ n'est pas un O(n²)]]", "[[Montrer qu'un langage n'est pas RE]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Écrire l'énoncé** sous la forme $A \Rightarrow B$.
2. **Choisir la technique.**
    - Contraposée : on prouve $\neg B \Rightarrow \neg A$ à la place.
    - Absurde : on suppose $A$ vrai et $B$ faux.
3. **Partir de l'hypothèse** : $\neg B$ pour la contraposée, ou $A$ et $\neg B$ pour l'absurde.
4. **Dérouler les conséquences.** Pour la contraposée, on arrive à $\neg A$. Pour l'absurde, on arrive à une contradiction.
5. **Conclure** : $A \Rightarrow B$ est vrai.
