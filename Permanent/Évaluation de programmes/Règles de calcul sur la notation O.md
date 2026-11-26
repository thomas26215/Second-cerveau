---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Les constantes disparaissent, on garde le terme dominant ; la base d'une exponentielle compte, celle d'un log non"
liens: ["[[Notation grand-O]]", "[[Pourquoi les constantes ne comptent pas]]", "[[3ⁿ n'est pas un O(2ⁿ)]]", "[[log 3ⁿ est un O(log 2ⁿ)]]", "[[Prouver ou réfuter f = O(g)]]"]
tags: [evalprog, concept, hors-cours, revision, formule, piege-qcm]
---
- **Les constantes disparaissent** : $10n = O(n)$, $\dfrac{n^3}{6} = O(n^3)$.
- **On garde le terme dominant** : $n^3 + 3n^2 + 2n = O(n^3)$.
- **$O$ est une borne supérieure** : $n^2 = O(n^3)$ est vrai, mais $n^3 = O(n^2)$ est faux.
- **La base d'une exponentielle compte** : $3^n \neq O(2^n)$, car $(3/2)^n$ tend vers l'infini.
- **La base d'un logarithme ne compte pas** : $\log 3^n = O(\log 2^n)$, car le rapport vaut la constante $\log 3 / \log 2 \approx 1{,}585$. On écrit simplement $O(\log n)$.
- **$2^n = O(n!)$** : $n!$ domine $2^n$, car le rapport de deux termes consécutifs, $(n+1)/2$, tend vers l'infini.
