---
type: fiche
matiere: Évaluation de programmes
titre: "Problèmes NP-complets classiques et stratégies"
td: 8
moc: "[[MOC Évaluation de programmes]]"
resume: "SAT, TSP, sac à dos et 3-coloration sont NP-complets ; passer de 2 à 3 fait basculer ; élagage, approximation, heuristiques, FPT"
liens: ["[[Problème SAT]]", "[[Problème du voyageur de commerce]]", "[[Problème du sac à dos]]", "[[Coloration de graphe]]", "[[Stratégies face à la NP-complétude]]", "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"]
tags: [evalprog, fiche, revision]
---
> [!summary] L'essentiel
> SAT, le voyageur de commerce, le sac à dos et la 3-coloration sont NP-complets. Passer de 2 à 3 (2-SAT contre 3-SAT, 2-coloration contre 3-coloration) fait basculer de « facile » à « dur ». En pratique, on s'en sort avec l'élagage, l'approximation, les heuristiques et la complexité paramétrée.

## Définitions

![[Vocabulaire des problèmes NP-complets classiques]]

## Résultats à connaître

### La frontière entre 2 et 3

![[Frontière entre 2 et 3]]

![[Graphe 2-coloriable]]

### Le nombre de possibilités à essayer

![[Nombre de candidats du TSP et du sac à dos]]

### Pourquoi O(nW) n'est pas polynomial

![[Complexité pseudo-polynomiale]]

### Les 4 stratégies face à un problème NP-difficile

![[Quatre stratégies face à un problème NP-difficile]]

## Méthodes

Il y a quatre types de questions dans ce TD. Chacun a sa méthode en 5 étapes.

### Méthode A — Résoudre une petite instance par énumération

![[Résoudre une petite instance par énumération]]

### Méthode B — Évaluer une formule SAT

![[Évaluer une formule SAT]]

### Méthode C — Montrer qu'une version décisionnelle est dans NP

C'est la méthode A de la [[Fiche 3 - P, NP et NP-complétude (TD 7)|fiche 3]] :

![[Montrer qu'un problème est dans NP]]

### Méthode D — Appliquer l'heuristique du plus proche voisin (TSP)

![[Heuristique du plus proche voisin]]

## Exemples du TD

### Méthode A : le TSP à 4 villes

![[TSP à 4 villes par énumération]]

### Méthode A : le sac à dos (W = 10)

![[Sac à dos à 4 objets par énumération]]

### Méthode B : évaluer une formule 3-SAT

![[Évaluation d'une formule 3-SAT]]

### Méthode C : TSP et sac à dos sont dans NP

![[TSP et sac à dos sont dans NP]]

### Méthode D : plus proche voisin depuis A

![[Plus proche voisin sur le TSP à 4 villes]]

### Exercice 4 : la 2-coloration du graphe biparti

![[2-coloration d'un graphe biparti]]

## Pièges classiques

![[Pièges des problèmes NP-complets]]
