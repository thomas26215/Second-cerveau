---
type: concept
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Ld contient ωi si et seulement si Mi n'accepte pas ωi ; il est indécidable"
liens: ["[[Codage des machines de Turing]]", "[[Preuve de l'indécidabilité du langage diagonal]]", "[[Problème indécidable]]", "[[Langage reconnu]]"]
tags: [evalprog, concept, definition, formule]
---
1. On énumère tous les mots de $\{0, 1\}^*$ dans l'ordre : d'abord par longueur, puis par ordre lexicographique. On appelle $\omega_i$ le $i$-ème mot.
2. À chaque mot $\omega_j$, on associe une machine de Turing $M_j$ : si $\omega_j$ est le [[Codage des machines de Turing|codage]] valide d'une machine, c'est cette machine ; sinon, $M_j$ est la machine qui reconnaît le langage vide.
3. On définit le **langage diagonal** :

$$L_d = \{\omega_i \mid \omega_i \notin L(M_i)\}$$

En français : $L_d$ contient le mot $\omega_i$ si et seulement si la machine $M_i$ **n'accepte pas** $\omega_i$. C'est le mot qui dit “je ne suis pas accepté par la machine que je représente”.

> [!important] À retenir
> **Théorème** : $L_d$ est indécidable.
