---
type: concept
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Temps de calcul de n à n! selon la taille de l'entrée"
liens: ["[[Notation grand-O]]", "[[Pourquoi les constantes ne comptent pas]]", "[[Théorème de hiérarchie temporelle]]", "[[Problème traitable et non traitable]]"]
tags: [evalprog, concept]
---
Pour mettre les choses en perspective, voici un tableau qui montre le temps de calcul pour différentes complexités, avec un ordinateur effectuant $10^9$ opérations par seconde :

| **Complexité** | $n = 10$ | $n = 50$ | $n = 100$ | $n = 1000$ |
| --- | --- | --- | --- | --- |
| $n$ | $10^{-8}$ s | $5 \times 10^{-8}$ s | $10^{-7}$ s | $10^{-6}$ s |
| $n^2$ | $10^{-7}$ s | $2,5 \times 10^{-6}$ s | $10^{-5}$ s | $10^{-3}$ s |
| $n^3$ | $10^{-6}$ s | $1,25 \times 10^{-4}$ s | $10^{-3}$ s | 1 s |
| $2^n$ | $10^{-6}$ s | 13 jours | $4 \times 10^{13}$ ans | 💀 |
| $n!$ | 3,6 ms | $10^{48}$ ans | 💀 | 💀 |

> [!note] Pause café
> Vous voyez le problème ? Pour les complexités polynomiales ($n$, $n^2$, $n^3$), tout va bien. Les temps de calcul restent raisonnables même pour de grandes entrées.
> Mais dès qu'on passe en **exponentiel** ($2^n$) ou en **factoriel** ($n!$), c'est la catastrophe. Pour $n = 100$, $2^n$ opérations prendraient plus de temps que l'âge de l'Univers. Et $n!$ pour $n = 50$ ? On parle de $10^{48}$ ans. L'Univers n'aura probablement même plus d'étoiles à ce moment-là.
> C'est pourquoi la frontière polynomial/exponentiel est si importante.
