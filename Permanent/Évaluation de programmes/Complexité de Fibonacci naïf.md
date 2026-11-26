---
type: exemple
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "A(n) = A(n−1) + A(n−2) + 1 appels : Θ(φ^n), exponentiel"
liens: ["[[Analyser un algorithme récursif]]", "[[Récurrences classiques]]", "[[Pièges de la récursivité]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
- **Étape 1** : deux appels, sur $n-1$ et $n-2$. Le nombre d'appels vérifie $A(n) = A(n-1) + A(n-2) + 1$, avec $A(0) = A(1) = 1$.
- **Étape 2** : on a $n-1$ et $n-2$, donc 3B.
- **Étape 3B** : $A(2) = 3$, $A(3) = 5$, $A(4) = 9$, $A(5) = 15$. Le nombre d'appels grandit comme la suite de Fibonacci elle-même, donc comme $\varphi^n$ (résultat admis).
- **Étape 4** : l'arbre des appels de $F(5)$ compte bien 15 appels, en comptant l'appel de départ ✓.
- **Étape 5** : $\Theta(\varphi^n)$ avec $\varphi \approx 1{,}618$, exponentiel.
