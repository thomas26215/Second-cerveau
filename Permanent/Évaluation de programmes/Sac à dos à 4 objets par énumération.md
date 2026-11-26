---
type: exemple
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "16 sous-ensembles, 6 trop lourds ; le meilleur est {2, 4}, valeur 90 pour un poids de 7"
liens: ["[[Résoudre une petite instance par énumération]]", "[[Problème du sac à dos]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
Capacité $W = 10$.

1. **Compter** : $2^4 = 16$ sous-ensembles.
2. à 4. **Lister, calculer, éliminer** : six sous-ensembles dépassent 10 kg et sont éliminés ({1, 3}, {1, 2, 3}, {1, 2, 4}, {1, 3, 4}, {2, 3, 4} et {1, 2, 3, 4}). Voici les meilleurs parmi ceux qui restent :

| Objets | Poids | Valeur |
| --- | --- | --- |
| {2, 4} | 7 | 90 |
| {3, 4} | 9 | 80 |
| {2, 3} | 10 | 70 |
| {1, 4} | 8 | 60 |

5. **Meilleur** : les objets {2, 4}, valeur 90 pour un poids de 7.
