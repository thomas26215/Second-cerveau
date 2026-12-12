---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Matrice d'adjacence (O(1) par arête, O(n²) mémoire, sommets figés), FS/APS (n + m mémoire, statique), listes de voisins (O(n + m), dynamique)"
liens: ["[[Objets algorithmiques autorisés en AGC]]", "[[Algorithme de Floyd-Warshall]]", "[[Trier avec un arbre binaire]]", "[[Réussir l'examen d'AGC]]"]
tags: [agc, concept, hors-cours, revision, piege-qcm]
---
Trois critères guident le choix : le **coût d'accès** aux arêtes, le **coût de stockage** et la **dynamicité** (ajouter ou retirer des arêtes et des sommets).

| Structure | Accès à une arête | Mémoire | Dynamicité | Quand la choisir |
| --- | --- | --- | --- | --- |
| Matrice d'adjacence | $O(1)$ | $O(n^2)$ | arêtes faciles, **sommets impossibles** sans refaire la matrice | graphe dense, algorithme qui teste beaucoup d'arêtes (Floyd-Warshall), graphe pondéré |
| FS / APS | $O(n)$ au pire | $n + m$ (minimale) | **aucune** : tout ajout recrée les tableaux | graphe fixe, peu de mémoire |
| Tableau (ou liste) de listes de voisins | $O(n)$ | $O(n + m)$ | ajout rapide d'arêtes, et de sommets si les sommets sont dans une liste | graphe qui évolue, construit au fur et à mesure |

**Matrice d'adjacence** : $A[i][j] = 1$ si l'arc $(i, j)$ existe, 0 sinon. Pour un graphe non orienté, $A[i][j] = A[j][i] = 1$ : la matrice est symétrique. Pour un graphe pondéré, on met le poids à la place du 1.

**FS / APS** : les sommets sont numérotés et on écrit à la suite, dans le tableau **FS** (File des Successeurs), les voisins du sommet 1, un séparateur, les voisins du sommet 2, un séparateur, etc. Le séparateur vaut 0 si les sommets sont numérotés à partir de 1 (−1 s'ils partent de 0). Le tableau **APS** (Adresse du Premier Successeur) donne, pour chaque sommet, l'indice dans FS où commence sa liste.
- Graphe à 4 sommets avec les arêtes $\{1, 2\}$ et $\{3, 4\}$ : FS = 2, 0, 1, 0, 4, 0, 3, 0 et APS = 0, 2, 4, 6.
- Un sommet **sans successeur** a directement le séparateur : deux 0 se suivent dans FS, et sa case APS vaut la précédente + 1.
- Pour un graphe pondéré, on double la structure (un second tableau pour les poids) ou on stocke des couples (voisin, poids).

**Listes de voisins** : un tableau de sommets dont chaque case contient la liste des voisins. Si les sommets changent aussi, le tableau devient une liste de sommets.

**Arbre binaire** : FS/APS est trop statique et une matrice ne dit pas qui est le père, le fils gauche ou le fils droit (sauf à coder les arêtes 1, 2, 3). On prend un objet sommet avec ses deux fils (voir [[Trier avec un arbre binaire]]).
