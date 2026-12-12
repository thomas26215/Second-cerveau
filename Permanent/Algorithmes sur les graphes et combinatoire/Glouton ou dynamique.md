---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation gloutonne
chapitre: 4
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Les deux reposent sur la sous-structure optimale ; le glouton fait un choix local avant les sous-problèmes (descendant), le dynamique part des sous-problèmes (ascendant)"
liens: ["[[Programmation gloutonne]]", "[[Programmation dynamique]]", "[[Prouver qu'un algorithme glouton est optimal ou non]]"]
tags: [agc, concept, hors-cours, revision, piege-qcm]
---
| | Programmation gloutonne | Programmation dynamique |
| --- | --- | --- |
| Sous-structure optimale | nécessaire | nécessaire |
| Sens du calcul | **descendant** : un choix local, puis un seul sous-problème | **ascendant** : tous les sous-problèmes d'abord, puis le choix |
| Choix | fait sans connaître les résultats des sous-problèmes | fait en comparant les résultats des sous-problèmes |
| Optimalité | seulement si elle est **prouvée** | garantie si la sous-structure est optimale |
| Coût | faible (souvent un tri puis un passage) | plus élevé, et de la mémoire pour le tableau |

- Un problème qui a une solution gloutonne optimale peut aussi se résoudre en dynamique.
- L'inverse est faux dès qu'il faut choisir entre plusieurs alternatives dont on ne connaît la valeur qu'après les sous-problèmes (sac à dos, plus grande sous-séquence commune, damier).
- À l'examen, un même problème est souvent traité **des deux façons** : un glouton (souvent pas optimal, à réfuter par un contre-exemple), puis une solution dynamique optimale.
