---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Conjonction de clauses, chaque clause étant une disjonction de littéraux"
liens: ["[[Calcul propositionnel]]", "[[Problème SAT]]", "[[3-SAT]]"]
tags: [evalprog, concept, definition, formule]
---
Une expression est en **forme normale conjonctive (FNC)** si elle est de la forme :

$$C_1 \land C_2 \land \ldots \land C_m$$

où chaque $C_i$ est une **clause** (disjonction de littéraux) :

$$C_i = \ell_1 \lor \ell_2 \lor \ldots \lor \ell_k$$

et chaque $\ell_j$ est un **littéral** ($p$ ou $\neg p$).

> [!example] Exemple
> *$(p \lor q) \land (\neg r) \land (\neg p \lor r)$ est en FNC.*
> - *Clause 1 : $p \lor q$*
> - *Clause 2 : $\neg r$*
> - *Clause 3 : $\neg p \lor r$*
>
> *Cette formule est-elle satisfaisable ? Essayons $p = \text{vrai}$, $q = \text{vrai}$, $r = \text{faux}$ :*
> - *$p \lor q = V \lor V = V$ ✓*
> - *$\neg r = \neg F = V$ ✓*
> - *$\neg p \lor r = F \lor F = F$ ✗*
>
> *Raté ! La clause 3 n'est pas satisfaite.*
> *Essayons $p = \text{faux}$, $q = \text{vrai}$, $r = \text{faux}$ :*
> - *$p \lor q = F \lor V = V$ ✓*
> - *$\neg r = V$ ✓*
> - *$\neg p \lor r = V \lor F = V$ ✓*
>
> *Toutes les clauses sont satisfaites ! La formule est **satisfaisable**.*
