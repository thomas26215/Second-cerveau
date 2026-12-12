---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Optimisation
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Minimiser ou maximiser une fonction sur des solutions discrètes ; l'énumération explose (2ⁿ) ; d'où le linéaire, le dynamique, le glouton et l'approximation"
liens: ["[[Programme linéaire]]", "[[Programmation dynamique]]", "[[Programmation gloutonne]]", "[[Cycles hamiltoniens et approximation du voyageur de commerce]]"]
tags: [agc, concept, hors-cours, revision]
---
**Optimisation** : modéliser, analyser et résoudre des problèmes qui consistent à **minimiser ou maximiser une fonction** sur un ensemble. La recherche d'un plus court chemin en est un exemple : la fonction objectif est la longueur du chemin.

Un problème est **combinatoire** quand ses solutions sont **discrètes** : il faudrait comparer toutes les combinaisons (tous les chemins, tous les sous-ensembles d'objets). Leur nombre est souvent fini mais **exponentiel** (de l'ordre de $2^n$ chemins entre les feuilles et la racine d'un arbre binaire de hauteur $n$), donc l'énumération devient impossible quand $n$ grandit.

| Technique | Quand l'utiliser | Garantie |
| --- | --- | --- |
| [[Programme linéaire\|Programmation linéaire]] | objectif et contraintes linéaires, variables réelles | optimum exact (simplexe) |
| [[Programmation dynamique]] | sous-structure optimale et sous-problèmes recalculés | optimum exact |
| [[Programmation gloutonne]] | un choix local suffit, prouvé | optimum seulement si prouvé, sinon heuristique |
| Approximation | problème NP-complet (voyageur de commerce) | solution à un facteur garanti de l'optimum |

La programmation linéaire **en nombres entiers** est NP-complète.
