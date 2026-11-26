---
type: concept
matiere: Évaluation de programmes
theme: Décidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "L_HALT et Lacc dans RE pas R, leurs complémentaires et Ld dans co-RE pas RE, aⁿbⁿ et propriétés syntaxiques dans R"
liens: ["[[Problème de l'arrêt]]", "[[Problème de l'acceptation]]", "[[Langage diagonal]]", "[[Théorème de Rice]]", "[[Classer un langage dans R, RE ou co-RE]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
| Langage | Classe | Pourquoi |
| --- | --- | --- |
| $L_{HALT}$ | RE, pas R | On simule $M$ sur $\omega$ et on accepte si elle s'arrête. Indécidable ([[Problème de l'arrêt]]) |
| Complémentaire de $L_{HALT}$ | co-RE, pas R | C'est le complémentaire d'un langage RE non décidable |
| $L_{acc}$ | RE, pas R | On simule $M$ sur $\omega$ et on accepte si elle accepte. Indécidable ([[Problème de l'acceptation]]) |
| $L_d$ | co-RE, pas RE | Pas RE par diagonalisation. Son complémentaire est RE (on simule $M_i$ sur $\langle M_i \rangle$) |
| Complémentaire de $L_d$ | RE, pas R | On simule $M_i$ sur son propre code |
| $\{a^n b^n\}$ | R | On compte les $a$, puis on décompte avec les $b$ |
| « $M$ a 101 états » | R | Propriété syntaxique : on lit le code et on compte |
| « $L(M)$ est vide », « $L(M)$ est fini » | pas R | [[Théorème de Rice\|Rice]] |
