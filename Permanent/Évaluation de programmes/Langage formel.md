---
type: concept
matiere: Évaluation de programmes
theme: Langages formels
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Ensemble de mots ; Σ* est l'ensemble de tous les mots"
liens: ["[[Alphabet]]", "[[Mot sur un alphabet]]", "[[Langage reconnu]]", "[[Hiérarchie de Chomsky]]"]
tags: [evalprog, concept, definition]
---
> [!important] À retenir
> - Un **langage** est un ensemble de [[Mot sur un alphabet|mots]]. Il peut être fini, infini, ou même vide.
> - $\Sigma^*$ désigne l'ensemble de **tous** les mots qu'on peut former avec l'[[Alphabet|alphabet]] $\Sigma$ (y compris le mot vide).

On définit aussi la notation $a^n$ récursivement :

- $a^0 \stackrel{\text{def}}{=} \varepsilon$ (zéro fois $a$, c'est le mot vide),
- $a^{n+1} \stackrel{\text{def}}{=} a^n a$ ($n+1$ fois $a$, c'est $n$ fois $a$ suivi de $a$).

> [!example] Exemple
> - *$\{a, bab\}$ est un langage (il contient exactement deux mots).*
> - *$\emptyset$ est un langage qui ne contient **aucun** mot. Attention, il est distinct de $\{\varepsilon\}$ qui contient **un** mot (le mot vide). C'est la différence entre “une boîte vide” et “pas de boîte du tout”.*
> - *$\{\omega \in \{a,b\}^* \mid \exists u, v \in \{a,b\}^* \text{ et } \omega = uabv\}$ est le langage des mots qui contiennent la sous-suite $ab$. Par exemple, $aab$, $ab$, $bab$, $aabb$ en font partie.*

> [!question] Quiz rapide
> Soit $\Sigma = \{0, 1\}$. Lesquels de ces éléments appartiennent à $\Sigma^*$ ?
> - a) 010
> - b) $\varepsilon$
> - c) 2
> - d) 0000
> - e) 01201
