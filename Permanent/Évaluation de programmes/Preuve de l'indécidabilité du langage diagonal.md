---
type: methode
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Par l'absurde : la case diagonale devrait être à la fois elle-même et son inverse"
liens: ["[[Langage diagonal]]", "[[Preuve directe de l'indécidabilité de l'arrêt]]", "[[Réduction]]"]
tags: [evalprog, methode, preuve]
---
**Preuve** (par l'absurde) :

Supposons que [[Langage diagonal|$L_d$]] soit décidable. Alors il existe une machine de Turing $M$ qui le décide. Comme $M$ est une machine de Turing, elle a un codage, et il existe un indice $j_0$ tel que $M = M_{j_0}$.

Question fatale : est-ce que $\omega_{j_0} \in L(M_{j_0})$ ?

- **Cas 1 :** Supposons $\omega_{j_0} \in L(M_{j_0})$. Puisque $M_{j_0}$ décide $L_d$ (hypothèse), on a $L(M_{j_0}) = L_d$, donc $\omega_{j_0} \in L_d$. Or, par *définition* de $L_d$, $\omega_{j_0} \in L_d$ signifie $\omega_{j_0} \notin L(M_{j_0})$. On obtient simultanément $\omega_{j_0} \in L(M_{j_0})$ et $\omega_{j_0} \notin L(M_{j_0})$. **Contradiction !**
- **Cas 2 :** Supposons $\omega_{j_0} \notin L(M_{j_0})$. Comme $L(M_{j_0}) = L_d$, on a $\omega_{j_0} \notin L_d$. Or, par *définition* de $L_d$, $\omega_{j_0} \notin L_d$ signifie $\omega_{j_0} \in L(M_{j_0})$. On obtient simultanément $\omega_{j_0} \notin L(M_{j_0})$ et $\omega_{j_0} \in L(M_{j_0})$. **Contradiction !**

Dans les deux cas, on arrive à une contradiction. Donc notre hypothèse de départ est fausse : $L_d$ n'est pas décidable. $\square$

**Visualisation par un tableau.** Pour rendre l'argument plus concret, construisons un tableau infini. La ligne $i$ correspond au mot $\omega_i$, la colonne $j$ à la machine $M_j$. On note “A” si $M_j$ accepte $\omega_i$ et “R” sinon.

| | $M_1$ | $M_2$ | $\cdots$ | $M_{j_0}$ | $\cdots$ |
| --- | --- | --- | --- | --- | --- |
| $\omega_1$ | **A** | R | $\cdots$ | A | $\cdots$ |
| $\omega_2$ | R | **R** | $\cdots$ | R | $\cdots$ |
| $\vdots$ | $\vdots$ | $\vdots$ | $\ddots$ | $\vdots$ | |
| $\omega_{j_0}$ | A | R | $\cdots$ | **???** | $\cdots$ |
| $\vdots$ | $\vdots$ | $\vdots$ | | $\vdots$ | $\ddots$ |

Le langage $L_d$ est construit en **inversant la diagonale** (les cases en gras) : $\omega_i \in L_d$ si et seulement si la case diagonale $(i, i)$ contient “R”. Si $M = M_{j_0}$ décidait $L_d$, la colonne $j_0$ serait l'inverse de la diagonale. Mais que vaut la case $(\omega_{j_0}, M_{j_0})$ ? Elle devrait être **à la fois** l'inverse d'elle-même et elle-même. **Contradiction !**

> [!note] Pause café
> Cette preuve a la même structure que le fameux paradoxe du barbier : “Dans un village, le barbier rase tous ceux qui ne se rasent pas eux-mêmes. Qui rase le barbier ?”
> Si le barbier se rase lui-même, alors il ne devrait pas (car il ne rase que ceux qui ne se rasent pas). S'il ne se rase pas, alors il devrait (car le barbier rase ceux qui ne se rasent pas). C'est la même logique auto-référentielle !

> [!question] Quiz rapide
> La preuve de l'indécidabilité de $L_d$ utilise :
> - a) Un argument par induction
> - b) Un argument par l'absurde (contradiction)
> - c) Un argument par récurrence
> - d) Un argument probabiliste

> [!success]- Réponse
> **b)**. On suppose que $L_d$ est décidable, et on montre que cela mène à une contradiction. C'est un raisonnement par l'absurde classique, combiné avec la technique de diagonalisation.
