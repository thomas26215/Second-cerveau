---
type: exemple
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "A → B → D → C → A, coût 80 : l'optimum ici, mais ce n'est pas garanti en général"
liens: ["[[Heuristique du plus proche voisin]]", "[[TSP à 4 villes par énumération]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Départ** : A.
2. **Plus proche** : B (10), parmi B (10), C (15) et D (20).
3. **Répéter** : depuis B, on va en D (25) plutôt qu'en C (35). Depuis D, il ne reste que C (30).
4. **Retour** : de C à A (15).
5. **Total** : $10 + 25 + 30 + 15 = 80$. C'est l'optimum ici, mais ce n'est pas garanti en général.
