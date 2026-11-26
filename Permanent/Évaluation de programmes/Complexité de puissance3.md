---
type: exemple
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "Deux appels sur n/2 au lieu d'un : M(n) = 2M(n/2) + 1, cas 1 du Master Theorem, Θ(n)"
liens: ["[[Analyser un algorithme récursif]]", "[[Master Theorem]]", "[[Complexité de l'exponentiation rapide]]", "[[Pièges de la récursivité]]"]
tags: [evalprog, exemple, hors-cours, revision, piege-qcm]
---
- **Étape 1** : deux appels sur $n/2$ au lieu d'un, plus une multiplication. On obtient $M(n) = 2M(n/2) + 1$.
- **Étape 2** : la taille est divisée, donc 3A.
- **Étape 3A** : $a = 2$, $b = 2$, $f(n) = 1$. On calcule $\log_2 2 = 1$, donc $n^1 = n$. On a $f(n) = 1 = O(n^{1-1})$ avec $\varepsilon = 1$ : c'est le cas 1, donc $M(n) = \Theta(n)$.
- **Étape 4** : $M(1) = 1$, $M(2) = 2 \times 1 + 1 = 3$, $M(4) = 2 \times 3 + 1 = 7$. Ça grandit bien comme $n$ ✓.
- **Étape 5** : $\Theta(n)$, aussi lent que puissance1.
