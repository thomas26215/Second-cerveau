---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Complexité, opération élémentaire, notation O, constante cachée, superpolynomial, pire cas"
liens: ["[[Notation grand-O]]", "[[Opération fondamentale]]", "[[Complexité d'un algorithme]]", "[[Hiérarchie des complexités]]"]
tags: [evalprog, concept, hors-cours, revision, definition]
---
| Notion | Définition | Exemple |
| --- | --- | --- |
| [[Complexité d'un algorithme\|Complexité]] | Le nombre d'opérations d'un algorithme en fonction de la taille $n$ de l'entrée | trier $n$ nombres |
| Opération élémentaire | L'opération qu'on compte, celle qui se répète le plus | une comparaison, une multiplication |
| [[Notation grand-O\|$f(n) = O(g(n))$]] | Il existe $C > 0$ et $n_0$ tels que $\forall n \geq n_0$, $f(n) \leq C \cdot g(n)$ | $3n + 5 = O(n)$ |
| Constante cachée | Le facteur que $O$ fait disparaître | le 10 de $10n$ |
| Superpolynomial | Plus rapide que tout polynôme $n^k$ | $2^n$, $n!$ |
| Pire cas | Le nombre d'opérations sur l'entrée la plus défavorable de taille $n$ | tableau déjà trié pour le tri rapide |
