# Exercice 1

## Question 1
Le graphe complémentaire de G est :
![[Drawing 2026-11-22 21.50.24.excalidraw]]

## Question 2
Pour rappel, une composante connexe d'un graphe est un sous-ensemble maximal de sommets où tous les sommets sont reliés entre eux par au moins un chemin.
Nous pouvons identifier deux composantes connexes de G :
$C_1=\{a,b,c,d\}$
$C_2=\{e\}$

## Question 3
Le graphe inverse de G' est :
![[Drawing 2026-11-22 21.52.02.excalidraw]]

## Question 4
G' étant orienté, on ignore le sens des arcs pour déterminer ses composantes connexes. Les composantes connexes de G' sont :
$C_1=\{a,b,c,d,e\}$
$C_2=\{f,g,h\}$

## Question 5
Les composantes fortement connexes de G' sont :
$C_1=\{a,c,e,d\}$ (Boucle $a \to c \to e \to d$)
$C_2=\{d\}$
$C_3=\{f,g,h\}$

# Exercice 2
## Question 1
On rappelle qu'un graphe colorié est un graphe où chaque nœud est colorié d'une couleur, sans que deux nœuds voisins puissent être de même couleur. Un graphe bicolore rajoute une contrainte : la coloration ne peut pas utiliser plus de deux couleurs.

Sur le graphe $H_1$, nous pouvons colorier le graphe de la manière suivante :
- **Couleur rouge** : a, d, e
- **Couleur bleue** : b, c

Chacun des nœuds possède bien une couleur, sans que deux nœuds voisins soient de même couleur, et la coloration utilise au maximum deux couleurs : bleue et rouge. Le graphe $H_1$ est donc bicolore.

## Question 2
Le graphe $H_2$ n'est pas bicolore. En effet, le triangle a, b, c oblige l'utilisation de 3 couleurs différentes : ses trois sommets sont voisins deux à deux.

## Question 3
Si un graphe contient un cycle de longueur impaire, alors il n'est pas bicolore.
En effet, dans un graphe bicolore, les couleurs doivent obligatoirement alterner entre deux sommets voisins.

Voici quelques exemples :
- **Triangle (3 arêtes)** : Bleu - Rouge - Bleu. Le dernier sommet possède la même couleur que le sommet de départ. La coloration est donc impossible.
- **Carré (4 arêtes)** : Bleu - Rouge - Bleu - Rouge. Le dernier sommet possède une couleur différente du sommet de départ. La coloration est possible.
- **Pentagone (5 arêtes)** : Bleu - Rouge - Bleu - Rouge - Bleu. Le dernier sommet possède la même couleur que le sommet de départ. La coloration est donc impossible.

De manière générale, lorsqu'un cycle possède un nombre impair d'arêtes, l'alternance des deux couleurs conduit nécessairement à ce que deux sommets voisins aient la même couleur.

Ainsi, la présence d'un cycle impair est une condition suffisante pour qu'un graphe ne soit pas bicolore.

## Question 4
Non, un graphe bicolore n'est pas forcément connexe. Prenons le graphe suivant :
```mermaid
graph LR
a --- b
c---d
```
- **Bleu** : a, c
- **Rouge** : b, d

Les deux arêtes relient chacune un sommet bleu et un sommet rouge, et seules deux couleurs sont utilisées : ce graphe est donc bien bicolore. Pourtant, il n'est pas connexe, nous pouvons y voir deux composantes connexes :
$C_1=\{a, b\}$
$C_2=\{c, d\}$

Ainsi, un graphe bicolore n'est pas forcément connexe.

## Question 5
Tout arbre est bicolore : il n'y a aucune condition.

Un arbre est un graphe connexe sans cycle. Nous avons vu à la question 3 qu'un cycle impair empêche un graphe d'être bicolore. Un arbre ne contenant aucun cycle, il ne contient donc pas de cycle impair. Cependant, la question 3 ne fonctionne que dans un sens : l'absence de cycle impair ne prouve pas à elle seule que le graphe est bicolore. Il faut donc construire une coloration.

