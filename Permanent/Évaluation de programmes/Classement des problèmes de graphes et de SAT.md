---
type: concept
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "Cook-Levin, chaîne CLIQUE ≤p STABLE ≤p COUVERTURE ; CONNEXITÉ dans P, les autres NP-complets"
liens: ["[[Théorème de Cook-Levin]]", "[[Problème SAT]]", "[[3-SAT]]", "[[Problème de la clique]]", "[[Problème de l'ensemble indépendant]]", "[[Coloration de graphe]]", "[[Problèmes de graphes classiques]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
- **Cook-Levin (1971)** : SAT est NP-complet. C'est le tout premier problème NP-complet connu ([[Théorème de Cook-Levin]]).
- **Chaîne de réductions** : CLIQUE $\leq_p$ ENSEMBLE STABLE $\leq_p$ COUVERTURE DE SOMMETS.

| Problème | Classe |
| --- | --- |
| CONNEXITÉ | P (parcours BFS ou DFS en $O(n + m)$) |
| SAT, 3-SAT | NP-complet |
| CLIQUE | NP-complet |
| ENSEMBLE STABLE | NP-complet |
| COUVERTURE DE SOMMETS | NP-complet |
| 3-COLORATION | NP-complet |
