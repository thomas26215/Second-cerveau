---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation linéaire
chapitre: 2
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Une contrainte d'égalité permet d'exprimer une variable en fonction des autres et de la remplacer partout, pour passer de 3 à 2 variables et résoudre graphiquement"
liens: ["[[Résolution graphique d'un programme linéaire]]", "[[Vente de fruits par programmation linéaire]]", "[[Programme linéaire]]"]
tags: [agc, methode, hors-cours, revision]
---
La méthode graphique ne marche qu'avec deux variables. Avec **trois variables et une contrainte d'égalité** (« il vend **toutes** ses caisses », « le mélange fait **exactement** une tonne »), on élimine une variable.

1. Tirer une variable de l'égalité : $x_1 + x_2 + x_3 = 12$ donne $x_3 = 12 - x_1 - x_2$.
2. La remplacer dans la **fonction objectif** : une constante apparaît (la garder pour la valeur finale).
3. La remplacer dans **chaque contrainte** et simplifier.
4. Traduire sa positivité : $x_3 \ge 0$ devient $x_1 + x_2 \le 12$ (souvent redondante, mais à vérifier).
5. Résoudre le programme à deux variables (graphique ou simplexe).
6. Recalculer la variable éliminée et la valeur de l'objectif **avec la constante**.
