---
type: concept
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "M accepte-t-elle ω ? Indécidable, par réduction depuis Ld"
liens: ["[[Réduction]]", "[[Langage diagonal]]", "[[Problème de l'arrêt]]", "[[Classes R, RE et co-RE]]", "[[Complémentaire d'un langage décidable]]"]
tags: [evalprog, concept, theoreme]
---
> [!abstract] Problème universel (ou de l'acceptation)
> **Données :** Une machine de Turing $M$ et un mot $\omega \in \Sigma^*$
> **Question :** Est-ce que $M$ accepte $\omega$ ?

> [!important] À retenir
> **Théorème** : Le problème de l'acceptation est indécidable.

**Idée de la preuve** : On [[Réduction|réduit]] [[Langage diagonal|$L_d$]] au complémentaire du problème de l'acceptation. Si on pouvait décider “$M$ n'accepte pas $\omega$”, on pourrait décider $L_d$ (en donnant la machine $M_i$ et le mot $\omega_i$). Or $L_d$ est indécidable. Donc le complémentaire du problème de l'acceptation est indécidable. Et comme le complémentaire d'un langage décidable est décidable, le problème de l'acceptation lui-même ne peut pas être décidable.

> [!tip] À vous de jouer !
> En d'autres termes : il est **impossible** d'écrire un programme qui prend en entrée *n'importe quel* autre programme et *n'importe quelle* donnée, et qui répond toujours correctement “oui, ce programme accepte cette donnée” ou “non, il ne l'accepte pas”. Aucun débogueur, aucune IA, aucun système ne pourra jamais faire ça de manière fiable pour *tous* les programmes.
