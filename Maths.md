# Exercice 2
## Question 1
**Variables** : On veut déterminer le nombre de sites internet à réaliser dans le mois. $x_i\in(i\{1,2,3\})$

**Fonction objectif :** On cherche à maximiser au mieux le chiffre d'affaire de l'entreprise.
$$z=500x_1+300x_2+200x_3$$
**Contraintes** : L'entreprise veut 10 sites : $x_1+x_2+x_3=10$
Le développeur prend 12 heures pour réaliser le premier type de site, 16 heures pour le deuxième et 4 heures pour le 3e avec un temps total de 136 heures
Le graphiste met 24 heures pour faire le premier site, 4 heures pour le deuxième type et 8 heures pour le troisième avec un total de 160 heures

$$12x_1+16x_2+4x_3=136$$
$$24x_1+4x_2+8x_3=160$$

**Programme linéaire :**
Maximiser : $500x_1+300x_2+200x_3$
Avec les contraintes : $12x_1+16x_2+4x_3=136$
					 $24x_1+4x_2+8x_3=160$
					 $x_1+x_2+x_3=10$


## Question 2
Actuellement, nous avons un problème à trois variables. Impossible donc à résoudre graphiques. Cependant, grâce à la première contrainte, nous pouvons réduire ce problème à deux variables en exprimant $x_3$ grâce à $x_1$ et $x_2$ :
$$x_1+x_2+x_3=10 \leftrightarrow x_3=10-x_1-x_2$$
Ainsi, pouvons réécrire la fonction objectif :
$$z=500x_1+300x_2+200(10-x_1-x_2) = 300x_1+100x_2=2000$$
De même pour les contraintes :
......

En simplifiant les résultats :
......

Résolution graphique :
.....


## Question 3
**Tour 1** :
1. **Lire la solution :** Les variables hors-base sont $x_1$ et $x_2$. On les met à 0, ce qui donne $e_1=24, e_2=20$ et $z=20$
2. **Variable entrante :** Dans z, les coefficients sont +3 pour $x_1$ et +1 pour $x_2$. Les plus grand est celui de $x_1$, donc $x_1$ entre
3. **Variable sortante :** On augmente $x_1$, $x_2$ restant à 0 :
	1. Pour que $e_1=24-2x_1$, il faut $x_1\leq12$
	2. Pour que $e_2=20-4x_1$, il faut $x_1\leq5$
La deuxime ligne bloque en premier, donc on sort $e_2$