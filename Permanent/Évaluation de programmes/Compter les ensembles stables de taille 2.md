---
type: exemple
matiere: Évaluation de programmes
theme: Outils mathématiques
cours: "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"
td: "5 à 8"
resume: "C(4, 2) = 6 paires de sommets à tester ; en général C(n, k), exponentiel pour k ≈ n/2"
liens: ["[[Compter des possibilités]]", "[[Problème de l'ensemble indépendant]]", "[[Formules de dénombrement]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
Dans un graphe à 4 sommets :

1. **Ce qu'on choisit** : 2 sommets parmi 4, sans ordre.
2. **Formule** : $C(4, 2) = \dfrac{4!}{2! \times 2!} = \dfrac{24}{4} = 6$.
3. **Doublons** : aucun, l'ordre ne compte déjà pas.
4. **Vérification** : {1, 2}, {1, 3}, {1, 4}, {2, 3}, {2, 4}, {3, 4}. Il y en a bien 6 ✓.
5. **Conclusion** : 6 candidats à tester. En général, il y en a $C(n, k)$, ce qui devient exponentiel pour $k \approx n/2$.
