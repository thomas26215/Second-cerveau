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
Pour qu'un graphe ne soit pas bicolore, ce dernier doit comporter une boucle impaire. Voici quelques exemples :
- Triangle : Bleu - Rouge - Bleu. Les deux extrémités contiennent la même couleur
- Carré : Bleu - Rouge - Bleu - Rouge. Les deux extrémités ne contiennent pas la même couleur
- Pentagone : Bleu - Rouge - Bleu - Rouge - Bleu.