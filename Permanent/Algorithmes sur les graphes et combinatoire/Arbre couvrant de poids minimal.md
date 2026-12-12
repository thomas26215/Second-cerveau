---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation gloutonne
chapitre: 4
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Propriété de la coupe : l'arête strictement la plus légère d'une coupe est dans l'ACPM ; Borůvka, Kruskal (arêtes triées, graphes denses), Prim (un arbre qui grandit, graphes peu denses)"
liens: ["[[Programmation gloutonne]]", "[[Arbre, forêt et arborescence]]", "[[Cycles hamiltoniens et approximation du voyageur de commerce]]"]
tags: [agc, concept, hors-cours, revision]
---
**Problème** : dans un graphe non orienté connexe pondéré, trouver un ensemble $T$ d'arêtes, acyclique, qui relie tous les sommets et dont le poids total $w(T) = \sum_{e \in T} w(e)$ est **minimal**. Utile pour relier des sites par des lignes électriques au moindre coût.

Énumérer tous les arbres couvrants coûte $O(n!)$. Mais une **stratégie gloutonne est optimale** grâce à cette propriété :

> Pour toute coupe du graphe, si une arête de la coupe est de poids strictement inférieur aux autres, elle appartient à l'arbre couvrant de poids minimal.

On part des sommets sans arêtes et on ajoute, à chaque étape, l'arête la plus légère qui relie deux composantes différentes.

| Algorithme | Principe | Adapté à | Complexité |
| --- | --- | --- | --- |
| Borůvka | pour chaque composante, la plus petite arête qui la relie à une autre ; on fusionne | — | $O(M \log N)$ |
| Kruskal | parcourir les arêtes **triées par poids croissant**, garder celles qui relient deux arbres différents | graphes denses | $O(M \log N)$ |
| Prim | un **seul arbre** qui grandit depuis un sommet en ajoutant l'arête minimale qui touche un nouveau sommet | graphes peu denses | $O(M + N \log N)$ |

Une propriété permet d'affirmer qu'un glouton optimal existe ; c'est ensuite sa mise en œuvre qui fixe sa complexité.
