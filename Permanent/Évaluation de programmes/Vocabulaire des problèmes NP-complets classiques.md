---
type: concept
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "Littéral, clause, FNC, SAT, k-SAT, TSP, version décisionnelle, sac à dos, k-coloration, biparti, χ(G), pseudo-polynomial, approximation, heuristique, FPT"
liens: ["[[Calcul propositionnel]]", "[[Forme normale conjonctive]]", "[[Problème SAT]]", "[[3-SAT]]", "[[Problème du voyageur de commerce]]", "[[Problème du sac à dos]]", "[[Coloration de graphe]]", "[[Complexité pseudo-polynomiale]]", "[[Quatre stratégies face à un problème NP-difficile]]"]
tags: [evalprog, concept, hors-cours, revision, definition]
---
| Notion | Définition | Exemple |
| --- | --- | --- |
| Littéral | Une variable $x$ ou sa négation $\neg x$ | $x_1$, $\neg x_2$ |
| Clause | Des littéraux reliés par « ou » ($\vee$). Elle est vraie si au moins un littéral est vrai | $(x_1 \vee \neg x_2 \vee x_3)$ |
| [[Forme normale conjonctive\|FNC (forme normale conjonctive)]] | Des clauses reliées par « et » ($\wedge$). La formule est vraie si toutes les clauses sont vraies | $(x_1 \vee x_2) \wedge (\neg x_1 \vee x_3)$ |
| [[Problème SAT\|SAT]] | Existe-t-il une affectation des variables qui rend la formule vraie ? | |
| $k$-SAT | SAT où chaque clause a exactement $k$ littéraux | 2-SAT, [[3-SAT]] |
| [[Problème du voyageur de commerce\|TSP (voyageur de commerce)]] | Trouver le tour le moins cher qui passe une fois par chaque ville et revient au départ | 4 villes A, B, C, D |
| Version décisionnelle | La même question posée en oui/non, avec un seuil | « Existe-t-il un tour de coût $\leq k$ ? » |
| [[Problème du sac à dos\|Sac à dos]] | Choisir des objets (poids, valeur) pour maximiser la valeur sans dépasser la capacité $W$ | $W = 10$, 4 objets |
| [[Coloration de graphe\|$k$-coloration]] | Colorier les sommets avec $k$ couleurs, sans que deux voisins aient la même couleur | 2-coloration, 3-coloration |
| Graphe biparti | On peut séparer les sommets en deux groupes, avec toutes les arêtes qui vont d'un groupe à l'autre | $\{a, d, f\}$ et $\{b, c, e\}$ |
| Nombre chromatique $\chi(G)$ | Le plus petit $k$ tel que $G$ soit $k$-coloriable | un cycle impair a $\chi = 3$ |
| Pseudo-polynomial | Polynomial en la valeur des nombres de l'entrée, mais pas en leur taille (nombre de bits) | $O(nW)$ pour le sac à dos |
| Approximation | Un algorithme polynomial qui donne une solution garantie proche de l'optimum | Christofides : au plus $1{,}5 \times$ l'optimum |
| Heuristique | Une méthode souvent efficace, sans garantie | plus proche voisin, recuit simulé |
| Complexité paramétrée (FPT) | Un algorithme en $f(k) \times n^c$ : l'explosion ne dépend que d'un petit paramètre $k$ | couverture de sommets en $O(2^k \times n)$ |
