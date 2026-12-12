---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "File, couleurs BLANC/GRIS/NOIR ; calcule les distances (en nombre d'arêtes) et les pères depuis s ; O(n + m)"
liens: ["[[Bordure et parcours d'un graphe]]", "[[Parcours en profondeur]]", "[[Retrouver un chemin avec le tableau des pères]]", "[[Calculer les composantes connexes]]", "[[Objets algorithmiques autorisés en AGC]]"]
tags: [agc, methode, hors-cours, revision]
---
**Principe** : partir de $s$ et visiter les sommets de proche en proche avec une **file**. BLANC = pas encore vu, GRIS = vu mais voisins pas tous traités, NOIR = tous les voisins marqués (le NOIR est facultatif).

```
Données : f : File de sommets, vide
          couleur[u] ← BLANC pour tout u
          d[u] ← ∞ et pere[u] ← NULL pour tout u
Fonction parcoursLargeur(G, s)
début
  d[s] ← 0
  couleur[s] ← GRIS
  f.add(s)
  tant que ¬f.empty() faire
    u ← f.poll()                        // le plus ancien sommet découvert
    pour chaque sommet v voisin de u faire
      si couleur[v] = BLANC alors       // v découvert pour la première fois
        couleur[v] ← GRIS
        d[v] ← d[u] + 1
        pere[v] ← u
        f.add(v)
    couleur[u] ← NOIR
  retourner pere, d
```

- $d[v]$ est la **distance** (nombre d'arêtes) de $s$ à $v$ : le parcours en largeur donne les plus courts chemins dans un graphe **non pondéré**.
- Les sommets non accessibles depuis $s$ gardent $d = \infty$.
- L'arbre est stocké dans le sens **fils → père** ([[Retrouver un chemin avec le tableau des pères]]).
- Coût : chaque sommet entre une fois dans la file et chaque arête est examinée une fois, soit $O(n + m)$ avec des listes de voisins.
- C'est une **base à adapter** : recherche d'un sommet (on s'arrête quand on le trouve), calcul de composantes, collecte de données.
