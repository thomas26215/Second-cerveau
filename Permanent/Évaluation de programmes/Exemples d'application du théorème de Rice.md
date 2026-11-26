---
type: exemple
matiere: Évaluation de programmes
theme: Indécidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "L(M) = ∅ et L(M) fini sont indécidables par Rice ; M a 101 états est syntaxique et décidable"
liens: ["[[Appliquer le théorème de Rice]]", "[[Théorème de Rice]]"]
tags: [evalprog, exemple, hors-cours, revision, piege-qcm]
---
| Étape | $L(M) = \emptyset$ | $L(M)$ est fini | $M$ a 101 états |
| --- | --- | --- | --- |
| 1. Propriété $P$ | « le langage est vide » | « le langage est fini » | « avoir 101 états » |
| 2. Sémantique ? | oui | oui | non, syntaxique : Rice ne s'applique pas |
| 3. Un langage RE qui a $P$ | $\emptyset$ (machine qui rejette tout) | $\{a\}$ | — |
| 4. Un langage RE qui ne l'a pas | $\Sigma^*$ (machine qui accepte tout) | $\Sigma^*$ | — |
| 5. Conclusion | indécidable | indécidable | décidable : on lit le code et on compte les états |
