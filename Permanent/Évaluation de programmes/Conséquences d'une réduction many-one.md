---
type: concept
matiere: Évaluation de programmes
theme: Indécidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Si A ≤m B et B décidable alors A décidable ; contraposée : A indécidable donne B indécidable ; transitivité par g ∘ f"
liens: ["[[Réduction]]", "[[Montrer qu'un problème est indécidable par réduction]]", "[[Conséquences d'une réduction polynomiale]]", "[[Règles de logique usuelles]]"]
tags: [evalprog, concept, hors-cours, revision, formule]
---
- Si $A \leq_m B$ et $B$ est décidable, alors $A$ est décidable.
- Par contraposée : si $A \leq_m B$ et $A$ est indécidable, alors $B$ est indécidable. C'est la règle qu'on utilise dans les exercices.
- Transitivité : si $A \leq_m B$ et $B \leq_m C$, alors $A \leq_m C$. La fonction qui marche est $g \circ f$ (on applique $f$, puis $g$).
