---
type: exemple
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "3-COLORATION est dans NP et 3-SAT s'y réduit (admis), donc elle est NP-complète"
liens: ["[[Prouver qu'un problème est NP-complet en 5 étapes]]", "[[Coloration de graphe]]", "[[3-SAT]]", "[[Certificats de l'ensemble stable, de la clique, de SAT et de la 3-coloration]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Dans NP** : le certificat est une couleur par sommet, vérifiée en $O(m)$ ([[Certificats de l'ensemble stable, de la clique, de SAT et de la 3-coloration]]).
2. **Problème connu** : 3-SAT est NP-complet.
3. **Réduction** : 3-SAT $\leq_p$ 3-COLORATION (admis).
4. **Transitivité** : tout problème de NP se réduit à 3-SAT, donc à 3-COLORATION.
5. **Conclusion** : 3-COLORATION est NP-complet.
