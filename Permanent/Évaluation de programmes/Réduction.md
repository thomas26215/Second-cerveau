---
type: concept
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "A ≤ B : si on résout B, on résout A, donc B est au moins aussi difficile"
liens: ["[[Problème indécidable]]", "[[Problème de l'acceptation]]", "[[Problème de l'arrêt]]", "[[Réduction polynomiale]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, definition, formule, piege-qcm]
---
> [!important] À retenir
> L'idée d'une réduction est : si on pouvait résoudre le problème $B$, alors on pourrait aussi résoudre le problème $A$. Or on *sait* que $A$ est indécidable. Donc $B$ est aussi indécidable.
> C'est un raisonnement par *contraposition* :
> - Si “$B$ décidable” implique “$A$ décidable”,
> - et si $A$ est indécidable,
> - alors $B$ est indécidable.

> [!note] Pause café
> On *réduit* un problème connu comme impossible à notre nouveau problème. Si le nouveau était possible, l'ancien le serait aussi.

> [!important] À retenir
> **Définition formelle.** Une **réduction** du langage $A$ au langage $B$ est une fonction **calculable** $f : \Sigma^* \to \Sigma^*$ telle que, pour tout mot $\omega$ :
>
> $$\omega \in A \iff f(\omega) \in B$$
>
> On note $A \le B$ (“$A$ se réduit à $B$”).
> **Propriété fondamentale :** si $A \le B$ et $B$ est décidable, alors $A$ est décidable. Par contraposée : si $A$ est indécidable et $A \le B$, alors $B$ est indécidable.

> [!tip] À vous de jouer !
> Attention au sens de la réduction ! $A \le B$ signifie que $A$ est **au plus aussi difficile** que $B$, pas l'inverse. On transforme une instance de $A$ en une instance de $B$. Si on sait résoudre $B$, on sait résoudre $A$ (en transformant puis en résolvant). Donc $B$ est *au moins* aussi difficile que $A$.
