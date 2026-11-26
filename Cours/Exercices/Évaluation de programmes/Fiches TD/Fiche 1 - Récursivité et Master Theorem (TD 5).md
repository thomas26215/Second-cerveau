---
type: fiche
matiere: Évaluation de programmes
titre: "Récursivité et Master Theorem"
td: 5
moc: "[[MOC Évaluation de programmes]]"
resume: "Écrire la récurrence d'un algorithme récursif, puis la résoudre : Master Theorem si on divise n, déroulage si on enlève 1"
liens: ["[[Notation grand-O]]", "[[Notation Thêta]]", "[[Règles de comptage]]", "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"]
tags: [evalprog, fiche, revision]
---
> [!summary] L'essentiel
> Pour analyser un algorithme récursif, on écrit sa récurrence, puis on la résout. Si on divise $n$ ($n/2$), on utilise le Master Theorem. Si on enlève 1 à $n$ ($n-1$), on déroule.

## Définitions

![[Vocabulaire de la récursivité]]

![[Récurrence de type diviser pour régner]]

## Résultats à connaître

![[Master Theorem]]

### Les récurrences classiques

![[Récurrences classiques]]

### Les résultats du TD 5

![[Complexité de la puissance, de Hanoï et de Fibonacci]]

## Méthode : analyser un algorithme récursif en 5 étapes

![[Analyser un algorithme récursif]]

## Exemples du TD

### puissance2 (exponentiation rapide)

![[Complexité de l'exponentiation rapide]]

### puissance3 (le piège)

![[Complexité de puissance3]]

### Tours de Hanoï

![[Complexité des tours de Hanoï]]

### Fibonacci naïf

![[Complexité de Fibonacci naïf]]

## Pièges classiques

![[Pièges de la récursivité]]
