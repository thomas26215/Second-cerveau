---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Arbre = non orienté, connexe, acyclique, n − 1 arêtes, une seule chaîne entre deux sommets ; forêt ; arbre couvrant ; arborescence avec racine, père, fils, profondeur"
liens: ["[[Arbre couvrant de poids minimal]]", "[[Trier avec un arbre binaire]]", "[[Connexité et forte connexité]]"]
tags: [agc, concept, definition, hors-cours, revision, piege-qcm]
---
**Arbre** : graphe non orienté, **connexe** et **acyclique**. Les sommets qui ont au plus un voisin sont des **feuilles**.

Pour un graphe non orienté à $n$ sommets, ces affirmations sont **équivalentes** :
1. $G$ est un arbre.
2. Deux sommets quelconques sont reliés par une **chaîne élémentaire unique**.
3. $G$ est connexe, mais retirer n'importe quelle arête le déconnecte.
4. $G$ est connexe et a **$n - 1$ arêtes**.
5. $G$ est acyclique et a $n - 1$ arêtes.
6. $G$ est acyclique, mais ajouter n'importe quelle arête crée un cycle.

- **Forêt** : graphe non orienté acyclique, dont les composantes connexes sont des arbres.
- **Arbre couvrant** d'un graphe $G$ : graphe partiel de $G$ (tous les sommets) acyclique et connexe.
- **Arborescence** (arbre enraciné) : un arbre où l'on distingue un sommet, la **racine**.
- **Père / fils** : sur une arête, le père est le sommet le plus proche de la racine. Un père peut avoir plusieurs fils, un fils n'a qu'un père.
- **Profondeur** d'un sommet : longueur de la chaîne qui le relie à la racine. Profondeur de l'arborescence : le maximum.
- **Arbre binaire** : chaque sommet a au plus deux fils (gauche et droit).
