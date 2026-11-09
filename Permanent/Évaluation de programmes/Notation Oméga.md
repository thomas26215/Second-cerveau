---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "f = Ω(g) : à partir d'un certain rang, f(n) ≥ c·g(n)"
liens: ["[[Notation grand-O]]", "[[Notation Thêta]]"]
tags: [evalprog, concept, definition, formule]
---
> [!important] À retenir
> $f = \Omega(g)$ (“$f$ est **au moins** de l'ordre de $g$”) si :
>
> $$\exists c \in \mathbb{R}^{+*},\ \exists n_0 \in \mathbb{N},\ \forall n > n_0,\ f(n) \ge c \cdot g(n)$$
>
> En clair : à partir d'un certain rang, $f(n)$ ne descend jamais en dessous d'un multiple de $g(n)$.
