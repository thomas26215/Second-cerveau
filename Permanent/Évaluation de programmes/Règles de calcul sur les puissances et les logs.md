---
type: concept
matiere: Évaluation de programmes
theme: Outils mathématiques
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "(a^b)^c, a^b × a^c, 2^10 ≈ 10^3, log comme nombre de divisions, log(aⁿ) = n log a, nombre de chiffres, valeurs de log₂"
liens: ["[[Taille d'un nombre en bits]]", "[[Comparer deux ordres de grandeur]]", "[[Master Theorem]]", "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"]
tags: [evalprog, concept, hors-cours, revision, formule]
---
**Puissances**

| Règle | Exemple |
| --- | --- |
| $(a^b)^c = a^{b \times c}$ | $100^{10} = (10^2)^{10} = 10^{20}$ |
| $a^b \times a^c = a^{b + c}$ | $2^3 \times 2^4 = 2^7$ |
| $2^{10} = 1\,024 \approx 10^3$ | $2^{50} = (2^{10})^5 \approx (10^3)^5 = 10^{15}$ |

**Logarithmes**

| Règle | Exemple |
| --- | --- |
| $\log_b a$ = le nombre de divisions par $b$ pour passer de $a$ à 1 | $32 \to 16 \to 8 \to 4 \to 2 \to 1$ : $\log_2 32 = 5$ |
| $\log_b 1 = 0$ | on est déjà à 1 |
| $\log(a^n) = n \log a$ | $\log 3^n = n \log 3$ |
| $\log(a \times b) = \log a + \log b$ | $\log_2 (8 \times 4) = 3 + 2$ |
| $2^{\log_2 n} = n$ | la puissance et le log s'annulent |
| Nombre de chiffres de $X$ = $\lfloor \log_{10} X \rfloor + 1$ | $2^{10} = 1\,024$ a $\lfloor 3{,}01 \rfloor + 1 = 4$ chiffres |

**Valeurs à connaître** : $\log_2 10 \approx 3{,}32$, $\log_2 100 \approx 6{,}64$, $\log_2 1\,000 \approx 10$, $\log_{10} 2 \approx 0{,}301$.
