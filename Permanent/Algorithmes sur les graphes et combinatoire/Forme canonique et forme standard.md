---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation linéaire
chapitre: 2
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Canonique : maximiser, contraintes ≤, variables ≥ 0 ; standard : une variable d'écart par contrainte, x(n+i) = b(i) − somme ; variables de base et hors base ; (N, B, A, b, c, v)"
liens: ["[[Programme linéaire]]", "[[Méthode du simplexe]]"]
tags: [agc, methode, formule, hors-cours, revision, piege-qcm]
---
**Forme canonique** : on **maximise**, toutes les contraintes sont des $\le$ avec une constante à droite, toutes les variables sont $\ge 0$.

$$\text{maximiser } \sum_{j=1}^{n} c_j x_j \quad \text{avec} \quad \sum_{j=1}^{n} a_{ij} x_j \le b_i \ (i = 1, \dots, m) \quad \text{et} \quad x_j \ge 0$$

**Passer en forme canonique**
1. **Minimiser** $f$ revient à **maximiser** $-f$ : on change le signe de tous les coefficients de l'objectif.
2. Une contrainte $\ge$ se multiplie par $-1$ pour devenir un $\le$.
3. Une **égalité** $= b$ devient deux contraintes : $\le b$ et, coefficients inversés, $\le -b$.
4. Une variable **sans contrainte de signe** $x_j$ se remplace par $x_j' - x_j''$ avec $x_j' \ge 0$ et $x_j'' \ge 0$, partout (objectif et contraintes).

**Forme standard** (celle du simplexe) : on ajoute à chaque contrainte $i$ une **variable d'écart** $x_{n+i} \ge 0$ qui mesure ce qui reste de la ressource :

$$x_{n+i} = b_i - \sum_{j=1}^{n} a_{ij} x_j \quad \text{et} \quad x_{n+i} \ge 0$$

- **Variables de base** : celles à gauche du signe égal (au départ, les variables d'écart).
- **Variables hors base** : celles à droite (au départ, les variables du problème).
- **Solution de base** : on met les variables hors base à 0, chaque variable de base vaut sa constante $b_i$.

**Forme générale** : $z = v + \sum_{j \in N} c_j x_j$ et $x_i = b_i - \sum_{j \in N} a_{ij} x_j$ pour $i \in B$, avec $N$ les indices hors base, $B$ les indices de base, $A$ la matrice des $a_{ij}$, $b$ le vecteur des constantes, $c$ celui des coefficients de l'objectif et $v$ la constante de l'objectif. Le programme est décrit par $(N, B, A, b, c, v)$.
