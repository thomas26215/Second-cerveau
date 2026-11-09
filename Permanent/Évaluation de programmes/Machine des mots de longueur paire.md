---
type: exemple
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Machine sur {1} avec les états q0, qi, qp, qf"
liens: ["[[Machine de Turing]]", "[[Fonction de transition]]", "[[Calcul sur la machine des mots de longueur paire]]", "[[Langage décidable]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]"]
tags: [evalprog, exemple]
---
> [!example] Exemple
> *Voici une machine de Turing concrète : $M = (Q, q_0, \{q_f\}, \{1, B\}, B, \{1\}, \delta)$ avec $Q = \{q_0, q_i, q_p, q_f\}$ et $\delta$ définie par :*
>
> | $\delta$ | $1$ | $B$ |
> | --- | --- | --- |
> | $q_0$ | $(q_i, 1, D)$ | $(q_f, B, G)$ |
> | $q_i$ | $(q_p, 1, D)$ | |
> | $q_p$ | $(q_i, 1, D)$ | $(q_f, B, G)$ |
>
> *Quelques observations :*
> - *L'alphabet d'entrée est $\{1\}$ : les données sont des suites de 1.*
> - *La case $(\delta, q_i, B)$ est vide : la fonction de transition n'est **pas définie** pour $q_i$ lisant $B$. La machine s'arrête dans ce cas.*
> - *$q_f$ est le seul état final.*
