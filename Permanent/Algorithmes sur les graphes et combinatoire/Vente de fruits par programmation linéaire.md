---
type: exemple
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation linéaire
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Examen 2026, Ex. 3 : 3 types de caisses, 12 caisses vendues, poires et pommes limitées ; x3 éliminé, optimum (4, 4, 4) pour 40 €"
liens: ["[[Réduire un programme linéaire à deux variables]]", "[[Résolution graphique d'un programme linéaire]]", "[[Méthode du simplexe]]"]
tags: [agc, exemple, hors-cours, revision]
---
**Énoncé** : 24 kg de poires, 32 kg de pommes et 12 caisses. Caisse 1 : 3 kg de poires et 3 kg de pommes, 5 €. Caisse 2 : 2 kg de poires et 3 kg de pommes, 4 €. Caisse 3 : 1 kg de poires et 2 kg de pommes, 1 €. Toutes les caisses sont vendues.

**Modélisation** : $x_1, x_2, x_3$ nombres de caisses de chaque type.

$$\begin{aligned} \text{maximiser } & 5x_1 + 4x_2 + x_3 \\ \text{sous } & 3x_1 + 3x_2 + 2x_3 \le 32 \quad \text{(pommes)} \\ & 3x_1 + 2x_2 + x_3 \le 24 \quad \text{(poires)} \\ & x_1 + x_2 + x_3 = 12 \quad \text{(caisses)} \\ & x_1, x_2, x_3 \ge 0 \end{aligned}$$

**Réduction** : $x_3 = 12 - x_1 - x_2$ donne : maximiser $4x_1 + 3x_2 + 12$ sous $x_1 + x_2 \le 8$ et $2x_1 + x_2 \le 12$.

**Graphique** : la droite $x_1 + x_2 = 8$ passe par $(0, 8)$ et $(8, 0)$ ; la droite $2x_1 + x_2 = 12$ par $(0, 12)$ et $(6, 0)$. Sommets : $(0, 0)$, $(6, 0)$, $(4, 4)$, $(0, 8)$. En $(6, 0)$ et $(0, 8)$, $4x_1 + 3x_2 = 24$ ; en $(4, 4)$, il vaut 28 : c'est l'optimum.

**Simplexe** : $z = 4x_1 + 3x_2$, $x_4 = 8 - x_1 - x_2$, $x_5 = 12 - 2x_1 - x_2$.
- $x_1$ entre : $x_4$ limite à 8, $x_5$ à 6, on prend $x_5$. $x_1 = 6 - \frac{1}{2}x_2 - \frac{1}{2}x_5$, donc $z = 24 + x_2 - 2x_5$ et $x_4 = 2 - \frac{1}{2}x_2 + \frac{1}{2}x_5$.
- $x_2$ entre : $x_4$ limite à 4, $x_1$ à 12, on prend $x_4$. $x_2 = 4 - 2x_4 + x_5$, donc $z = 28 - 2x_4 - x_5$ et $x_1 = 4 + x_4 - x_5$.
- Plus de coefficient positif : $z = 28$ avec $x_1 = x_2 = 4$.

**Solution** : $x_3 = 12 - 4 - 4 = 4$. Le producteur fait **4 caisses de chaque type** et gagne $28 + 12 = $ **40 €**. Les deux contraintes de fruits sont saturées ($x_4 = x_5 = 0$).
