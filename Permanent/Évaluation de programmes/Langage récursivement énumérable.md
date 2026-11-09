---
type: concept
matiere: Évaluation de programmes
theme: Modèles de calcul
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Un énumérateur produit exactement ses mots ; synonyme de semi-décidable"
liens: ["[[Énumérateur]]", "[[Langage décidable]]", "[[Langage semi-décidable]]", "[[Classes R, RE et co-RE]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]"]
tags: [evalprog, concept, definition]
---
> [!important] À retenir
> Un langage $L$ est **récursivement énumérable** (ou **semi-décidable**) s'il existe un [[Énumérateur|énumérateur]] qui produit exactement les mots de $L$ (éventuellement dans le désordre et avec des répétitions).

> [!note] Pause café
> Pensez à un énumérateur comme un distributeur de billets de loterie. Il imprime des billets un par un. Certains sont gagnants (les mots du langage). Si vous attendez assez longtemps, vous verrez apparaître tous les billets gagnants. Mais vous ne saurez jamais quand il a *fini* d'en produire, peut-être qu'un autre billet gagnant arrivera dans 5 minutes, peut-être jamais.

**Résultat fondamental :** Un langage $L$ est semi-décidable si et seulement s'il existe une machine de Turing qui **accepte** tous les mots de $L$ (mais peut boucler sur les mots hors de $L$).

**Conséquence :** Un langage est **décidable** si et seulement si lui-même *et* son complémentaire sont semi-décidables.

La semi-décidabilité est une notion “à moitié” : la machine peut dire “oui” de manière fiable, mais elle est incapable de dire “non” de manière fiable. Elle reste silencieuse (boucle indéfiniment) quand la réponse est non.
