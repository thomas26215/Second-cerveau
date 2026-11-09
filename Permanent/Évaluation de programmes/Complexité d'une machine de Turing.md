---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Ct(n) et Ce(n) dans le pire cas, avec Ce(n) ≤ Ct(n) + n"
liens: ["[[Machine de Turing]]", "[[Complexité en temps et en espace]]", "[[Complexité d'une machine non déterministe]]", "[[Classes DTime, DSpace, NTime et NSpace]]"]
tags: [evalprog, concept, definition, formule]
---
Pour une [[Machine de Turing|machine de Turing]] $M$ et un mot d'entrée $\omega$ :

- $c_t(\omega)$ = nombre d'**étapes de calcul** pour traiter $\omega$.
- $c_e(\omega)$ = nombre de **cases du ruban** utilisées pour traiter $\omega$.

> [!tip] À vous de jouer !
> Mais un même algorithme peut mettre plus ou moins de temps selon l'entrée ! Trier une liste déjà triée, c'est rapide. Trier une liste dans le désordre total, c'est long. Comment résumer ça en un seul chiffre ?

On regroupe les entrées par **taille** $n = |\omega|$ (nombre de symboles du mot) et on prend le **pire cas** :

> [!important] À retenir
> - $C_t(n) = \sup\{c_t(\omega) : |\omega| = n\}$
>   (complexité en **temps** dans le pire cas pour des entrées de taille $n$)
> - $C_e(n) = \sup\{c_e(\omega) : |\omega| = n\}$
>   (complexité en **espace** dans le pire cas pour des entrées de taille $n$)

> [!important] À retenir
> **Relation fondamentale entre temps et espace :** pour toute machine de Turing et toute entrée de taille $n$ :
>
> $$C_e(n) \le C_t(n) + n$$
>
> L'espace utilisé ne peut pas dépasser le nombre d'étapes de calcul plus la taille de l'entrée. La raison est simple : à chaque étape, la tête peut visiter au plus une nouvelle case du ruban.
