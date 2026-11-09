---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "La constante ne change pas la nature de la croissance"
liens: ["[[Notation grand-O]]", "[[Notation Thêta]]", "[[Hiérarchie des vitesses]]"]
tags: [evalprog, concept]
---
> [!tip] À vous de jouer !
> Pourquoi les constantes n'ont-elles pas d'importance ? Parce qu'un algorithme en $3n^2$ et un autre en $100n^2$ ont le même *comportement asymptotique* : quand $n$ double, le temps est multiplié par 4 dans les deux cas. La constante ne change pas la *nature* de la croissance.
> En revanche, $n^2$ et $2^n$ ont des comportements fondamentalement différents : quand $n$ double, $n^2$ est multiplié par 4, mais $2^n$ est élevé *au carré*. C'est une différence qualitative, pas quantitative.
