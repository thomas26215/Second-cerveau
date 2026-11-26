---
type: methode
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Écrire f(M') = 100 · f(M), remplacer f, isoler M', interpréter le gain"
liens: ["[[Gain d'un processeur plus rapide]]", "[[Règles de calcul sur les puissances et les logs]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Poser l'équation** : un processeur 100 fois plus rapide fait 100 fois plus d'opérations, donc $f(M') = 100 \cdot f(M)$.
2. **Remplacer $f$** par la complexité : $M'^2 = 100\,M^2$, ou $2^{M'} = 100 \times 2^M$.
3. **Isoler $M'$** : racine pour une puissance ($M' = 10\,M$), $\log_2$ pour une exponentielle ($M' = M + \log_2 100$).
4. **Interpréter** : la taille est-elle **multipliée** (polynomial) ou seulement **augmentée de quelques unités** (exponentiel) ?
5. **Conclure** sur l'utilité du matériel face à cette complexité.
