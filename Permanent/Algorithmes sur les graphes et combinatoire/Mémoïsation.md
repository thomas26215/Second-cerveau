---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation dynamique
chapitre: 3
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Mémoriser les valeurs déjà calculées dans un tableau ; Fibonacci passe de 2ⁿ⁻² appels à O(n) ; on échange du temps contre de la mémoire"
liens: ["[[Programmation dynamique]]", "[[Concevoir un algorithme de programmation dynamique]]", "[[Complexité de Fibonacci naïf]]"]
tags: [agc, concept, hors-cours, revision]
---
**Mémoïsation** : mémoriser les solutions intermédiaires (dans un tableau) pour **ne jamais les recalculer**.

**Exemple : la suite de Fibonacci** ($L_1 = L_2 = 1$, $L_n = L_{n-1} + L_{n-2}$).

```
Fonction FiboRec(n)                       // récursif : exponentiel
début
  si n ≤ 2 alors retourner 1
  sinon retourner FiboRec(n − 1) + FiboRec(n − 2)

Fonction FiboDyn(n)                       // dynamique : O(n)
début
  FiboVal[1] ← 1
  FiboVal[2] ← 1
  pour i ← 3 à n faire FiboVal[i] ← FiboVal[i − 1] + FiboVal[i − 2]
  retourner FiboVal[n]
```

- La version récursive fait de l'ordre de $2^{n-2}$ calculs et recalcule sans cesse les mêmes valeurs ($F(3)$ deux fois pour $F(5)$, quatre fois pour $F(6)$).
- La version avec tableau est **ascendante** (du plus petit au plus grand) et **linéaire**.
- On peut aussi garder la récursion : initialiser le tableau à 0 et ne faire l'appel récursif que si la case vaut encore 0.
- La mémoïsation **compense le temps par la mémoire** : si le tableau grandit trop, la mémoire sature.
- Fibonacci n'est pas un problème d'optimisation : c'est de la mémoïsation, pas encore de la programmation dynamique au sens strict.
