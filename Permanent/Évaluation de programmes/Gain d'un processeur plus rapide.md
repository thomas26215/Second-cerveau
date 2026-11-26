---
type: concept
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Avec un processeur 100 fois plus rapide : taille ×100 en O(n), ×10 en O(n²), seulement +6,64 en O(2ⁿ)"
liens: ["[[Calculer le gain d'un processeur plus rapide]]", "[[Hiérarchie des vitesses]]", "[[Mur exponentiel de l'ensemble stable]]", "[[Hiérarchie des complexités]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
Un programme résout un problème de taille $M$ en 1 minute. Avec un processeur 100 fois plus rapide, la nouvelle taille maximale $M'$ vérifie $f(M') = 100 \cdot f(M)$ :

| Complexité | Calcul | Nouvelle taille $M'$ |
| --- | --- | --- |
| $O(n)$ | $M' = 100\,M$ | **100 fois** plus grande |
| $O(n^2)$ | $M'^2 = 100\,M^2$ | **10 fois** plus grande |
| $O(n^k)$ | $M'^k = 100\,M^k$ | $100^{1/k}$ fois plus grande |
| $O(2^n)$ | $2^{M'} = 100 \times 2^M$ | $M + \log_2 100 \approx M + 6{,}64$ : **6 éléments de plus** |
| $O(n!)$ | $M'! = 100 \times M!$ | pour $M = 5$, $M' \approx 7$ |

Pour une complexité exponentielle ou pire, aucune amélioration matérielle ne compense la croissance : seule une amélioration de l'algorithme fait une vraie différence.
