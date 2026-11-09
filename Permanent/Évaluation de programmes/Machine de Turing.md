---
type: concept
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Septuplet (Q, q0, F, Γ, B, Σ, δ)"
liens: ["[[Composants d'une machine de Turing]]", "[[Fonction de transition]]", "[[Alphabet]]", "[[Algorithme]]", "[[Thèse de Church-Turing]]", "[[Configuration d'une machine de Turing]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]", "[[Chapitre 4 - Classes de complexité]]"]
tags: [evalprog, concept, definition, formule]
---
Une machine de Turing est définie mathématiquement comme un septuplet.

> [!important] À retenir
> Une **machine de Turing** $M$ est un septuplet $(Q, q_0, F, \Gamma, B, \Sigma, \delta)$ où :
> - $Q$ est l'ensemble **fini** d'états,
> - $q_0 \in Q$ est l'**état initial**,
> - $F \subseteq Q$ est l'ensemble des **états finaux** (ou acceptants),
> - $\Gamma$ est l'**alphabet du ruban** (tous les symboles qui peuvent apparaître sur le ruban),
> - $B \in \Gamma$ est le symbole **blanc** (case vide),
> - $\Sigma \subseteq (\Gamma \setminus \{B\})$ est l'**alphabet d'entrée** (les symboles utilisés pour écrire les données),
> - $\delta : Q \times \Gamma \to Q \times \Gamma \times \{G, D\}$ est la **fonction de transition**.
