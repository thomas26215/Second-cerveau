---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Base de l'exponentielle, base du log, constantes sur les petits n, O borne supérieure, pire cas, log₂ contre log₁₀"
liens: ["[[Règles de calcul sur la notation O]]", "[[Gain d'un processeur plus rapide]]", "[[Pire cas et cas favorables]]", "[[Règles de calcul sur les puissances et les logs]]", "[[Pièges de la récursivité]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
- **La base d'une exponentielle compte.** $3^n$ n'est pas un $O(2^n)$ : le rapport $(3/2)^n$ explose.
- **La base d'un log ne compte pas.** Changer de base multiplie par une constante, donc on écrit $O(\log n)$ sans préciser.
- **Mettre $a$ en exposant au lieu de $\log_b a$.** Dans $n^{\log_b a}$, l'exposant est le log : pour $a = 4$ et $b = 2$, c'est $n^2$, pas $n^4$.
- **Les constantes comptent pour les petits $n$.** $2n^2$ bat $10n$ tant que $n < 5$. La complexité asymptotique ne dit qui gagne que pour $n$ grand.
- **$O$ est une borne supérieure.** $n^2 = O(n^3)$ est vrai. Ça ne veut pas dire que $n^2$ grandit comme $n^3$.
- **Pire cas ne veut pas dire toujours.** Un algorithme exponentiel dans le pire cas peut être rapide sur la plupart des entrées.
- **Un processeur plus rapide ne sauve pas l'exponentiel.** 100 fois plus rapide, c'est seulement 6 ou 7 éléments de plus en $O(2^n)$.
- **$\log_2$ et $\log_{10}$, ce n'est pas pareil.** $\log_2 1\,000 \approx 10$, alors que $\log_{10} 1\,000 = 3$.
