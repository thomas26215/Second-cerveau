---
type: exemple
matiere: Évaluation de programmes
theme: Outils mathématiques
cours: "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"
td: "5 à 8"
resume: "Lacc ≤m L_HALT donne : si L_HALT décidable alors Lacc décidable ; Lacc ne l'est pas, donc L_HALT non plus"
liens: ["[[Prouver par contraposée ou par l'absurde]]", "[[Réduction de l'acceptation à l'arrêt]]", "[[Conséquences d'une réduction many-one]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Énoncé** : « si $L_{HALT}$ est décidable, alors $L_{acc}$ est décidable ». C'est ce que donne $L_{acc} \leq_m L_{HALT}$.
2. **Technique** : la contraposée.
3. **Hypothèse** : $L_{acc}$ n'est pas décidable (c'est connu).
4. **Conséquence** : $L_{HALT}$ n'est pas décidable.
5. **Conclusion** : $L_{HALT}$ est indécidable.
