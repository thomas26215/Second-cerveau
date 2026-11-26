---
type: exemple
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "T(n) = 2T(n−1) + 1 se déroule en 2^n − 1 : exponentiel"
liens: ["[[Analyser un algorithme récursif]]", "[[Récurrences classiques]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
- **Étape 1** : on déplace $n-1$ disques, puis le grand, puis encore $n-1$ disques. On obtient $T(n) = 2T(n-1) + 1$, avec $T(1) = 1$.
- **Étape 2** : on a $n-1$, donc 3B.
- **Étape 3B** : $T(1) = 1$, $T(2) = 3$, $T(3) = 7$, $T(4) = 15$. On devine $T(n) = 2^n - 1$. Vérification : $2 \times (2^{n-1} - 1) + 1 = 2^n - 2 + 1 = 2^n - 1$ ✓.
- **Étape 4** : à la main, il faut 15 mouvements pour 4 disques ✓.
- **Étape 5** : $\Theta(2^n)$, exponentiel.