Nous allons procéder étape par étape :
1. On choisit un sommet comme racine de l'arbre, au niveau 0. Donnons-lui la couleur rouge.
2. Ses enfants (niveau 1) sont coloriés en bleu, puis on alterne : niveau 2 en rouge, niveau 3 en bleu, etc.
3. Dans un arbre, chaque arête relie un parent à son enfant, c'est-à-dire deux niveaux qui se suivent. Comme l'arbre ne contient pas de cycle, aucune arête ne relie deux sommets du même niveau. Les deux extrémités de chaque arête ont donc des couleurs différentes.

Par exemple :
```mermaid
graph TD
a --- b
a --- c
b --- d
b --- e
c --- f
```
- **Rouge** (niveaux 0 et 2) : a, d, e, f
- **Bleu** (niveau 1) : b, c

⇒ On n'a utilisé que deux couleurs et deux voisins n'ont jamais la même couleur : tout arbre est donc bicolore, sans condition.

## Question 6
```pseudo
fonction estBicolore(G : graphe) : booléen
variables :
	couleurs : tableau indexé par les sommets de G
	F : file de sommets
debut
	// Initialisation : aucun sommet n'est encore colorié
	pour chaque sommet s de G :
		couleurs[s] <- NON_COLORIE

	// On parcourt tous les sommets, car le graphe peut ne pas être connexe
	pour chaque sommet depart de G :
		// Un sommet non colorié marque une nouvelle composante connexe
		si couleurs[depart] = NON_COLORIE :
			couleurs[depart] <- ROUGE
			F <- file vide
			enfiler(F, depart)

			// Parcours en largeur de la composante connexe
			tant que F n'est pas vide :
				s <- defiler(F)
				pour chaque voisin v de s :
					si couleurs[v] = NON_COLORIE :
						// v prend la couleur opposée à celle de s
						si couleurs[s] = ROUGE :
							couleurs[v] <- BLEU
						sinon :
							couleurs[v] <- ROUGE
						enfiler(F, v)
					sinon si couleurs[v] = couleurs[s] :
						// Deux voisins de même couleur : conflit
						retourner FAUX

	// Aucun conflit : la coloration en deux couleurs est valide
	retourner VRAI
fin
```

Un graphe bicolore n'étant pas forcément connexe, nous sommes obligés de parcourir tous les sommets (deuxième boucle `pour`).
Ensuite, nous propageons la couleur grâce à une file. Nous enfilons le premier sommet (s'il n'est pas colorié, pour éviter de repasser par les nœuds déjà coloriés). On défile ensuite un sommet, on colorie chacun de ses voisins non coloriés de la couleur opposée, puis on les enfile pour continuer la propagation.
Pendant la propagation, on regarde quand même les voisins déjà coloriés du sommet défilé (sans les réenfiler) pour vérifier que ce sommet $s$ n'a pas la même couleur que l'un de ses voisins. Si c'est le cas, on retourne FAUX, car un graphe bicolore ne peut pas avoir deux sommets voisins de même couleur. Cela s'explique par le fait qu'après avoir choisi la couleur du nœud de départ d'une composante connexe, la couleur de chaque sommet est imposée par l'alternance. Ainsi, un conflit indique qu'il y a un cycle impair, et le graphe n'est donc pas bicolore, comme vu à la question 3.
À la fin, une fois tous les nœuds coloriés sans qu'aucun nœud n'ait un voisin de même couleur, on retourne VRAI : le graphe est donc bicolore.

# Exercice 3

## Question 1
- **Variables** : Les valeurs à déterminer sont les nombres de paquets de chaque type. On pose donc $x_1$ le nombre de paquets offensifs et $x_2$ le nombre de paquets défensifs.
- **Objectif** : On veut maximiser le nombre total de paquets : $z=x_1+x_2$
- **Contraintes** :
	- **Terrains** : Un paquet offensif en utilise 7 et un paquet défensif en utilise 9, avec 63 cartes disponibles : $7x_1+9x_2\le 63$
	- **Sorts offensifs** : Un paquet offensif en utilise 9 et un paquet défensif en utilise 5, avec 45 cartes disponibles : $9x_1+5x_2\le 45$
	- **Sorts de défense** : Un paquet offensif en utilise 3 et un paquet défensif en utilise 6, avec 30 cartes disponibles : $3x_1+6x_2\le 30$
	- **Diversité** : Les deux amis veulent au moins un paquet de chaque type : $x_1\ge 1$ et $x_2\ge 1$

Comme on ne peut pas créer une fraction de paquet, $x_1$ et $x_2$ sont des entiers.

