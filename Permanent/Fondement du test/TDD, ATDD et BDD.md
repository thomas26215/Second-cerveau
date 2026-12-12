---
type: concept
matiere: Fondement du test
theme: Cycle de vie
chapitre: 2, 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Approches test-first : TDD (tests de bas niveau écrits avant le code, puis refactoring), ATDD (tests tirés des critères d'acceptation pendant la conception), BDD (comportement en langage naturel Given/When/Then, rendu exécutable)"
liens: ["[[Développement piloté par les tests d'acceptation]]", "[[User stories collaboratives et critères d'acceptation]]", "[[Approche shift left]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Trois approches où **les tests sont écrits avant le code** (*test-first*). Elles mettent en œuvre le test précoce et le *shift left*, et les tests produits peuvent devenir des tests de régression automatisés.

| Approche | Principe |
| --- | --- |
| **TDD** (développement piloté par les tests) | le **code est guidé par des cas de test** (de bas niveau, souvent des tests de composants) : on écrit le test, puis le code qui le fait passer, puis on **refactorise** le code et les tests |
| **ATDD** (piloté par les tests d'acceptation) | les tests sont tirés des **critères d'acceptation**, dans le cadre de la **conception** du système ; ils sont écrits avant de développer la partie concernée |
| **BDD** (piloté par le comportement) | le comportement voulu est exprimé par des cas de test en **langage naturel simple**, compréhensible par les parties prenantes, en général au format **Given / When / Then** (Étant donné / Quand / Alors), traduits automatiquement en tests exécutables |

**Pièges** : « les tests sont écrits à partir des critères d'acceptation pendant la conception » décrit l'**ATDD** ; « tests de bas niveau écrits avant le code » décrit le **TDD** ; le format Given/When/Then est associé au **BDD**. « Développement piloté par la couverture », « par la qualité » ou « par les fonctionnalités » ne sont **pas** des approches test-first.
