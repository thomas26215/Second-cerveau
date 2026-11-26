---
type: exemple
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "M(n) = M(n/2) + 1, cas 2 du Master Theorem : O(log n)"
liens: ["[[Analyser un algorithme récursif]]", "[[Master Theorem]]", "[[Complexité de puissance3]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
- **Étape 1** : un seul appel sur $n/2$, plus une multiplication. On obtient $M(n) = M(n/2) + 1$, avec $M(0) = 0$.
- **Étape 2** : la taille est divisée, donc 3A.
- **Étape 3A** : $a = 1$, $b = 2$, $f(n) = 1$. On calcule $\log_2 1 = 0$, donc $n^0 = 1$. On a $f(n) = 1 = \Theta(n^0)$ : c'est le cas 2, donc $M(n) = \Theta(1 \times \log n)$.
- **Étape 4** : pour $n = 20$, on passe par $20 \to 10 \to 5 \to 2 \to 1$, soit 5 multiplications. La formule $\lfloor \log_2 20 \rfloor + 1$ donne aussi 5 ✓.
- **Étape 5** : $O(\log n)$.
