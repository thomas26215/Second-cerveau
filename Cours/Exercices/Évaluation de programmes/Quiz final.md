---
type: exercice
matiere: Évaluation de programmes
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "NP-complétude, SAT, RSA, stratégies et problème de l'arrêt"
liens: ["[[Problème NP-complet]]", "[[Problème SAT]]", "[[Stratégies face à la NP-complétude]]", "[[Problème de l'arrêt]]"]
tags: [evalprog, exercice, quiz]
---
> [!question] Quiz rapide — Quiz final du cours
> 1. Qu'est-ce qu'un problème $\mathcal{NP}$-complet ?
>     - a) Un problème impossible à résoudre
>     - b) Un problème dans $\mathcal{NP}$ auquel tout problème de $\mathcal{NP}$ se réduit
>     - c) Un problème qui n'est pas dans $\mathcal{P}$
>     - d) Un problème indécidable
> 2. Si demain quelqu'un trouve un algorithme polynomial pour SAT :
>     - a) SAT sort de $\mathcal{NP}$
>     - b) $\mathcal{P} = \mathcal{NP}$
>     - c) SAT n'est plus $\mathcal{NP}$-complet
>     - d) Rien de spécial
> 3. La cryptographie RSA repose sur la difficulté de :
>     - a) Trier des nombres
>     - b) Factoriser de grands nombres
>     - c) Résoudre des Sudoku
>     - d) Colorier des graphes
> 4. Quelle est la meilleure stratégie face à un problème $\mathcal{NP}$-complet en pratique ?
>     - a) Abandonner
>     - b) Utiliser un algorithme exact et attendre
>     - c) Chercher des approximations ou des heuristiques
>     - d) Acheter un plus gros ordinateur
> 5. Le problème de l'arrêt est :
>     - a) $\mathcal{NP}$-complet
>     - b) Dans $\mathcal{P}$
>     - c) Indécidable
>     - d) Dans $\mathcal{NP}$ mais pas dans $\mathcal{P}$

> [!success]- Réponse
> 1. **b)** C'est la définition ! Un problème $\mathcal{NP}$-complet est dans $\mathcal{NP}$ et tout problème de $\mathcal{NP}$ s'y réduit. Ce n'est pas “impossible” (il est décidable) ni forcément “hors de $\mathcal{P}$” (on ne sait pas).
> 2. **b)** Puisque SAT est $\mathcal{NP}$-complet, tout problème $\mathcal{NP}$ se réduit à SAT. Si SAT est dans $\mathcal{P}$, alors tout $\mathcal{NP}$ est dans $\mathcal{P}$.
> 3. **b)** RSA repose sur le fait qu'il est facile de multiplier deux grands nombres premiers, mais (apparemment) très difficile de retrouver les facteurs à partir du produit. Ce problème est dans $\mathcal{NP}$ (vérifier est facile : il suffit de multiplier) mais on ne connaît pas d'algorithme polynomial pour le résoudre.
> 4. **c)** En pratique, on utilise des algorithmes d'approximation, des heuristiques, ou des solveurs SAT. Acheter un plus gros ordinateur ne résout pas un problème exponentiel (doubler la puissance ne fait gagner qu'une unité sur $n$ pour $2^n$).
> 5. **c)** Le problème de l'arrêt est *indécidable* : aucune machine de Turing ne peut le résoudre. Il est “au-dessus” de $\mathcal{NP}$ dans la hiérarchie ce n'est même pas un problème de complexité, c'est un problème de calculabilité.
