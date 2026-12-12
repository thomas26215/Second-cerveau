---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Remonter de v à s par pere[] en empilant, puis dépiler pour avoir le chemin dans le bon sens"
liens: ["[[Parcours en largeur]]", "[[Algorithme de Dijkstra]]", "[[Algorithme de Bellman-Ford]]"]
tags: [agc, methode, hors-cours, revision]
---
Après un parcours (ou Dijkstra, Bellman-Ford), le tableau `pere[]` (ou `prec[]`) donne l'arbre dans le sens fils → père. Pour obtenir le chemin de $s$ à $v$ :

```
Données : p : Pile de sommets ; l : Liste (le chemin)
Fonction chemin(G, s, v, pere)
début
  si pere[v] = NULL alors afficher("pas de chemin entre s et v")
  sinon
    tant que v ≠ s faire          // on remonte de v jusqu'à s
      p.push(v)
      v ← pere[v]
    l.add(v)                      // v vaut s
    tant que ¬p.empty() faire     // on dépile : le chemin est remis à l'endroit
      l.add(p.pop())
  retourner l
```
