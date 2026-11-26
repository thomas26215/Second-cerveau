---
type: fiche
matiere: Évaluation de programmes
titre: "P, NP et NP-complétude"
td: 7
moc: "[[MOC Évaluation de programmes]]"
resume: "P se résout vite, NP se vérifie vite ; prouver qu'un problème est dans NP, construire une réduction, prouver la NP-complétude"
liens: ["[[Classe P]]", "[[Classe NP]]", "[[Vérificateur et certificat]]", "[[Réduction polynomiale]]", "[[Problème NP-complet]]", "[[Prouver qu'un problème est NP-complet]]"]
tags: [evalprog, fiche, revision]
---
> [!summary] L'essentiel
> P regroupe les problèmes qu'on sait résoudre vite, NP ceux dont on sait vérifier vite une solution. Les problèmes NP-complets sont les plus durs de NP : si l'un d'eux est dans P, alors $P = NP$.

## Définitions

![[Vocabulaire de P et NP]]

### Les problèmes de graphes du TD

![[Problèmes de graphes classiques]]

![[Graphe complémentaire]]

## Résultats à connaître

### Les classes

![[Relations entre P, NP et les problèmes NP-complets]]

### Les conséquences d'une réduction A ≤p B

![[Conséquences d'une réduction polynomiale]]

### Les théorèmes et problèmes à connaître

![[Classement des problèmes de graphes et de SAT]]

![[Mur exponentiel de l'ensemble stable]]

## Méthodes

Il y a trois types de questions dans ce TD. Chacun a sa méthode en 5 étapes.

### Méthode A — Montrer qu'un problème est dans NP

![[Montrer qu'un problème est dans NP]]

### Méthode B — Construire une réduction A ≤p B

![[Construire une réduction polynomiale]]

### Méthode C — Prouver qu'un problème L est NP-complet

![[Prouver qu'un problème est NP-complet en 5 étapes]]

## Exemples du TD

### Méthode A : quatre problèmes dans NP

![[Certificats de l'ensemble stable, de la clique, de SAT et de la 3-coloration]]

### Méthode B : CLIQUE ≤p ENSEMBLE STABLE

![[Réduction de la clique à l'ensemble stable]]

### Méthode B : ENSEMBLE STABLE ≤p COUVERTURE DE SOMMETS

![[Réduction de l'ensemble stable à la couverture de sommets]]

### Méthode C : 3-COLORATION est NP-complet

![[NP-complétude de la 3-coloration]]

## Pièges classiques

![[Pièges de P et NP]]
