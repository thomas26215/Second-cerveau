---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "f calculable en temps polynomial avec x ∈ L1 si et seulement si f(x) ∈ L2"
liens: ["[[Réduction]]", "[[Problème NP-complet]]", "[[Classe P]]", "[[Prouver qu'un problème est NP-complet]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]"]
tags: [evalprog, concept, definition, formule]
---
> [!important] À retenir
> Une **transformation polynomiale** (ou [[Réduction|réduction]] polynomiale) de $L_1$ vers $L_2$ est une fonction $f$ qui :
> - est calculable en temps polynomial,
> - vérifie : $x \in L_1 \Leftrightarrow f(x) \in L_2$.
>
> On note $L_1 \le_p L_2$ (“$L_1$ se réduit polynomialement à $L_2$”).

> [!note] Pause café
> Une réduction polynomiale, c'est comme un traducteur. Vous avez un problème en français ($L_1$) et un solveur qui ne parle que l'anglais ($L_2$). Si vous pouvez **traduire rapidement** votre problème en anglais (en temps polynomial), et si le solveur anglais donne la bonne réponse, alors vous pouvez résoudre votre problème français.
> La conséquence : si le problème français est difficile, le problème anglais l'est **au moins autant** (sinon la traduction + résolution serait une méthode facile pour résoudre le problème français).

**Propriétés** :

- Si $L_1 \le_p L_2$ et $L_2 \in \mathcal{P}$, alors $L_1 \in \mathcal{P}$.
- Si $L_1 \le_p L_2$ et $L_1 \notin \mathcal{P}$, alors $L_2 \notin \mathcal{P}$.

La seconde propriété est la contraposée de la première. C'est la puissance de la réduction : elle permet de “transférer” la difficulté d'un problème à un autre.
