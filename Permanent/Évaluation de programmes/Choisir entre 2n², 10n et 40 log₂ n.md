---
type: exemple
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "10n gagne pour n = 10, 40 log₂ n pour n = 1000 ; croisements en n = 5 et n = 16"
liens: ["[[Choisir entre plusieurs algorithmes]]", "[[Pourquoi les constantes ne comptent pas]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
Trois algorithmes : $A_1(n) = 2n^2$, $A_2(n) = 10n$, $A_3(n) = 40 \log_2 n$.

| $n$ | $A_1 = 2n^2$ | $A_2 = 10n$ | $A_3 = 40 \log_2 n$ | Meilleur |
| --- | --- | --- | --- | --- |
| 10 | 200 | **100** | $\approx 133$ | $A_2$ |
| 1 000 | 2 000 000 | 10 000 | **$\approx 399$** | $A_3$ |

**Points de croisement :**
- $2n^2 = 10n$ donne $n = 5$ ;
- $10n = 40 \log_2 n$, soit $n = 4 \log_2 n$, donne $n = 16$ (car $4 \log_2 16 = 16$).

**Stratégie** : $A_1$ pour $n < 5$, $A_2$ pour $5 < n < 16$, $A_3$ pour $n > 16$.
