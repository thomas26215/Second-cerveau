---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "Exact avec élagage, approximation, heuristiques, complexité paramétrée : principe et garantie"
liens: ["[[Stratégies face à la NP-complétude]]", "[[Heuristique du plus proche voisin]]", "[[Problème NP-difficile]]"]
tags: [evalprog, concept, hors-cours, revision]
---
| Stratégie | Principe | Garantie ? |
| --- | --- | --- |
| Exact avec élagage (backtracking, branch and bound) | On explore, mais on coupe les branches inutiles | Solution optimale, mais temps exponentiel dans le pire cas |
| Approximation | Algorithme polynomial, solution proche de l'optimum | Oui : un ratio prouvé (Christofides : $\leq 1{,}5 \times$ l'optimum pour le TSP métrique) |
| Heuristiques et métaheuristiques | Recuit simulé, algorithmes génétiques, recherche tabou, plus proche voisin | Non |
| Complexité paramétrée (FPT) | $f(k) \times n^c$ : l'explosion reste dans un petit paramètre $k$ | Exact, et rapide si $k$ est petit |
