---
type: concept
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "Master Theorem inapplicable à n−1, appels dupliqués, recalculs, appel de départ, log_b 1 = 0, O contre Θ"
liens: ["[[Master Theorem]]", "[[Complexité de puissance3]]", "[[Complexité de Fibonacci naïf]]", "[[Notation Thêta]]", "[[Notation grand-O]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
- **Le Master Theorem ne s'applique pas à $n-1$.** Il faut une taille divisée ($n/b$). Pour Hanoï et Fibonacci, on déroule.
- **Deux appels identiques au lieu d'une variable.** puissance3 recalcule deux fois la même chose : on passe de $O(\log n)$ à $\Theta(n)$. Cette « optimisation » est une catastrophe.
- **Recalculer les mêmes valeurs.** Fibonacci naïf calcule $F(2)$ trois fois pour $F(5)$. La solution est de mémoïser ou d'écrire une version itérative.
- **Compter les appels** : on compte aussi l'appel de départ (15 appels pour $F(5)$).
- **$\log_b a$ quand $a = 1$** : $\log_b 1 = 0$, donc $n^0 = 1$.
- **$O$ et $\Theta$ ne disent pas la même chose** : $O$ est une borne supérieure, $\Theta$ est le comportement exact. Fibonacci naïf est en $O(2^n)$, mais $\Theta(\varphi^n)$ est plus précis.
