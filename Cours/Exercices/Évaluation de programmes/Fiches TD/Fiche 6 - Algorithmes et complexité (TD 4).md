---
type: fiche
matiere: Évaluation de programmes
titre: "Algorithmes et complexité : ordres de grandeur et notation O"
td: 4
moc: "[[MOC Évaluation de programmes]]"
resume: "Comparer des croissances, prouver f = O(g), mesurer le gain d'un processeur plus rapide, compter les opérations de boucles imbriquées"
liens: ["[[Notation grand-O]]", "[[Hiérarchie des vitesses]]", "[[Règles de comptage]]", "[[Pourquoi les constantes ne comptent pas]]", "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"]
tags: [evalprog, fiche, revision]
---
> [!summary] L'essentiel
> La complexité dit comment le coût d'un algorithme grandit quand la taille $n$ de l'entrée grandit. On compare les croissances avec la hiérarchie $1 < \log n < n < n \log n < n^2 < 2^n < n!$, on prouve avec la définition de $O$, et on retient qu'aucun processeur ne compense une croissance exponentielle : seul un meilleur algorithme le peut.

## Définitions

![[Vocabulaire des ordres de grandeur]]

## Résultats à connaître

### La hiérarchie des complexités

![[Hiérarchie des complexités]]

### Les règles de calcul sur les puissances et les logs

![[Règles de calcul sur les puissances et les logs]]

### Les règles de calcul sur la notation O

![[Règles de calcul sur la notation O]]

### L'impact d'un processeur plus rapide

![[Gain d'un processeur plus rapide]]

### Les sommes à connaître

![[Sommes usuelles]]

### Pire cas et cas favorables

![[Pire cas et cas favorables]]

## Méthodes

Il y a cinq types de questions dans ce TD. Chacun a sa méthode en 5 étapes.

### Méthode A — Comparer deux ordres de grandeur

![[Comparer deux ordres de grandeur]]

### Méthode B — Prouver ou réfuter f = O(g)

![[Prouver ou réfuter f = O(g)]]

### Méthode C — Calculer le gain d'un processeur plus rapide

![[Calculer le gain d'un processeur plus rapide]]

### Méthode D — Compter les opérations de boucles imbriquées

![[Compter les opérations de boucles imbriquées]]

### Méthode E — Choisir entre plusieurs algorithmes

![[Choisir entre plusieurs algorithmes]]

## Exemples du TD

### Exercice 1 : 10¹⁰⁰ contre 100¹⁰

![[Comparer 10¹⁰⁰ et 100¹⁰]]

### Exercice 1 : n⁵ contre 2ⁿ pour n = 50

![[n⁵ contre 2ⁿ pour n = 50]]

### Exercice 2 : 3ⁿ n'est pas un O(2ⁿ)

![[3ⁿ n'est pas un O(2ⁿ)]]

### Exercice 2 : log 3ⁿ est un O(log 2ⁿ)

![[log 3ⁿ est un O(log 2ⁿ)]]

### Exercice 2 : n³ n'est pas un O(n²)

![[n³ n'est pas un O(n²)]]

### Exercice 4 : choisir entre 2n², 10n et 40 log₂ n

![[Choisir entre 2n², 10n et 40 log₂ n]]

### Exercice 6 : les décompositions en pièces de 1, 2 et 5

![[Compter les décompositions en pièces de 1, 2 et 5]]

### Exercice 7 : la triple boucle

![[Triple boucle imbriquée]]

## Pièges classiques

![[Pièges des ordres de grandeur]]
