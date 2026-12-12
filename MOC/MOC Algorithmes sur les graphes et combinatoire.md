---
type: moc
matiere: Algorithmes sur les graphes et combinatoire
tags: [moc, agc]
aliases: [MOC AGC, AGC, Graphes et combinatoire]
---
# MOC Algorithmes sur les graphes et combinatoire

Fiche : [[Fiche de révision - Algorithmes sur les graphes et combinatoire]]
Examen : **27 janvier 2027**, 3 h, sans document

## Examen
| Note | En une ligne |
| --- | --- |
| [[Réussir l'examen d'AGC]] | 3 exercices : graphe, glouton ou dynamique, programmation linéaire |
| [[Objets algorithmiques autorisés en AGC]] | Liste, File, Pile et leurs fonctions |
| [[Pièges de l'examen d'AGC]] | Ce qui coûte des points |

## Graphes
| Note | En une ligne |
| --- | --- |
| [[Graphe, sommet, arête et arc]] | G(V, E), orienté ou non, sous-graphe, graphe partiel |
| [[Adjacence, incidence et successeurs]] | Γ(x), successeur, prédécesseur |
| [[Chemin, chaîne, cycle et circuit]] | Longueur, élémentaire, circuit |
| [[Distance, diamètre et degré]] | Somme des degrés = 2 \|E\| |
| [[Caractérisation des graphes]] | Complémentaire, inverse, complet, biparti, planaire |
| [[Représenter un graphe en mémoire]] | Matrice, FS/APS, listes de voisins |
| [[Bordure et parcours d'un graphe]] | Largeur = premier ouvert, profondeur = dernier ouvert |
| [[Parcours en largeur]] | File, distances, pères |
| [[Parcours en profondeur]] | Pile ou récursion |
| [[Retrouver un chemin avec le tableau des pères]] | Remonter puis dépiler |
| [[Algorithme de Dijkstra]] | Poids positifs, origine unique |
| [[Algorithme de Floyd-Warshall]] | Tous les couples, O(n³) |
| [[Fermeture transitive]] | A* = A + … + Aⁿ⁻¹ |
| [[Connexité et forte connexité]] | Chaîne contre chemin, composantes |
| [[Calculer les composantes connexes]] | Parcours relancés, Tarjan |
| [[Arbre, forêt et arborescence]] | n − 1 arêtes, racine, profondeur |
| [[Trier avec un arbre binaire]] | Exemple de l'examen 2026 |

## Programmation linéaire
| Note | En une ligne |
| --- | --- |
| [[Optimisation combinatoire]] | Pourquoi l'énumération ne suffit pas |
| [[Programme linéaire]] | Variables, objectif, contraintes |
| [[Forme canonique et forme standard]] | Conversions, variables d'écart |
| [[Résolution graphique d'un programme linéaire]] | Polygone et droite objectif |
| [[Méthode du simplexe]] | Variable entrante, contrainte la plus stricte, pivot |
| [[Réduire un programme linéaire à deux variables]] | Éliminer une variable avec une égalité |
| [[Vente de fruits par programmation linéaire]] | Exemple de l'examen 2026 |

## Programmation dynamique
| Note | En une ligne |
| --- | --- |
| [[Programmation dynamique]] | Principe de Bellman |
| [[Mémoïsation]] | Fibonacci en O(n) |
| [[Concevoir un algorithme de programmation dynamique]] | 4 étapes, sac à dos |
| [[Algorithme de Bellman-Ford]] | Poids négatifs, O(nm) |

## Programmation gloutonne
| Note | En une ligne |
| --- | --- |
| [[Programmation gloutonne]] | Choix local, optimal seulement si prouvé |
| [[Prouver qu'un algorithme glouton est optimal ou non]] | Contre-exemple, échange, absurde |
| [[Glouton ou dynamique]] | Descendant contre ascendant |
| [[Arbre couvrant de poids minimal]] | Borůvka, Kruskal, Prim |
| [[Coloration gloutonne d'un graphe]] | Heuristique, pas optimale |
| [[Problème du choix d'activités]] | Date de fin croissante, preuve |

## Cycles
| Note | En une ligne |
| --- | --- |
| [[Cycles eulériens et postier chinois]] | Degrés pairs |
| [[Cycles hamiltoniens et approximation du voyageur de commerce]] | NP-complet, facteur 2 |

## Toutes les notes (Algorithmes sur les graphes et combinatoire)
```base
filters:
  and:
    - 'matiere == "Algorithmes sur les graphes et combinatoire"'
views:
  - type: table
    name: Notes AGC
    order:
      - file.name
      - type
      - theme
      - resume
```
