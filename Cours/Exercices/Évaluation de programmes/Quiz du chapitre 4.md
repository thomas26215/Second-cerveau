---
type: exercice
matiere: Évaluation de programmes
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Bilan sur grand-O, P, NP et l'exponentiel"
liens: ["[[Notation grand-O]]", "[[Classe P]]", "[[Classe NP]]"]
tags: [evalprog, exercice, quiz]
---
> [!question] Quiz rapide Bilan du chapitre
> 1. $3n^3 + 100n^2 + 5 =$ ?
>     - a) $O(n^2)$
>     - b) $O(n^3)$
>     - c) $O(n^4)$
>     - d) b) et c) sont tous les deux corrects
> 2. Un problème dans $\mathcal{P}$ est aussi dans $\mathcal{NP}$ ?
>     - a) Toujours
>     - b) Jamais
>     - c) Ça dépend
> 3. Un problème dans $\mathcal{NP}$ peut être résolu en temps polynomial par une machine déterministe ?
>     - a) Toujours
>     - b) On ne sait pas (c'est la question P vs NP)
>     - c) Jamais
> 4. Un algorithme en $O(2^n)$ est :
>     - a) Polynomial
>     - b) Exponentiel
>     - c) Linéaire

> [!success]- Réponse
> 1. **d)** $O(n^3)$ est la borne la plus précise, mais $O(n^4)$ est aussi techniquement correct (si $f = O(n^3)$, alors $f = O(n^4)$ aussi). En pratique, on cherche la borne la plus serrée, donc $O(n^3)$.
> 2. **a)** Oui, toujours ! $\mathcal{P} \subseteq \mathcal{NP}$. Une machine déterministe est un cas particulier de machine non déterministe.
> 3. **b)** C'est exactement la question P vs NP ! On ne sait pas si tout problème $\mathcal{NP}$ peut être résolu efficacement de manière déterministe.
> 4. **b)** Exponentiel.
