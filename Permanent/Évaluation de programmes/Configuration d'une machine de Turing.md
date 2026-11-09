---
type: concept
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "État, contenu du ruban et position de la tête, notés αqβ"
liens: ["[[Machine de Turing]]", "[[Étape de calcul]]", "[[Composants d'une machine de Turing]]", "[[Chapitre 4 - Classes de complexité]]"]
tags: [evalprog, concept, definition, formule]
---
> [!important] À retenir
> Une **configuration** d'une [[Machine de Turing|machine de Turing]] capture trois informations :
> 1. L'**état** dans lequel se trouve la machine.
> 2. Le **contenu** du ruban.
> 3. La **position** de la tête de lecture.
>
> On la note $\alpha q \beta$ où :
> - $\alpha$ est le contenu du ruban à **gauche** de la tête,
> - $q$ est l'état courant,
> - $\beta$ est le contenu du ruban à partir de la tête (le premier symbole de $\beta$ est celui sous la tête).

La **configuration initiale** est $q_0 \beta$ où $\beta$ est le mot donné en entrée. Au début, la tête est sur le premier symbole de l'entrée, et la machine est dans l'état initial $q_0$.
