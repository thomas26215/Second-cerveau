---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "Si A ≤p B : B ∈ P donne A ∈ P, A ∉ P donne B ∉ P, A NP-difficile donne B NP-difficile ; transitivité"
liens: ["[[Réduction polynomiale]]", "[[Conséquences d'une réduction many-one]]", "[[Construire une réduction polynomiale]]", "[[Règles de logique usuelles]]"]
tags: [evalprog, concept, hors-cours, revision, formule]
---
Pour une réduction $A \leq_p B$ :

- Si $B \in P$, alors $A \in P$.
- Par contraposée : si $A \notin P$, alors $B \notin P$.
- Si $A$ est NP-difficile, alors $B$ est NP-difficile.
- Transitivité : si $A \leq_p B$ et $B \leq_p C$, alors $A \leq_p C$.
