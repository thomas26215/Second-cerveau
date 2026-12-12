---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Non orienté : relancer un parcours depuis chaque sommet non numéroté ; orienté : table des correspondances ; fortement connexes : descendants ∩ ancêtres (O(nm)) ou Tarjan"
liens: ["[[Connexité et forte connexité]]", "[[Parcours en largeur]]", "[[Parcours en profondeur]]", "[[Caractérisation des graphes]]"]
tags: [agc, methode, hors-cours, revision]
---
**Graphe non orienté (ou orienté symétrique)** : un parcours depuis $x$ donne toute la composante de $x$. On relance depuis chaque sommet pas encore numéroté.

```
Données : n ← 0 ; cc[u] ← 0 pour tout u
Fonction composanteConnexeNOriente(G)
début
  pour chaque x de G tel que cc[x] = 0 faire
    n ← n + 1                                  // nouvelle composante
    parcours (largeur ou profondeur) depuis x en mettant cc[y] ← n pour chaque y atteint
```

**Graphe orienté (connexité simple)** : un parcours ne donne qu'une partie de la composante. Si un parcours lancé depuis un nouveau sommet atteint un sommet $y$ déjà numéroté, les deux numéros désignent la **même** composante : on le note dans une table `corr` (`corr[n] ← cc[y]`), puis on unifie les numéros à la fin. Autre solution : symétriser la matrice ($A'[i][j] = A'[j][i] = 1$ si $A[i][j] = 1$) et appliquer l'algorithme non orienté.

**Composantes fortement connexes, version simple** : la composante de $s$ est l'intersection de ses **descendants** (parcours de $G$ depuis $s$) et de ses **ancêtres** (parcours du graphe inverse $G^{-1}$ depuis $s$). On recommence depuis chaque sommet non numéroté. Coût : $O(m)$ pour $G^{-1}$, $O(m)$ par sommet pour les deux parcours, soit $O(nm)$.

**Algorithme de Tarjan** : un seul parcours en profondeur. Deux piles (`p` : sommets de la composante en cours, `q` : le parcours) et deux tableaux (`nv[x]` : numéro de visite, `pPetit[x]` : plus petit numéro de visite atteignable). Quand tous les voisins de $x$ sont vus et que `pPetit[x] = nv[x]`, $x$ est l'**entrée** d'une composante : on dépile `p` jusqu'à $x$ et on numérote ces sommets. Il améliore la complexité de la version simple.
