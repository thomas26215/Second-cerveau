---
type: concept
matiere: Évaluation de programmes
theme: Décidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Une machine s'arrête sur toutes les instances en donnant la bonne réponse"
liens: ["[[Langage décidable]]", "[[Problème décidable et indécidable]]", "[[Problème indécidable]]", "[[Chapitre 2 - Les machines de Turing]]"]
tags: [evalprog, concept, definition]
---
> [!important] À retenir
> Le langage $L \subseteq \Sigma^*$ est **[[Langage décidable|décidable]]** s'il existe une machine de Turing $M$ telle que :
> - $L = L(M)$ ($M$ reconnaît exactement les mots de $L$),
> - $M$ **s'arrête** sur tous les mots $\omega \in \Sigma^*$.
>
> Un problème est **décidable** s'il existe une machine de Turing qui s'arrête sur toutes les instances en donnant la bonne réponse.
