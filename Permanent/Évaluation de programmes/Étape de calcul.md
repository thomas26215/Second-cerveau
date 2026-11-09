---
type: concept
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Passer d'une configuration à une autre en appliquant δ"
liens: ["[[Configuration d'une machine de Turing]]", "[[Fonction de transition]]", "[[Langage reconnu]]"]
tags: [evalprog, concept, definition, formule]
---
Une étape de calcul consiste à passer d'une [[Configuration d'une machine de Turing|configuration]] à une autre en appliquant la [[Fonction de transition|fonction de transition]] $\delta$.

Concrètement, à chaque étape, la machine :

1. **Change** d'état,
2. **Écrit** un symbole à la place de celui qu'elle vient de lire,
3. **Déplace** sa tête d'une case vers la gauche ($G$) ou la droite ($D$).

On note $c \vdash_M c'$ pour dire “la configuration $c$ passe en une étape à la configuration $c'$”. Et $c \vdash_M^* c'$ pour “$c$ aboutit à $c'$ après zéro ou plusieurs étapes”.

Formellement :

- Si $\delta(q, a) = (q', b, D)$ : $\alpha q a \beta \vdash_M \alpha b q' \beta$ (on écrit $b$ et on va à droite).
- Si $\delta(q, a) = (q', b, G)$ : $\alpha' c\, q\, a \beta \vdash_M \alpha' q' c\, b\, \beta$ (on écrit $b$ et on va à gauche).
