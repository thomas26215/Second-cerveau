---
type: concept
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Prouver qu'aucune machine ne décide un problème suffit pour tout langage et tout ordinateur"
liens: ["[[Thèse de Church-Turing]]", "[[Problème indécidable]]", "[[Machine de Turing]]", "[[Chapitre 2 - Les machines de Turing]]"]
tags: [evalprog, concept]
---
> [!important] À retenir
> **[[Thèse de Church-Turing]]** (rappel) : tout ce qui est “calculable” au sens intuitif du terme peut être calculé par une machine de Turing.
> **Conséquence pratique** : tout langage de programmation non trivial est équivalent à une machine de Turing. Il existe donc un algorithme pour résoudre un problème si et seulement s'il existe une machine de Turing qui le décide.

Cela signifie que pour prouver qu'un problème est indécidable, il *suffit* de prouver qu'aucune machine de Turing ne peut le décider. Ce résultat s'applique à **tout** ordinateur, **tout** langage de programmation, **tout** système de calcul imaginable (y compris ceux qui n'existent pas encore).

Autrement dit, la différence entre Java, Python, C++, ou n'importe quel autre langage n'est **pas** dans ce qu'ils permettent de programmer, mais dans ce qui est **facile** ou **pratique** à programmer avec chacun.
