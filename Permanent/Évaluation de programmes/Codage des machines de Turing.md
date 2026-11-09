---
type: concept
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Toute machine M se code en un mot ⟨M⟩ sur {0,1}"
liens: ["[[Un programme est une donnée]]", "[[Langage diagonal]]", "[[Machine de Turing universelle]]", "[[Chapitre 2 - Les machines de Turing]]"]
tags: [evalprog, concept, definition]
---
Imaginons une idée bizarre : **décrire une machine de Turing sous forme de mot**. Autrement dit, une machine de Turing peut être une **donnée** pour une autre machine de Turing !

> [!tip] À vous de jouer !
> C'est exactement ce qui se passe pour un compilateur, un débogueur, un antivirus…, le programme est *à la fois* un outil et une donnée.

On peut coder n'importe quelle machine de Turing comme un mot sur $\{0, 1\}^*$. On note $\langle M \rangle$ le codage de la machine $M$.

> [!example] Exemple
> *On associe à chaque symbole et état un nombre de 0 :*
>
> | $0$ | $1$ | $B$ | $G$ | $D$ | $q_0$ | $q_1$ | $q_i$ | $q_p$ |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | 0 | 00 | 000 | 0000 | 00000 | 000000 | 0000000 | 00000000 | 000000000 |
>
> *On sépare les symboles par des 1. Ainsi, la transition $\delta(q_0, 1) = (q_i, 1, D)$ se code :*
>
> $$1\underbrace{000000}_{q_0}1\underbrace{00}_{1}1\underbrace{00000000}_{q_i}1\underbrace{00}_{1}1\underbrace{00000}_{D}1$$
>
> *La machine entière est le mot obtenu en concaténant tous les codes de ses transitions.*
