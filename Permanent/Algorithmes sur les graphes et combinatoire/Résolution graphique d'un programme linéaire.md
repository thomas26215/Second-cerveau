---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation linéaire
chapitre: 2
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "2 variables : tracer chaque droite, garder le bon demi-plan, zone réalisable convexe, faire glisser la droite objectif ; l'optimum est sur un sommet du polygone"
liens: ["[[Programme linéaire]]", "[[Méthode du simplexe]]", "[[Réduire un programme linéaire à deux variables]]"]
tags: [agc, methode, hors-cours, revision]
---
Possible seulement avec **deux variables** (sinon, se ramener à deux : [[Réduire un programme linéaire à deux variables]]).

1. **Tracer chaque contrainte** comme une droite (remplacer $\le$ par $=$) en calculant deux points, souvent les intersections avec les axes : $x_1 + x_2 = 8$ passe par $(0, 8)$ et $(8, 0)$.
2. **Garder le bon demi-plan** : tester l'origine. Si $(0, 0)$ vérifie la contrainte, la zone est du côté de l'origine.
3. **Zone réalisable** : l'intersection de tous les demi-plans et du quart $x_1, x_2 \ge 0$. C'est un polygone **convexe**, à hachurer ou colorier.
4. **Droite objectif** : tracer $c_1 x_1 + c_2 x_2 = z$ pour une valeur de $z$, de pente $-c_1/c_2$, puis la **faire glisser parallèlement** dans le sens où $z$ augmente (maximisation) ou diminue (minimisation).
5. **L'optimum est le dernier sommet** de la zone touché par la droite. Calculer ses coordonnées en résolvant le système des deux droites qui s'y croisent.
6. **Vérifier** en calculant $z$ en chaque sommet du polygone : le meilleur est l'optimum. Si la droite objectif est parallèle à un côté, tout ce côté est optimal.
7. **Conclure** avec les unités du problème (« 4 caisses de chaque type, 40 € »).

Une contrainte qui ne touche pas la zone réalisable à l'optimum n'est pas saturée : sa variable d'écart est non nulle.
