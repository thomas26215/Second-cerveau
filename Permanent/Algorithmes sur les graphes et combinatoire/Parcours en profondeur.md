---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Pile : on descend vers un voisin BLANC tant qu'il en reste, sinon on dépile ; version récursive plus courte"
liens: ["[[Parcours en largeur]]", "[[Bordure et parcours d'un graphe]]", "[[Calculer les composantes connexes]]", "[[Objets algorithmiques autorisés en AGC]]"]
tags: [agc, methode, hors-cours, revision]
---
**Principe** : descendre le plus loin possible ; quand un sommet n'a plus de voisin non visité, revenir au dernier sommet qui en a encore un. On obtient une forêt d'arborescences en profondeur.

```
Données : p : Pile de sommets, vide
          couleur[u] ← BLANC pour tout u
Fonction parcoursProfondeur(G, s)
début
  couleur[s] ← GRIS
  p.push(s)
  tant que ¬p.empty() faire
    u ← p.peek()                        // le dernier sommet ouvert
    trouve ← faux
    prochainVoisin ← vrai
    tant que ¬trouve ∧ prochainVoisin faire
      si u a encore un voisin alors
        v ← prochain voisin de u
        si couleur[v] = BLANC alors     // on descend vers v
          couleur[v] ← GRIS
          p.push(v)
          trouve ← vrai
      sinon prochainVoisin ← faux
    si ¬trouve alors p.pop()            // u est fermé : retour arrière
```

Version **récursive** (la pile est gérée par les appels) :

```
Fonction profondeurRec(G, u)
début
  couleur[u] ← GRIS
  pour chaque sommet v voisin de u faire
    si couleur[v] = BLANC alors
      pere[v] ← u
      profondeurRec(G, v)
```

- Coût $O(n + m)$ avec des listes de voisins.
- Différence avec la largeur : une **pile** (dernier ouvert) au lieu d'une **file** (premier ouvert).
- Comme la largeur, l'algorithme est générique : il faut l'adapter à la structure de données (matrice, FS/APS, listes) et au calcul demandé.
