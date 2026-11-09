---
type: exemple
matiere: Évaluation de programmes
theme: Complexité
chapitre: 1
cours: "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"
resume: "Essayer toutes les combinaisons de 25 cartes prendrait 490 millions d'années"
liens: ["[[Problème traitable et non traitable]]", "[[Complexité d'un algorithme]]", "[[Algorithme]]"]
tags: [evalprog, exemple]
---
> [!example] Problème : puzzle des singes
> **Données :** un ensemble de cartes carrées dont l'orientation est donnée et dont les côtés représentent le bas ou le haut d'un singe.
> **Question :** Peut-on arranger ces cartes pour former un grand carré tel que les moitiés de singes se correspondent ?

Un algorithme naïf pour résoudre ce problème : essayer *toutes les combinaisons* possibles de cartes. Si on en trouve une qui marche, on répond oui. Sinon, non.

Ça marche ? Techniquement, oui. L'algorithme finit toujours par s'arrêter et donne toujours la bonne réponse.

**Mais** : avec 25 cartes (un carré de $5 \times 5$), dans le pire des cas, il faut tester $25!$ combinaisons. $25!$ est un nombre à **26 chiffres**. Un ordinateur testant 1 milliard de combinaisons par seconde mettrait **490 millions d'années**.

![[Puzzle des singes - instance.png]]

*Figure : Une instance du problème des singes.*
