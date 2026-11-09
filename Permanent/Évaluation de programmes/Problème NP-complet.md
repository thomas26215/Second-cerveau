---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Dans NP, et tout problème de NP s'y réduit polynomialement"
liens: ["[[Classe NP]]", "[[Réduction polynomiale]]", "[[Problème NP-difficile]]", "[[Théorème de Cook-Levin]]", "[[P vs NP]]", "[[Prouver qu'un problème est NP-complet]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"]
tags: [evalprog, concept, definition]
---
> [!important] À retenir
> Un langage $L$ est **$\mathcal{NP}$-complet** si :
> 1. $L \in \mathcal{NP}$ (le problème est bien dans $\mathcal{NP}$),
> 2. **Tout** langage $L' \in \mathcal{NP}$ se réduit polynomialement à $L$ ($L' \le_p L$).

> [!tip] À vous de jouer !
> La condition 2 est importante : un problème $\mathcal{NP}$-complet est un problème auquel **tout** problème de $\mathcal{NP}$ peut se ramener ! C'est le “boss de fin de niveau” de $\mathcal{NP}$ : si vous arrivez à le battre (le résoudre en temps polynomial), alors vous pouvez battre **tous** les problèmes de $\mathcal{NP}$.

> [!important] À retenir
> **Conséquence cruciale :** S'il existe un **seul** problème $\mathcal{NP}$-complet qui est dans $\mathcal{P}$, alors $\mathcal{P} = \mathcal{NP}$.
> Réciproquement, si $\mathcal{P} \ne \mathcal{NP}$, alors **aucun** problème $\mathcal{NP}$-complet n'est dans $\mathcal{P}$.
