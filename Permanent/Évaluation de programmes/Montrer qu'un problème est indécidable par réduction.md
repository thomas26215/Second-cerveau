---
type: methode
matiere: Évaluation de programmes
theme: Indécidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Partir d'un indécidable connu A, construire f, prouver les deux sens, conclure A ≤m B donc B indécidable"
liens: ["[[Réduction]]", "[[Conséquences d'une réduction many-one]]", "[[Problème de l'acceptation]]", "[[Problème de l'arrêt]]", "[[Langage diagonal]]", "[[Réduction de l'acceptation à l'arrêt]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Choisir un problème connu indécidable $A$** : $L_{acc}$, $L_{HALT}$ ou $L_d$.
2. **Construire $f$.** À partir d'une entrée $x$ de $A$, on fabrique une entrée $f(x)$ de $B$. Le plus souvent, on construit une nouvelle machine $M'$.
3. **Sens 1.** Si $x \in A$, alors $f(x) \in B$.
4. **Sens 2.** Si $x \notin A$, alors $f(x) \notin B$.
5. **Conclure.** $f$ est calculable (on sait écrire le code de $M'$), donc $A \leq_m B$. Comme $A$ est indécidable, $B$ est indécidable.
