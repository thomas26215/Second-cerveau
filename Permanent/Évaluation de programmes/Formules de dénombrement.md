---
type: concept
matiere: Évaluation de programmes
theme: Outils mathématiques
cours: "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"
td: "5 à 8"
resume: "n! pour un ordre, 2^n sous-ensembles, C(n, k) choix, k(k − 1)/2 paires, (n − 1)!/2 tours, 2^n affectations"
liens: ["[[Compter des possibilités]]", "[[Nombre de candidats du TSP et du sac à dos]]", "[[Composition, partie entière supérieure et combinaisons]]", "[[Hiérarchie des vitesses]]"]
tags: [evalprog, concept, hors-cours, revision, formule]
---
| On compte… | Formule | Exemple | Où |
| --- | --- | --- | --- |
| les façons de ranger $n$ objets dans un ordre | $n!$ | 3 objets : $3! = 6$ | TD 4 |
| les sous-ensembles de $n$ objets (tous, vide compris) | $2^n$ | 4 objets : 16 | sac à dos, ensemble stable, SAT |
| les façons de choisir $k$ objets parmi $n$ | $C(n, k) = \dfrac{n!}{k! \times (n-k)!}$ | $C(4, 2) = \dfrac{24}{2 \times 2} = 6$ | ensemble stable naïf |
| les paires parmi $k$ éléments | $C(k, 2) = \dfrac{k(k-1)}{2}$ | 4 sommets : 6 paires | vérifier une clique |
| les tours du TSP avec $n$ villes | $\dfrac{(n-1)!}{2}$ | 4 villes : 3 tours | TD 8 |
| les affectations de $n$ variables | $2^n$ | 3 variables : 8 | SAT |
