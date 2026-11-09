---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "f = O(g) : à partir d'un certain rang, f(n) ≤ c·g(n)"
liens: ["[[Notation Oméga]]", "[[Notation Thêta]]", "[[Règles de comptage]]", "[[Complexité en temps et en espace]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"]
tags: [evalprog, concept, definition, formule]
---
> [!important] À retenir
> $f$ est **dominée asymptotiquement** par $g$, noté $f = O(g)$, si :
>
> $$\exists c \in \mathbb{R}^{+*},\ \exists n_0 \in \mathbb{N},\ \forall n > n_0,\ f(n) \le c \cdot g(n)$$
>
> En clair : à partir d'un certain rang, $f(n)$ ne dépasse jamais $g(n)$ fois une constante.

> [!example] Exemple
> - *$3n^2 + 5n + 7 = O(n^2)$ (les termes de degré inférieur et les constantes “disparaissent”)*
> - *$4\log(n) = O(n)$ (le log est dominé par n'importe quel polynôme)*
> - *$2^n = O(3^n)$ (mais $2^n \ne O(n^{100})$ !)*

> [!note] Pause café
> Pensez à la notation $O$ comme à “l'ordre de grandeur”. Quand vous dites “le restaurant est à 5 minutes”, vous ne voulez pas dire exactement 300 secondes. Vous voulez dire que c'est de l'ordre de quelques minutes, pas de quelques heures. La notation $O$ fait la même chose pour les algorithmes.