**Forme canonique** : On multiplie par $-1$ les contraintes en $\ge$ pour obtenir des $\le$ :
$$\begin{cases}
\text{maximiser} & x_1+x_2\\
\text{avec les contraintes} & 7x_1+9x_2\le 63\\
& 9x_1+5x_2\le 45\\
& 3x_1+6x_2\le 30\\
& -x_1\le -1\\
& -x_2\le -1\\
& x_1,x_2\ge 0
\end{cases}$$

**Forme standard** : On ajoute les variables d'écart $x_3$, $x_4$, $x_5$, $x_6$ et $x_7$ :
$$\begin{cases}
z=x_1+x_2\\
x_3=63-7x_1-9x_2\\
x_4=45-9x_1-5x_2\\
x_5=30-3x_1-6x_2\\
x_6=-1+x_1\\
x_7=-1+x_2\\
x_1,x_2,x_3,x_4,x_5,x_6,x_7\ge 0
\end{cases}$$

## Question 2
Le problème ne comporte que deux variables, il peut donc être résolu graphiquement. On pose $x_1=x$ et $x_2=y$, puis on trace les droites correspondant aux contraintes :
- **Terrains** : $y=-\frac{7}{9}x+7$
- **Sorts offensifs** : $y=-\frac{9}{5}x+9$
- **Sorts de défense** : $y=-\frac{1}{2}x+5$
- **Diversité** : $x=1$ et $y=1$

![[Devoir 1 - Exercice 3 - méthode graphique.excalidraw]]

La droite des terrains passe au-dessus de toute la zone admissible : cette contrainte n'est jamais limitante, il y a toujours assez de terrains.

Les solutions du problème sont contenues dans le polygone défini par les points $(1,1)$, $(\frac{40}{9},1)$, $(\frac{40}{13},\frac{45}{13})$ et $(1,\frac{9}{2})$ (zone hachurée sur la figure).

La recherche de la solution optimale nous conduit à déplacer la droite $y=-x+b$ vers le haut. L'expression à maximiser a la plus grande valeur au niveau de l'intersection des droites des sorts offensifs et des sorts de défense. En remplaçant $x=10-2y$ dans $9x+5y=45$, on obtient $90-13y=45$, d'où :
$$x=\frac{40}{13}\approx 3{,}08\qquad y=\frac{45}{13}\approx 3{,}46\qquad z=\frac{85}{13}\approx 6{,}54$$

**Solution entière** : Les paquets étant en nombre entier, on a $z\le 6$. On cherche donc les points entiers de la droite $x_1+x_2=6$ qui respectent toutes les contraintes :

| $(x_1,x_2)$ | Terrains $\le 63$ | Sorts offensifs $\le 45$ | Sorts de défense $\le 30$ | Admissible |
| ----------- | ----------------- | ------------------------ | ------------------------- | ---------- |
| $(1,5)$     | $52$              | $34$                     | $33$                      | Non        |
| $(2,4)$     | $50$              | $38$                     | $30$                      | Oui        |
| $(3,3)$     | $48$              | $42$                     | $27$                      | Oui        |
| $(4,2)$     | $46$              | $46$                     | $24$                      | Non        |
| $(5,1)$     | $44$              | $50$                     | $21$                      | Non        |

Les deux amis peuvent donc créer au maximum **6 paquets** : 3 offensifs et 3 défensifs, ou 2 offensifs et 4 défensifs.

