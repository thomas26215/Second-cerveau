---
type: exemple
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Examen 2026, Ex. 1 : objet Sommet (valeur, fils gauche, fils droit), insertion à gauche si plus petit, à droite si plus grand, puis parcours en profondeur infixe"
liens: ["[[Arbre, forêt et arborescence]]", "[[Représenter un graphe en mémoire]]", "[[Parcours en profondeur]]", "[[Réussir l'examen d'AGC]]"]
tags: [agc, exemple, hors-cours, revision]
---
**Problème** : trier un tableau $T$ de $N$ entiers tous différents dans un tableau $TT$, à l'aide d'un arbre binaire.

**Choix de la structure** : l'arbre se construit par ajouts successifs, donc FS/APS (statique) ne convient pas. Une matrice d'adjacence est modifiable mais ne dit pas qui est le père, le fils gauche ou le fils droit, sauf à coder les arêtes (1 = père, 2 = fils gauche, 3 = fils droit). Le plus simple : un type `Sommet` avec `getValue()`, `addLeft(int)`, `addRight(int)`, `getLeft()` et `getRight()`.

**Solution** : la première valeur devient la racine. Chaque valeur suivante descend dans l'arbre : à **gauche** si elle est plus petite que le sommet courant, à **droite** si elle est plus grande, jusqu'à une place libre où elle devient un fils. On recopie ensuite l'arbre dans $TT$ par un parcours en profondeur **infixe** (gauche, sommet, droite) : les valeurs sortent dans l'ordre croissant.

```
Fonction ajoutVal(sommet, valeur)
début
  si valeur < sommet.getValue() alors           // la valeur va à gauche
    gauche ← sommet.getLeft()
    si gauche = null alors sommet.addLeft(valeur) sinon ajoutVal(gauche, valeur)
  sinon                                          // la valeur va à droite
    droite ← sommet.getRight()
    si droite = null alors sommet.addRight(valeur) sinon ajoutVal(droite, valeur)

Fonction collecteTri(sommet, TT, i)              // i : prochaine case libre de TT
début
  si sommet.getLeft() ≠ null alors i ← collecteTri(sommet.getLeft(), TT, i)
  TT[i] ← sommet.getValue()
  i ← i + 1
  si sommet.getRight() ≠ null alors i ← collecteTri(sommet.getRight(), TT, i)
  retourner i

Fonction triArbre(T, n)
début
  racine ← new Sommet(T[1])
  pour i ← 2 à n faire ajoutVal(racine, T[i])
  collecteTri(racine, TT, 1)
  retourner TT
```

Le compteur `i` doit être **renvoyé** par `collecteTri` (ou partagé) : sinon les appels récursifs écrivent tous au même endroit.
