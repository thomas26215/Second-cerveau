---
type: methode
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Écrire une somme par boucle, calculer de l'intérieur vers l'extérieur, utiliser les sommes usuelles, garder le terme dominant"
liens: ["[[Règles de comptage]]", "[[Sommes usuelles]]", "[[Triple boucle imbriquée]]", "[[Compter les décompositions en pièces de 1, 2 et 5]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Écrire une somme par boucle**, avec les mêmes bornes que la boucle.
2. **Calculer la boucle la plus intérieure d'abord** : $\sum_{k=1}^{j} 1 = j$.
3. **Remonter boucle par boucle** avec les [[Sommes usuelles|sommes usuelles]].
4. **Vérifier sur un petit $n$** en comptant à la main.
5. **Garder le terme dominant** pour donner la complexité en $O$.
