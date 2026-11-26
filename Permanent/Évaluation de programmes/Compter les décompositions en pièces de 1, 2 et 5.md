---
type: exemple
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Compter les (i, j, k) avec i + 2j + 5k = n : trois boucles en O(n³), deux en O(n²), une en O(n)"
liens: ["[[Compter les opérations de boucles imbriquées]]", "[[Règles de comptage]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
```
fonction f(n: entier): entier
début
  somme <- 0
  pour i variant de 0 à n
    pour j variant de 0 à (n-i)/2
      pour k variant de 0 à (n-i-2j)/5
        si (i + 2j + 5k = n) alors
          somme <- somme + 1
  retourner somme
fin
```

- **Ce qu'elle calcule** : le nombre de triplets $(i, j, k)$ d'entiers positifs avec $i + 2j + 5k = n$, c'est-à-dire le nombre de façons de faire $n$ avec des pièces de 1, 2 et 5, sans tenir compte de l'ordre.
- **Complexité** : trois boucles imbriquées d'au plus $O(n)$ tours chacune, donc $O(n^3)$.
- **Optimisation** : pour $i$ et $j$ fixés, $k = (n - i - 2j)/5$ est imposé. On remplace la boucle sur $k$ par un test « $(n - i - 2j) \geq 0$ et $(n - i - 2j) \bmod 5 = 0$ ». Il reste deux boucles : $O(n^2)$.
- **Encore mieux** : en bouclant seulement sur $k$ de 0 à $\lfloor n/5 \rfloor$, le nombre de $j$ possibles vaut $\lfloor (n - 5k)/2 \rfloor + 1$. On additionne ces termes : $O(n)$.
