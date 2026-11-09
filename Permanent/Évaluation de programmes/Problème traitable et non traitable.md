---
type: concept
matiere: Évaluation de programmes
theme: Complexité
chapitre: 1
cours: "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"
resume: "Résolu en un temps raisonnable, ou non ; que faire sinon"
liens: ["[[Puzzle des singes]]", "[[Complexité d'un algorithme]]", "[[Classe P]]", "[[Stratégies face à la NP-complétude]]", "[[Chapitre 4 - Classes de complexité]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, definition]
---
> [!important] À retenir
> Un problème est dit **traitable** (*tractable* en anglais) s'il existe un algorithme qui le résout en un temps “raisonnable”. Sinon, il est **non traitable** (*intractable*).

Les deux principales raisons qui rendent un algorithme inutilisable :

- **Le temps de calcul est trop long.**
- **Il utilise trop de mémoire.**

Ces deux problèmes sont liés : en un temps donné, on ne peut écrire qu'un nombre fini d'informations en mémoire.

Quand un problème est non traitable, tout n'est pas perdu ! On peut chercher :

- des algorithmes qui donnent une **réponse approchée** (pas parfaite, mais acceptable), comme avec des algorithmes gloutons (greedy algorithm)
- des algorithmes qui **ne répondent pas toujours** mais qui, quand ils répondent, donnent la bonne réponse, comme certains algorithmes probabilistes (Las Vegas)
