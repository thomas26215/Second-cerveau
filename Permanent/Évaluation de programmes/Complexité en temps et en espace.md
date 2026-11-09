---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Ressources consommées en fonction de la taille de l'entrée"
liens: ["[[Complexité d'un algorithme]]", "[[Notation grand-O]]", "[[Opération fondamentale]]", "[[Complexité d'une machine de Turing]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"]
tags: [evalprog, concept, definition]
---
> [!tip] À vous de jouer !
> Imaginez deux algorithmes pour trier une liste de $n$ éléments :
> - L'algorithme A fait $n^2$ opérations.
> - L'algorithme B fait $n \log n$ opérations.
>
> Pour $n = 10$, la différence est minime (100 vs 33). Mais pour $n = 1\,000\,000$ ? A fait $10^{12}$ opérations (un billion !), B en fait environ $20 \times 10^6$ (vingt millions). B est **50 000 fois plus rapide** que A.

La **[[Complexité d'un algorithme|complexité]]** d'un algorithme mesure les ressources qu'il consomme en fonction de la taille de l'entrée. On s'intéresse principalement à deux ressources :

- Le **temps** : combien d'étapes de calcul ?
- L'**espace** : combien de cases mémoire ?
