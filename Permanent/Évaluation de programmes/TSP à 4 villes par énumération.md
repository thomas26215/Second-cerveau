---
type: exemple
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "3 tours possibles ; le meilleur est A → B → D → C → A, de coût 80"
liens: ["[[Résoudre une petite instance par énumération]]", "[[Problème du voyageur de commerce]]", "[[Plus proche voisin sur le TSP à 4 villes]]", "[[Compter les tours du TSP]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Compter** : $(4-1)!/2 = 3!/2 = 3$ tours.
2. à 4. **Lister, calculer, éliminer** :

| Tour | Calcul | Coût |
| --- | --- | --- |
| A→B→C→D→A | 10 + 35 + 30 + 20 | 95 |
| A→B→D→C→A | 10 + 25 + 30 + 15 | 80 |
| A→C→B→D→A | 15 + 35 + 25 + 20 | 95 |

5. **Meilleur** : A → B → D → C → A, de coût 80.
