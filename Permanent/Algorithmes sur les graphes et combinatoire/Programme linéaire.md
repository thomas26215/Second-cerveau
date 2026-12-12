---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation linéaire
chapitre: 2
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Modéliser en 3 étapes : variables, fonction objectif à maximiser ou minimiser, contraintes linéaires (dont positivité)"
liens: ["[[Forme canonique et forme standard]]", "[[Résolution graphique d'un programme linéaire]]", "[[Méthode du simplexe]]", "[[Vente de fruits par programmation linéaire]]"]
tags: [agc, concept, methode, hors-cours, revision]
---
Un **programme linéaire** est formé de **variables réelles**, d'un **objectif** linéaire à maximiser ou minimiser, et de **contraintes** linéaires (inégalités larges $\le$ ou $\ge$ sur des sommes de variables avec des coefficients).

**Modéliser en 3 étapes**
1. **Variables** : ce que l'on décide (surfaces, nombres de caisses, de tablettes…). Écrire en une phrase ce que représente chaque $x_i$.
2. **Fonction objectif** : ce que l'on optimise, en fonction des variables. On **maximise** un revenu, un bénéfice, une production ; on **minimise** une dépense ou un temps. C'est toujours la fonction objectif qui est maximisée ou minimisée, jamais les contraintes.
3. **Contraintes** : les ressources limitées (stocks, heures de travail, nombre de caisses), une par ressource, plus les contraintes de **positivité** $x_i \ge 0$.

**Exemple (courgettes et navets)** : $x_1$ m² de courgettes (4 kg/m², 2 L de nutriment A et 1 L de B par m²), $x_2$ m² de navets (5 kg/m², 1 L de A et 2 L de B), 8 L de A et 7 L de B.

$$\begin{aligned} \text{maximiser } & z = 4x_1 + 5x_2 \\ \text{sous } & 2x_1 + x_2 \le 8 \quad \text{(nutriment A)} \\ & x_1 + 2x_2 \le 7 \quad \text{(nutriment B)} \\ & x_1, x_2 \ge 0 \end{aligned}$$

Solution : $x_1 = 3$, $x_2 = 2$, $z = 22$ kg.

Avec 2 variables, on résout **graphiquement** ; au-delà, avec le **simplexe**. Si une contrainte est une **égalité**, elle permet souvent d'éliminer une variable ([[Réduire un programme linéaire à deux variables]]).
