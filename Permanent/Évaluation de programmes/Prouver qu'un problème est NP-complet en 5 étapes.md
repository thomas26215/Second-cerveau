---
type: methode
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "L dans NP, choisir un NP-complet connu, le réduire vers L, transitivité, conclure NP-complet"
liens: ["[[Prouver qu'un problème est NP-complet]]", "[[Montrer qu'un problème est dans NP]]", "[[Construire une réduction polynomiale]]", "[[Problème NP-complet]]", "[[NP-complétude de la 3-coloration]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Montrer que $L$ est dans NP** avec la méthode [[Montrer qu'un problème est dans NP]].
2. **Choisir un problème déjà connu NP-complet**, par exemple 3-SAT ou CLIQUE.
3. **Le réduire vers $L$** avec la méthode [[Construire une réduction polynomiale]] : connu $\leq_p L$.
4. **Utiliser la transitivité** : tout problème de NP se réduit au problème connu, donc à $L$. $L$ est NP-difficile.
5. **Conclure** : $L$ est dans NP et NP-difficile, donc NP-complet.
