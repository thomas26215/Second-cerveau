---
type: concept
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Reconnu par une machine qui s'arrête sur tous les mots"
liens: ["[[Langage reconnu]]", "[[Machine des mots de longueur paire]]", "[[Problème décidable et indécidable]]", "[[Langage récursivement énumérable]]", "[[Problème décidable par machine de Turing]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]"]
tags: [evalprog, concept, definition, piege-qcm]
---
> [!important] À retenir
> Un langage $L \subseteq \Sigma^*$ est **décidable** s'il existe une machine de Turing $M$ telle que :
> - $L = L(M)$ (la machine reconnaît exactement $L$), **et**
> - $M$ **s'arrête sur tous les mots** de $\Sigma^*$.
>
> Autrement dit : la machine donne **toujours** une réponse (oui ou non), elle ne boucle **jamais**.

> [!tip] À vous de jouer !
> La nuance est importante ! “Reconnu” et “décidable”, ce n'est pas la même chose. Un langage peut être reconnu par une machine qui boucle sur certains mots (ceux qu'elle n'accepte pas). Un langage décidable exige que la machine réponde *à tout le monde*, même par “non”.

Le langage des mots de longueur paire sur $\{1\}$ est décidable : [[Machine des mots de longueur paire|notre machine]] s'arrête sur *tous* les mots et donne la bonne réponse.
