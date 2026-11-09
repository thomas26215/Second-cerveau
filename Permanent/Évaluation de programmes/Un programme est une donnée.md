---
type: concept
matiere: Évaluation de programmes
theme: Modèles de calcul
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Toute machine se code comme un mot binaire et peut servir d'entrée à une autre"
liens: ["[[Machine de Turing universelle]]", "[[Codage des machines de Turing]]", "[[Programme]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]"]
tags: [evalprog, concept]
---
Toute [[Machine de Turing|machine de Turing]] $M$ peut être décrite de manière finie : on liste ses états, son alphabet, et sa fonction de transition. Cette description peut elle-même être **codée comme un mot binaire** $\langle M \rangle \in \{0, 1\}^*$. L'idée est simple : on numérote les états, les symboles, et on encode chaque transition $\delta(q_i, a_j) = (q_k, a_l, D)$ comme un tuple de nombres. L'ensemble forme un mot fini qui décrit *complètement* la machine.

On verra le [[Codage des machines de Turing|codage formel]] en détail, mais l'idée essentielle est celle-ci : **un programme n'est rien d'autre qu'une donnée**. Une machine de Turing peut donc prendre en entrée la *description* d'une autre machine de Turing.

> [!tip] À vous de jouer !
> C'est exactement ce qui se passe quand vous lancez Python sur votre ordinateur. Python est un programme (une description de machine) qui lit d'autres programmes (vos scripts `.py`) et les exécute. Votre ordinateur physique est la machine universelle ; Python est la machine simulée ; votre script est l'entrée $\omega$.
