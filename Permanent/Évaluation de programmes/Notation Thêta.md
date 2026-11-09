---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "f = Θ(g) : f est encadrée, même comportement asymptotique que g"
liens: ["[[Notation grand-O]]", "[[Notation Oméga]]", "[[Comparaison des tris par insertion et fusion]]"]
tags: [evalprog, concept, definition, formule, piege-qcm]
---
La notation $O$ donne une **borne supérieure**. Pour comparer plus finement deux algorithmes, on utilise aussi la notation $\Theta$ :

> [!important] À retenir
> $f = \Theta(g)$ (“$f$ est du même ordre de grandeur que $g$”) si :
>
> $$\exists c_1, c_2 \in \mathbb{R}^{+*},\ \exists n_0 \in \mathbb{N},\ \forall n > n_0,\ c_2 \cdot g(n) \le f(n) \le c_1 \cdot g(n)$$
>
> $\Theta$ est plus précis que $O$ : il **encadre** $f$ (au lieu de juste la majorer). Si $f = \Theta(g)$, on dit que $f$ et $g$ ont le même **comportement asymptotique**.

> [!tip] À vous de jouer !
> En résumé : $f = O(g)$ dit “$f$ ne dépasse pas $g$” (c'est une inégalité). $f = \Theta(g)$ dit “$f$ se comporte comme $g$” (c'est une égalité d'ordre de grandeur).
> Analogie : si $f = O(g)$ équivaut à $a \le b$, alors $f = \Theta(g)$ équivaut à $a = b$ (à des constantes près).