## Question 3
Dans la forme standard, la solution de base initiale donne $x_6=x_7=-1<0$ : elle n'est pas admissible et l'algorithme du simplexe ne peut pas démarrer. On effectue donc un changement de variable en posant $x_1=1+x'_1$ et $x_2=1+x'_2$ avec $x'_1,x'_2\ge 0$. En remplaçant, puis en simplifiant la contrainte des sorts de défense par 3 (la variable d'écart $x_5$ est alors celle de cette contrainte simplifiée), on obtient :
$$\begin{cases}
\text{maximiser} & x'_1+x'_2+2\\
\text{avec les contraintes} & 7x'_1+9x'_2\le 47\\
& 9x'_1+5x'_2\le 31\\
& x'_1+2x'_2\le 7\\
& x'_1,x'_2\ge 0
\end{cases}$$

Que nous passons sous forme standard :
$$\begin{cases}
z=2+x'_1+x'_2\\
x_3=47-7x'_1-9x'_2\\
x_4=31-9x'_1-5x'_2\\
x_5=7-x'_1-2x'_2\\
x'_1,x'_2,x_3,x_4,x_5\ge 0
\end{cases}$$

La solution de base est $(x'_1,x'_2,x_3,x_4,x_5)=(0,0,47,31,7)$ et la valeur de l'objectif est $z=2$.

**Première itération** : Les variables hors-base $x'_1$ et $x'_2$ ont le même coefficient dans la fonction objectif, on choisit d'augmenter $x'_1$. Dans les contraintes nous avons :
- $x'_1>\frac{47}{7}\approx 6{,}71\Rightarrow x_3<0$
- $x'_1>\frac{31}{9}\approx 3{,}44\Rightarrow x_4<0$ : contrainte la plus stricte
- $x'_1>7\Rightarrow x_5<0$

On exprime donc $x'_1$ dans la deuxième équation :
$$x'_1=\frac{31}{9}-\frac{5}{9}x'_2-\frac{1}{9}x_4$$

En remplaçant $x'_1$, le programme se simplifie en :
$$\begin{cases}
z=\frac{49}{9}+\frac{4}{9}x'_2-\frac{1}{9}x_4\\
x_3=\frac{206}{9}-\frac{46}{9}x'_2+\frac{7}{9}x_4\\
x'_1=\frac{31}{9}-\frac{5}{9}x'_2-\frac{1}{9}x_4\\
x_5=\frac{32}{9}-\frac{13}{9}x'_2+\frac{1}{9}x_4
\end{cases}$$

La solution de base est $(x'_1,x'_2,x_3,x_4,x_5)=(\frac{31}{9},0,\frac{206}{9},0,\frac{32}{9})$ et la valeur de l'objectif est $z=\frac{49}{9}$.

**Deuxième itération** : C'est au tour de $x'_2$ d'entrer en base, car son coefficient dans $z$ est positif. Dans les contraintes nous avons :
- $x'_2>\frac{206}{46}\approx 4{,}48\Rightarrow x_3<0$
- $x'_2>\frac{31}{5}=6{,}2\Rightarrow x'_1<0$
- $x'_2>\frac{32}{13}\approx 2{,}46\Rightarrow x_5<0$ : contrainte la plus stricte

On exprime donc $x'_2$ dans la dernière équation :
$$x'_2=\frac{32}{13}+\frac{1}{13}x_4-\frac{9}{13}x_5$$

En remplaçant $x'_2$, le programme se simplifie en :
$$\begin{cases}
z=\frac{85}{13}-\frac{1}{13}x_4-\frac{4}{13}x_5\\
x_3=\frac{134}{13}+\frac{5}{13}x_4+\frac{46}{13}x_5\\
x'_1=\frac{27}{13}-\frac{2}{13}x_4+\frac{5}{13}x_5\\
x'_2=\frac{32}{13}+\frac{1}{13}x_4-\frac{9}{13}x_5
\end{cases}$$

Il n'y a plus de variable à coefficient positif dans l'expression de $z$, nous sommes donc arrivés au bout de la maximisation avec $x'_1=\frac{27}{13}$ et $x'_2=\frac{32}{13}$. En revenant aux variables de départ :
$$x_1=1+\frac{27}{13}=\frac{40}{13}\qquad x_2=1+\frac{32}{13}=\frac{45}{13}\qquad z=\frac{85}{13}$$

Nous retrouvons bien les résultats de la solution graphique. De plus, $x_3=\frac{134}{13}>0$ : il reste des terrains, ce qui confirme que cette contrainte n'est pas limitante, alors que $x_4=x_5=0$ indique que tous les sorts offensifs et de défense sont utilisés.

L'algorithme du simplexe ne garantit pas une solution entière. Comme à la question 2, on a $z\le 6$, et les solutions entières $(3,3)$ et $(2,4)$ atteignent cette valeur : les deux amis peuvent créer au maximum **6 paquets**.

# Outils utilisés
J'ai utilisé Obsidian pour la rédaction de ce document
LaTeX a été utilisé pour la rédaction des formules mathématiques
Excalidraw (un plugin d'Obsidian) a été utilisé pour réaliser les images (dessins)