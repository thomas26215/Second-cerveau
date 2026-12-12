---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation linéaire
chapitre: 2
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Forme standard ; faire entrer la variable hors base au plus grand coefficient positif ; contrainte la plus stricte ; l'exprimer et la substituer partout ; stop quand plus aucun coefficient positif"
liens: ["[[Forme canonique et forme standard]]", "[[Résolution graphique d'un programme linéaire]]", "[[Vente de fruits par programmation linéaire]]"]
tags: [agc, methode, hors-cours, revision]
---
**Idée** : partir du sommet $(0, 0, \dots)$ de la zone réalisable et se déplacer de sommet en sommet le long du bord, en augmentant l'objectif à chaque fois. L'optimum local trouvé est global car la zone est convexe.

1. **Mettre en forme standard** : une variable d'écart par contrainte, $x_{n+i} = b_i - \sum a_{ij} x_j$.
2. **Solution de base** : variables hors base à 0 ; noter le vecteur des valeurs et $z$.
3. **Variable entrante** : la variable hors base qui a le **plus grand coefficient positif** dans $z$.
4. **Contrainte la plus stricte** : pour chaque équation où cette variable a un coefficient **négatif**, calculer jusqu'où on peut l'augmenter avant que la variable de base devienne négative (les autres hors base restent à 0). Écrire par exemple « $x_1 > 6 \Rightarrow x_5 < 0$ ». La plus petite borne l'emporte. Une équation où le coefficient est positif ne limite rien.
5. **Pivot** : exprimer la variable entrante à partir de cette équation, puis la **remplacer partout** (dans $z$ et dans les autres équations). Simplifier.
6. **Nouvelle solution** : variables hors base à 0, lire les valeurs et $z$.
7. **Recommencer** au 3 tant qu'un coefficient de $z$ est **positif**.
8. **Fin** : tous les coefficients de $z$ sont négatifs ou nuls. La constante de $z$ est l'optimum ; lire les valeurs des variables du problème.

**Exemple** (courgettes et navets) : $z = 4x_1 + 5x_2$, $x_3 = 8 - 2x_1 - x_2$, $x_4 = 7 - x_1 - 2x_2$.
- $x_2$ entre (coefficient 5). $x_3$ limite à 8, $x_4$ à $7/2$ : on prend $x_4$. $x_2 = \frac{7}{2} - \frac{1}{2}x_1 - \frac{1}{2}x_4$, d'où $z = \frac{35}{2} + \frac{3}{2}x_1 - \frac{5}{2}x_4$ et $x_3 = \frac{9}{2} - \frac{3}{2}x_1 + \frac{1}{2}x_4$.
- $x_1$ entre (coefficient $\frac{3}{2}$). $x_3$ limite à 3, $x_2$ à 7 : on prend $x_3$. $x_1 = 3 - \frac{2}{3}x_3 + \frac{1}{3}x_4$, d'où $z = 22 - x_3 - 2x_4$.
- Plus de coefficient positif : $z = 22$ avec $x_1 = 3$, $x_2 = 2$.

**Pièges** : garder toutes les fractions exactes, recopier le terme constant de $z$, et ne pas oublier de recalculer **toutes** les équations après chaque pivot. Le simplexe est très rapide en pratique, mais exponentiel dans le pire cas.
