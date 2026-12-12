---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Plus courts chemins entre tous les couples sur la matrice : passer par z est-il un raccourci ? Trois boucles, O(n³)"
liens: ["[[Algorithme de Dijkstra]]", "[[Algorithme de Bellman-Ford]]", "[[Représenter un graphe en mémoire]]"]
tags: [agc, methode, hors-cours, revision]
---
Calcule le **distancier** (plus courte distance entre tous les couples de sommets) sur une **matrice d'adjacence pondérée**, avec $A[x, y] = +\infty$ quand $x$ et $y$ ne sont pas reliés.

```
Données : A : matrice d'adjacence pondérée de G
Résultat : PCC[x, y] : sommet qui précède y sur le plus court chemin de x à y (initialisé à x)
Fonction plusCourtChMatriciel(G)
début
  pour chaque sommet z de G faire          // z : sommet intermédiaire essayé
    pour chaque sommet x de G faire
      pour chaque sommet y de G faire
        si A[x, z] ≠ +∞ ∧ A[z, y] ≠ +∞ ∧ A[x, z] + A[z, y] < A[x, y] alors
          A[x, y] ← A[x, z] + A[z, y]      // passer par z est un raccourci
          PCC[x, y] ← z
```

- **Idée** : pour chaque couple $(x, y)$, passer par $z$ est-il un raccourci ?
- **Complexité** : $O(n^3)$, trois boucles imbriquées sur les $n$ sommets.
- On reconstruit le chemin à l'envers : $y$ est précédé par $z_1 = PCC[x, y]$, puis $z_2 = PCC[x, z_1]$, etc. jusqu'à $x$.
- En cherchant des **détours** au lieu de raccourcis, il calcule des plus longs chemins (graphe sans cycle).
