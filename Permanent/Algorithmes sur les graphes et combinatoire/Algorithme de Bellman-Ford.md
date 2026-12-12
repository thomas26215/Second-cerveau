---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation dynamique
chapitre: 3
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Plus courts chemins depuis u avec des poids de signe quelconque, sans circuit absorbant ; on corrige les étiquettes sur toutes les arêtes, au plus n − 1 fois ; O(nm)"
liens: ["[[Algorithme de Dijkstra]]", "[[Programmation dynamique]]", "[[Retrouver un chemin avec le tableau des pères]]"]
tags: [agc, methode, hors-cours, revision, piege-qcm]
---
Plus courts chemins d'origine unique $u$, avec des poids **de signe quelconque**, à condition qu'il n'y ait **pas de circuit absorbant** (circuit de poids total négatif). Algorithme « à correction d'étiquettes ».

```
Fonction plusCourtChBellmanFord(G, u)
début
  pcd[u] ← 0 ; prec[u] ← −1
  pour chaque sommet x ≠ u faire pcd[x] ← +∞ ; prec[x] ← −1
  nIter ← 1 ; modif ← VRAI
  tant que nIter < n ∧ modif faire
    modif ← FAUX
    pour chaque arête (x, y) de G faire
      si pcd[y] > pcd[x] + d(x, y) alors   // passer par x est plus court
        pcd[y] ← pcd[x] + d(x, y)
        prec[y] ← x
        modif ← VRAI
    nIter ← nIter + 1
```

- Au plus $n - 1$ tours, chacun examine les $m$ arêtes : $O(nm)$. On s'arrête dès qu'un tour ne modifie rien.
- **Détecter un circuit absorbant** : refaire un tour sur toutes les arêtes. Si une distance diminue encore, il y a un circuit absorbant.
- **Plus longs chemins** (graphe sans circuit) : initialiser à $-\infty$ et remplacer $>$ par $<$.
- **Dijkstra ou Bellman-Ford ?** Dijkstra est plus rapide mais exige des poids positifs ou nuls ; Bellman-Ford accepte les poids négatifs.
- Dérouler à la main : une ligne `pcd` et une ligne `prec` par tour, comme un tableau.
