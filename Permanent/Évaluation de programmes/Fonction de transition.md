---
type: concept
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "δ(q, a) = (q', b, D) ; partielle, elle arrête la machine là où elle n'est pas définie"
liens: ["[[Machine de Turing]]", "[[Étape de calcul]]", "[[Langage reconnu]]"]
tags: [evalprog, concept, definition, piege-qcm]
---
La fonction de transition $\delta$ est le cœur de la [[Machine de Turing|machine]]. Elle dit : “Si je suis dans l'état $q$ et que je lis le symbole $a$, alors j'écris le symbole $b$, je passe dans l'état $q'$, et je me déplace vers la **G**auche ou la **D**roite.”

On note : $\delta(q, a) = (q', b, D)$ signifie “dans l'état $q$, en lisant $a$ : écrire $b$, passer en $q'$, aller à droite.”

> [!important] À retenir
> **Point important :** la fonction $\delta$ est souvent **partielle**, c'est-à-dire qu'elle n'est pas forcément définie pour tous les couples $(q, a)$. Quand $\delta(q, a)$ n'est pas définie, la machine **s'arrête**. C'est le mécanisme fondamental d'arrêt d'une machine de Turing.
> Par convention, $\delta$ n'est jamais définie pour les états finaux $q \in F$, ce qui force la machine à s'arrêter dès qu'elle atteint un état acceptant.
