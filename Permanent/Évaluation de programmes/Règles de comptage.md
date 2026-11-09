---
type: methode
matiere: Évaluation de programmes
theme: Mesurer la complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Séquence, boucle simple, boucles imbriquées, boucle logarithmique"
liens: ["[[Notation grand-O]]", "[[Opération fondamentale]]"]
tags: [evalprog, methode, formule]
---
**Séquence.** Les nombres d'opérations s'additionnent.

```
a = 2          // 1 affectation
b = 5 + a      // 1 affectation + 1 addition
c = a + b + 2  // 1 affectation + 2 additions
```

Total : 3 affectations, 3 additions. Indépendant de $n$ $\Rightarrow$ $O(1)$.

**Boucle simple.**

```
pour i de 1 à n:
    si tab[i] == x:
        retourner i
```

Dans le pire cas, on fait $n$ comparaisons $\Rightarrow$ $O(n)$.

**Boucles imbriquées.**

```
pour i de 1 à n:
    pour j de 1 à n:
        si tab[i] > tab[j]:
            échanger(tab[i], tab[j])
```

On fait $n \times n = n^2$ comparaisons $\Rightarrow$ $O(n^2)$.

**Boucle logarithmique.**

```
tant que n > 1:
    n = n / 2
```

On divise $n$ par 2 à chaque itération. On fait $\log_2(n)$ itérations $\Rightarrow$ $O(\log n)$.

> [!example] Exemple
> ***Recherche dichotomique** dans un tableau trié de $n$ éléments : à chaque étape, on compare $x$ à l'élément central et on élimine la moitié du tableau. Au pire, $\lceil \log_2(n) \rceil$ comparaisons $\Rightarrow$ $O(\log n)$.*

> [!question] Quiz rapide
> Quelle est la complexité du code suivant ?
>
> ```
> pour i de 1 à n:
>     pour j de 1 à i:
>         print(i, j)
> ```
>
> - a) $O(n)$
> - b) $O(n \log n)$
> - c) $O(n^2)$
> - d) $O(n^3)$

> [!success]- Réponse
> **c)**. La boucle interne fait $i$ itérations. Le total est $\sum_{i=1}^{n} i = \frac{n(n+1)}{2} = O(n^2)$.
