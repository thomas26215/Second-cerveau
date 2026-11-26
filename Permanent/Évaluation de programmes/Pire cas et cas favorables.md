---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Un pire cas exponentiel n'empêche pas certaines entrées d'être rapides : simplexe, tri rapide, backtracking"
liens: ["[[Stratégies face à la NP-complétude]]", "[[Pièges de P et NP]]", "[[Quatre stratégies face à un problème NP-difficile]]"]
tags: [evalprog, concept, hors-cours, revision]
---
La complexité dans le pire cas est une **borne supérieure** : « dans le pire scénario, l'algorithme prendra au plus $O(2^n)$ étapes ». Rien n'empêche certaines entrées d'être traitées beaucoup plus vite.

- **Le simplexe** (programmation linéaire) : pire cas exponentiel (exemples de Klee-Minty), mais polynomial en pratique sur presque tous les problèmes réels.
- **Le tri rapide** : $O(n \log n)$ en moyenne, mais $O(n^2)$ dans le pire cas (tableau déjà trié avec un mauvais pivot).
- **Le backtracking** : $2^n$ branches dans le pire cas, mais très rapide si la solution est trouvée tôt ou si l'élagage coupe l'arbre.
