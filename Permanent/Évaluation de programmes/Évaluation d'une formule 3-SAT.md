---
type: exemple
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "Avec tout à vrai, les trois clauses de φ sont vraies : φ est satisfaisable"
liens: ["[[Évaluer une formule SAT]]", "[[3-SAT]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
$$\varphi = (x_1 \vee \neg x_2 \vee x_3) \wedge (\neg x_1 \vee x_2 \vee x_3) \wedge (x_1 \vee x_2 \vee \neg x_3)$$

1. **Affectation** : $x_1 = V$, $x_2 = V$, $x_3 = V$.
2. **Remplacer** : $\neg x_1 = F$, $\neg x_2 = F$, $\neg x_3 = F$.
3. **Clauses** : $(V \vee F \vee V) = V$ ; $(F \vee V \vee V) = V$ ; $(V \vee V \vee F) = V$.
4. **Formule** : les trois clauses sont vraies, donc $\varphi$ est vraie.
5. **Conclusion** : $\varphi$ est satisfaisable. $(V, F, V)$ marche aussi.
