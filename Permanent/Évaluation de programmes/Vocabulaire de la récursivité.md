---
type: concept
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "Fonction récursive, cas de base, récurrence, diviser pour régner, mémoïsation, version itérative, Θ"
liens: ["[[Notation Thêta]]", "[[Récurrence de type diviser pour régner]]", "[[Analyser un algorithme récursif]]"]
tags: [evalprog, concept, hors-cours, revision, definition]
---
| Notion | Définition | Exemple |
| --- | --- | --- |
| Fonction récursive | Une fonction qui s'appelle elle-même | $F(n) = F(n-1) + F(n-2)$ |
| Cas de base | La valeur où la fonction s'arrête sans s'appeler | $F(0) = 0$ et $F(1) = 1$ |
| Récurrence (de complexité) | Une équation qui donne le coût $T(n)$ à partir du coût de problèmes plus petits | $T(n) = 2T(n-1) + 1$ |
| Diviser pour régner | On découpe le problème en $a$ sous-problèmes de taille $n/b$ | puissance2 : 1 sous-problème de taille $n/2$ |
| Mémoïsation | Stocker un résultat déjà calculé au lieu de le recalculer | puissance2 garde `puissance2(x, n/2)` dans une variable |
| Version itérative | Une boucle à la place des appels récursifs | Fibonacci avec trois variables `a`, `b`, `c` |
| $f = \Theta(g)$ ([[Notation Thêta]]) | $f$ grandit exactement comme $g$ : $f = O(g)$ et $g = O(f)$ | $n(n+1)/2 = \Theta(n^2)$ |
