---
type: exemple
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "Un sous-ensemble, une affectation ou une coloration de taille O(n), vérifiés en temps polynomial"
liens: ["[[Montrer qu'un problème est dans NP]]", "[[Pourquoi SAT est dans NP]]", "[[Problèmes de graphes classiques]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
| Étape | ENSEMBLE STABLE | CLIQUE | SAT | 3-COLORATION |
| --- | --- | --- | --- | --- |
| 1. Certificat | un sous-ensemble $S$ de sommets | un sous-ensemble $S$ de $k$ sommets | une valeur vrai/faux pour chaque variable | une couleur (1, 2 ou 3) par sommet |
| 2. Taille | $O(n)$ | $O(n)$ | une valeur par variable | $O(n)$ |
| 3. Vérification | taille de $S \geq k$, puis aucune arête n'a ses deux bouts dans $S$ | taille de $S \geq k$, puis toutes les paires de $S$ sont reliées | on évalue chaque clause | pour chaque arête $(u, v)$, $\text{couleur}(u) \neq \text{couleur}(v)$ |
| 4. Complexité | $O(n + m)$ | $O(k^2)$ paires | linéaire en la taille de la formule | $O(m)$ |
| 5. Conclusion | dans NP | dans NP | dans NP | dans NP |
