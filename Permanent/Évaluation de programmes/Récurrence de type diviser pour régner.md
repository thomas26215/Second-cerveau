---
type: concept
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "T(n) = a·T(n/b) + f(n) : a appels, sous-problèmes de taille n/b, f(n) de travail hors appels"
liens: ["[[Master Theorem]]", "[[Vocabulaire de la récursivité]]"]
tags: [evalprog, concept, hors-cours, revision, formule]
---
Comment lire une récurrence de type « diviser pour régner » :

$$T(n) = a \cdot T\!\left(\frac{n}{b}\right) + f(n)$$

- $a$ = le nombre d'appels récursifs faits par un appel ;
- $n/b$ = la taille de chaque sous-problème ;
- $f(n)$ = le coût du travail fait en dehors des appels récursifs.
