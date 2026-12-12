---
type: fiche
matiere: Algorithmes sur les graphes et combinatoire
titre: "L'essentiel d'AGC pour l'examen"
moc: "[[MOC Algorithmes sur les graphes et combinatoire]]"
examen: 2027-01-27
resume: "Structures de données et algorithmes sur les graphes, programmation linéaire (graphique et simplexe), programmation dynamique et gloutonne, cycles"
liens: ["[[Réussir l'examen d'AGC]]", "[[Pièges de l'examen d'AGC]]", "[[MOC Algorithmes sur les graphes et combinatoire]]"]
tags: [agc, fiche, revision]
---
> [!summary] L'essentiel
> L'examen dure 3 h, sans document, et a toujours la même forme : un **algorithme sur un graphe ou un arbre**, un problème à traiter en **glouton puis en dynamique**, et un **programme linéaire** à modéliser puis résoudre graphiquement et au simplexe. Les points se gagnent avec des algorithmes complets, commentés, écrits uniquement avec Liste, File et Pile, et des réponses toujours justifiées.

## L'examen

![[Réussir l'examen d'AGC]]

### Les seuls objets autorisés

![[Objets algorithmiques autorisés en AGC]]

## 1. Graphes : définitions

![[Graphe, sommet, arête et arc]]

![[Adjacence, incidence et successeurs]]

![[Chemin, chaîne, cycle et circuit]]

![[Distance, diamètre et degré]]

![[Caractérisation des graphes]]

## 2. Graphes : structures de données

![[Représenter un graphe en mémoire]]

## 3. Graphes : parcours et chemins

![[Bordure et parcours d'un graphe]]

### Parcours en largeur

![[Parcours en largeur]]

### Parcours en profondeur

![[Parcours en profondeur]]

### Retrouver un chemin

![[Retrouver un chemin avec le tableau des pères]]

### Plus courts chemins

![[Algorithme de Dijkstra]]

![[Algorithme de Floyd-Warshall]]

![[Fermeture transitive]]

## 4. Graphes : connexité et arbres

![[Connexité et forte connexité]]

![[Calculer les composantes connexes]]

![[Arbre, forêt et arborescence]]

### Exemple d'examen : trier avec un arbre binaire

![[Trier avec un arbre binaire]]

## 5. Optimisation combinatoire

![[Optimisation combinatoire]]

## 6. Programmation linéaire

![[Programme linéaire]]

![[Forme canonique et forme standard]]

### Méthode graphique

![[Résolution graphique d'un programme linéaire]]

### Méthode du simplexe

![[Méthode du simplexe]]

### Trois variables et une égalité

![[Réduire un programme linéaire à deux variables]]

### Exemple d'examen : la vente de fruits

![[Vente de fruits par programmation linéaire]]

## 7. Programmation dynamique

![[Programmation dynamique]]

![[Mémoïsation]]

### Méthode en 4 étapes

![[Concevoir un algorithme de programmation dynamique]]

![[Algorithme de Bellman-Ford]]

## 8. Programmation gloutonne

![[Programmation gloutonne]]

### Prouver ou réfuter l'optimalité

![[Prouver qu'un algorithme glouton est optimal ou non]]

![[Glouton ou dynamique]]

### Les exemples

![[Arbre couvrant de poids minimal]]

![[Coloration gloutonne d'un graphe]]

![[Problème du choix d'activités]]

## 9. Cycles

![[Cycles eulériens et postier chinois]]

![[Cycles hamiltoniens et approximation du voyageur de commerce]]

## Pièges classiques

![[Pièges de l'examen d'AGC]]

## S'entraîner

| Sujet | Contenu | Corrigé |
| --- | --- | --- |
| Examen 2025 (`Graphes - exam2425.pdf`) | couper un graphe, damier, tablettes de chocolat | non |
| Examen 2026 (`Graphes - AGC-exam2526.pdf`) | arbre binaire, sous-séquence, vente de fruits | `Graphes - Correction-AGC-exam2526.pdf` |
| Exercices | `ExosAlgoGraphes`, `ExosProgDyn`, `ExosProgGlouton`, `ExosProgLin` | à la fin de chaque fichier |
