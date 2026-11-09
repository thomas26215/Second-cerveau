---
type: exemple
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "La suite atteint-elle toujours 1 ? Une version généralisée est indécidable"
liens: ["[[Problème de l'arrêt]]", "[[Réduction]]"]
tags: [evalprog, exemple, histoire]
---
> [!note] Pause café
> **La conjecture de Collatz.**
> Prenez un entier positif $n$. Si $n$ est pair, divisez-le par 2. S'il est impair, calculez $3n + 1$. Recommencez. Par exemple, en partant de 12 :
>
> $$12 \to 6 \to 3 \to 10 \to 5 \to 16 \to 8 \to 4 \to 2 \to 1$$
>
> La **conjecture de Collatz** affirme que cette suite atteint *toujours* 1, quel que soit l'entier de départ. Personne n'a réussi à la prouver (ni à la réfuter) depuis 1937.
> Ce qui est fascinant, c'est que John Conway a montré en 1972 qu'une *version généralisée* de ce problème est **indécidable** par réduction depuis le [[Problème de l'arrêt|problème de l'arrêt]] : il n'existe pas d'algorithme capable de déterminer, pour toute variante de ce type de suite, si elle atteint 1 ou non.
