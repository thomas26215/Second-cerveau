# Exercice 1

## Question 1
Le graphe complémentaire de G est :

## Question 2
Pour rappel une composante connexe d'un graphe est un sous-ensemble maximale de sommets où tous les points sont reliés entre eux pas au moins un chemin
Nous pouvons identifier deux composantes connexes de G :
$C_1=\{a,b,c,d\}$
$C_2=\{e\}$

## Question 3
Le graphe inverse de G' est :

## Question 4
Les composantes connexes de G' sont :
$C_1=\{a,b,c,d,e\}$
$C_3=\{f,g,h\}$

## Question 5
Les composantes fortement connexes de G' sont :
$C_1=\{a,c,e,d\}$ (Boucle $a -> c -> e -> d$)
$C_2=\{d\}$
$C_3=\{f,g,h\}$

# Exercice 2
## Question 1
On rappelle un graphe de couleurs est un graphe où chaque noeud est colorié d'une couleur, sans que deux noeuds voisins puissent être de même couleur. Un graphe bicolore rajoute une contrainte : le graphe ne peut pas avoir plus de deux couleurs

Sur le graphe $H_1$, nous pouvons colorier le graphe de la manière suivante :
- **Couleur rouge** : a, d, e
- **Couleur bleue** : b, c

Chacun des noeuds possèdent bien une couleur, sans que deux noeuds voisins soient de même couleur, et le graphe contient un maximum de deux couleurs : bleue et rouge

## Question 2
Le graphe $H_2$ n'est pas bicoloe. En effet, le triangle a, b, c oblige l'utilisation de 3 couleurs différentes

## Questions 3
Pour qu'un graphe ne soit pas bicolore, il doit contenir au moins un cycle de longueur impaire.
En effet, dans un graphe bicolore, les couleurs doivent obligatoirement alterner entre deux sommets voisins.

Voici quelques exemples :
- **Triangle (3 arêtes)** : Bleu - Rouge - Bleu. Le dernier sommet possède la même couleur que le sommet de départ. La coloration est donc impossible.
- **Carré (4 arêtes)** : Bleu - Rouge - Bleu - Rouge. Le dernier sommet possède une couleur différente du sommet de départ. La coloration est possible.
- **Pentagone (5 arêtes)** : Bleu - Rouge - Bleu - Rouge - Bleu. Le dernier sommet possède la même couleur que le sommet de départ. La coloration est donc impossible.

De manière générale, lorsqu'un cycle possède un nombre impair d'arêtes, l'alternance des deux couleurs conduit nécessairement à ce que deux sommets voisins aient la même couleur.

Ainsi, la présence d'un cycle impair est une condition suffisante pour qu'un graphe ne soit pas bicolore.

## Question 4
Non un graphe bicolore n'est pas forcément connexe. Prenons le graphe suivant :
```mermaid
graph LR
a --- b
c---d
```
- **Bleu** : a, c
- **Rouge** : b, d

D'après la propriété, ce graphe est bien un graphe bicolore. Ce dernier n'est pas connexe, nous pouvons y voir deux composantes connexes :
$C_1=\{a, b\}$
$C_2=\{c, d\}$

Ainsi, un graphe bicolore n'est pas forcément connexe

## Question 5
Un graphe est bicolore s'il ne contient pas de cycle impair, par équivalence à la question 3. Par l'alternance de deux couleurs, cela conduit forcément à ce que les deux noeuds situés à l'extrémité soient de couleurs différents

## Question 6
```pseudo
G <- Graphe
debut
	pour chaque sommet s de G:
		couleurs[s] = NON_COLORIE
	pour chaque sommet depart de G:
		si couleurs[depart] == NON_COLORIE:
			couleurs[depart] = ROUGE
			F <- file vide
			enfiler(F, depart)

			tant que F n'est pas vide:
				s <- defiler(F)
				pour chaque voisin v de s:
					si couleurs[v] == NON_COLORIE:
						si couleurs[s] == ROUGE:
							couleurs[v] = BLEU
						sinon:
							couleurs[v] = ROUGE
						enfiler(F, v)
					sinon si couleurs[v] == couleurs[s]:
						retourner FAUX

	retourner VRAI
fin
```

Un graphe bicolore n'étant pas forcément connexe, nous sommes obligés de parcourir tous les sommets (*ligne 5*).
Ensuite, nous propageons la couleur grâce à une file. Nous enfilons le premier sommet (s'il n'est pas colorié, pour éviter de repasser par les noeuds déjà coloriés). On défile ensuite un sommet, on colorie chacun de ses voisins non coloriés de la couleur opposée, puis on les enfile pour continuer la propagation.
Pendant la propagation, on regarde quand même les voisins déjà coloriés du sommet défilé (sans les réenfiler) pour vérifier que ce sommet $s$ n'a pas la même couleur que l'un de ses voisins. Si c'est le cas, on retourne FAUX, car un graphe bicolore ne peut pas avoir deux sommets voisins de même couleur. Cela s'explique par le fait qu'après avoir choisi la couleur du noeud de départ d'une composante connexe, la couleur de chaque sommet est imposée par l'alternance. Ainsi, un conflit indique qu'il y a un cycle impair, et le graphe n'est donc pas bicolore, comme vu à la question 3.
À la fin, une fois tous les noeuds coloriés sans qu'aucun noeud n'ait un voisin de même couleur, on retourne VRAI : le graphe est donc bicolore.

# Exercice 3

## Question 1
