---
type: concept
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "La machine accepte si f(ω) est définie et laisse f(ω) sur le ruban"
liens: ["[[Langage décidable]]", "[[Machine qui ajoute 1 à un nombre binaire]]"]
tags: [evalprog, concept, definition]
---
> [!important] À retenir
> Soit $f : \Sigma^* \to \Sigma^*$. Une machine de Turing $M$ **décide** $f$ si, pour tout mot $\omega$ :
> - $M$ accepte $\omega$ si $f(\omega)$ est définie,
> - $M$ rejette $\omega$ si $f(\omega)$ n'est pas définie,
> - Quand $f(\omega)$ est définie, le ruban contient $f(\omega)$ à la fin du calcul.
