---
type: concept
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "L(M) : les mots acceptés ; un calcul accepte, rejette ou boucle"
liens: ["[[Machine de Turing]]", "[[Langage formel]]", "[[Étape de calcul]]", "[[Langage décidable]]", "[[Fonction de transition]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]"]
tags: [evalprog, concept, definition, formule]
---
> [!important] À retenir
> Étant donné un mot $\omega \in \Sigma^*$ :
> 1. Le calcul **s'arrête dans un état final** $\Rightarrow$ $\omega$ est **accepté** (reconnu) par $M$.
> 2. Le calcul **s'arrête dans un état non final** $\Rightarrow$ $\omega$ est **rejeté** par $M$.
> 3. Le calcul **ne s'arrête jamais** $\Rightarrow$ la machine **boucle** sur $\omega$ (et on attend indéfiniment…).

Le **langage reconnu** par $M$, noté $L(M)$, est l'ensemble de tous les mots acceptés par $M$ :

$$L(M) = \{\omega \in \Sigma^* \mid q_0\,\omega \vdash_M^* \alpha\, q\, \beta \text{ avec } q \in F\}$$

> [!note] Pause café
> Pensez à la machine de Turing comme un videur de boîte de nuit. Elle examine chaque client (mot) qui se présente. Soit elle dit “Entrez !” (accepté), soit elle dit “Dehors !” (rejeté), soit elle reste indéfiniment à regarder le client sans rien dire (boucle infinie). Le langage reconnu, c'est l'ensemble des clients qui entrent.
