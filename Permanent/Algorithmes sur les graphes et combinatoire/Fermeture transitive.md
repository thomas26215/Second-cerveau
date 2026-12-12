---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Γ*(x) = tous les descendants ; G* a un arc entre deux sommets dès qu'il existe un chemin ; A* = A + A² + … + A^(n−1), O(n⁴)"
liens: ["[[Représenter un graphe en mémoire]]", "[[Algorithme de Floyd-Warshall]]", "[[Chemin, chaîne, cycle et circuit]]"]
tags: [agc, concept, hors-cours, revision]
---
- **Fermeture transitive d'un sommet** $\Gamma^*(x)$ : tous les sommets placés sur un chemin issu de $x$, c'est-à-dire ses descendants. $\Gamma^{-1}(x)$ désigne ses ancêtres.
- **Fermeture transitive du graphe** $G^*$ : on ajoute un arc $(x, z)$ dès qu'il existe un chemin de $x$ à $z$. Elle répond en $O(1)$ à « existe-t-il un chemin de $x$ à $y$ ? ».

Avec la matrice d'adjacence $A$ et le produit **booléen**, $A^k[x][y] = 1$ s'il existe un chemin de longueur exactement $k$ de $x$ à $y$. Donc :

$$A^* = A + A^2 + A^3 + \dots + A^{n-1}$$

Ce calcul coûte $O(n^4)$ : il ne vaut la peine que si l'on pose très souvent la question de l'existence d'un chemin.
