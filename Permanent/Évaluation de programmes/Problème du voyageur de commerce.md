---
type: concept
matiere: Évaluation de programmes
theme: Problèmes NP-complets
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Existe-t-il un tour de toutes les villes de longueur au plus B ?"
liens: ["[[Problème NP-complet]]", "[[Problème NP-difficile]]", "[[Stratégies face à la NP-complétude]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"]
tags: [evalprog, concept, definition]
---
> [!abstract] Problème du voyageur de commerce
> **Données :** $n$ villes et les distances entre elles, un budget $B$.
> **Question :** Existe-t-il un tour passant par toutes les villes et revenant au point de départ dont la longueur totale est $\le B$ ?

> [!note] Pause café
> Imaginez un livreur Amazon qui doit livrer 100 colis dans 100 villes différentes et revenir à l'entrepôt. Trouver le trajet le plus court est un cauchemar algorithmique. Pourtant, si quelqu'un vous *donne* un trajet, vérifier que sa longueur est inférieure à $B$ est trivial : il suffit d'additionner les distances.
