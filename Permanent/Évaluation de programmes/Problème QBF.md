---
type: exemple
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Formule booléenne quantifiée : le SAT de PSPACE"
liens: ["[[Hiérarchie des classes de complexité]]", "[[Problème SAT]]", "[[Théorème de Savitch]]"]
tags: [evalprog, exemple, definition]
---
> [!example] Exemple
> ***PSPACE-complet : le problème QBF.***
> *La **formule booléenne quantifiée** (Quantified Boolean Formula) est une formule de la forme :*
>
> $$\forall x_1\, \exists x_2\, \forall x_3\, \cdots\, \varphi(x_1, \ldots, x_n)$$
>
> *On demande si elle est vraie. Ce problème est **PSPACE-complet** : il est le “SAT de PSPACE”. Si SAT est la question canonique de $\mathcal{NP}$, QBF est la question canonique de PSPACE. En pratique, QBF est au cœur de la **vérification formelle** (model checking), de la planification en IA, et de l'analyse de protocoles cryptographiques.*
