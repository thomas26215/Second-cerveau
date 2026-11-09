---
type: exemple
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Aller au bout du nombre, puis revenir en propageant la retenue"
liens: ["[[Fonction décidable]]", "[[Fonction de transition]]", "[[Étape de calcul]]"]
tags: [evalprog, exemple]
---
> [!example] Exemple
> *Voici une machine qui ajoute 1 à un nombre binaire : $M = (Q, q_0, \{q_f\}, \{0, 1, B\}, B, \{0, 1\}, \delta)$ avec $Q = \{q_0, q_r, q_f\}$ et :*
>
> | $\delta$ | $0$ | $1$ | $B$ |
> | --- | --- | --- | --- |
> | $q_0$ | $(q_0, 0, D)$ | $(q_0, 1, D)$ | $(q_r, B, G)$ |
> | $q_r$ | $(q_f, 1, G)$ | $(q_r, 0, G)$ | $(q_f, 1, D)$ |
>
> ***Comment ça marche ?***
> - *État $q_0$ : on avance vers la droite jusqu'au bout du nombre.*
> - *État $q_r$ : on revient vers la gauche en propageant la retenue. Un 1 devient 0 (retenue), un 0 devient 1 (fin de retenue, on s'arrête).*
>
> *Calcul sur 101 (5 en binaire) :*
>
> $$q_0\,101 \;\vdash\; 1\,q_0\,01 \;\vdash\; 10\,q_0\,1 \;\vdash\; 101\,q_0 \;\vdash\; 10\,q_r\,1 \;\vdash\; 1\,q_r\,00 \;\vdash\; q_f\,1\,10$$
>
> *Résultat sur le ruban : 110, qui est bien 6 en binaire. $5 + 1 = 6$. Ça marche !*
> *Calcul sur 11 (3 en binaire) :*
>
> $$q_0\,11 \;\vdash\; 1\,q_0\,1 \;\vdash\; 11\,q_0 \;\vdash\; 1\,q_r\,1 \;\vdash\; q_r\,10 \;\vdash\; 1\,q_f\,00$$
>
> *Résultat : 100, soit 4 en binaire. $3 + 1 = 4$.*
