---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Plus courts chemins depuis x0, poids positifs ou nuls ; on fixe à chaque étape le sommet de Y à plus petite distance provisoire et on met à jour ses voisins"
liens: ["[[Algorithme de Bellman-Ford]]", "[[Algorithme de Floyd-Warshall]]", "[[Retrouver un chemin avec le tableau des pères]]", "[[Programmation gloutonne]]"]
tags: [agc, methode, hors-cours, revision, piege-qcm]
---
Plus courts chemins **d'origine unique** $x_0$ vers tous les sommets d'un graphe pondéré, avec des **poids positifs ou nuls**. Algorithme « à fixation d'étiquettes ».

- $pcd[x]$ : plus courte distance **provisoire** de $x_0$ à $x$ ; $prec[x]$ : sommet précédent sur ce chemin.
- $X$ : sommets dont la distance est **définitive** ; $Y = V \setminus X$.

```
Fonction plusCourtChDijkstra(G, x0)
début
  pcd[x0] ← 0 ; X ← {x0} ; Y ← V \ {x0}
  pour chaque sommet x ≠ x0 faire pcd[x] ← +∞ ; prec[x] ← −1
  pour chaque voisin y de x0 faire pcd[y] ← d(x0, y) ; prec[y] ← x0
  tant que ∃ y ∈ Y tel que pcd[y] < +∞ faire
    prendre y ∈ Y tel que pcd[y] soit minimum     // choix glouton
    pour chaque z ∈ Y ∩ Γ(y) faire
      si pcd[z] > pcd[y] + d(y, z) alors           // passer par y est plus court
        pcd[z] ← pcd[y] + d(y, z)
        prec[z] ← y
    X ← X ∪ {y} ; Y ← Y \ {y}                     // la distance de y est fixée
```

- À la fin, $Y$ ne contient plus que les sommets inaccessibles depuis $x_0$.
- **Complexité** : au plus $n$ itérations, chaque arête examinée une fois, et chercher le minimum coûte $n$ comparaisons : $O(n^2)$ avec un simple tableau.
- **Pourquoi pas de poids négatifs** : un circuit de coût total négatif ferait diminuer les distances indéfiniment et l'algorithme ne se terminerait pas sur un graphe quelconque. Avec des poids négatifs, on utilise [[Algorithme de Bellman-Ford|Bellman-Ford]].
- Dérouler à la main : un tableau avec une colonne par sommet, une ligne par étape, et le sommet fixé entouré.
