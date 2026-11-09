---
type: concept
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "M s'arrête-t-elle sur ω ? Indécidable, par réduction depuis l'acceptation"
liens: ["[[Problème de l'acceptation]]", "[[Réduction]]", "[[Preuve directe de l'indécidabilité de l'arrêt]]", "[[Conjecture de Collatz]]", "[[Langage semi-décidable]]", "[[Problème NP-difficile]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]", "[[Chapitre 2 - Les machines de Turing]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, theoreme]
---
> [!abstract] Problème de l'arrêt
> **Données :** Une machine de Turing $M$ et un mot $\omega \in \Sigma^*$
> **Question :** Est-ce que $M$ s'arrête sur $\omega$ ?

> [!important] À retenir
> **Théorème** : Le problème de l'arrêt est indécidable.

> [!tip] À vous de jouer !
> **Il est impossible d'écrire un programme qui détermine si un autre programme va s'arrêter ou tourner indéfiniment.**

**Idée de la preuve** : On [[Réduction|réduit]] le [[Problème de l'acceptation|problème de l'acceptation]] au problème de l'arrêt. L'argument est le suivant :

Supposons qu'il existe une machine $M_{arr}$ qui décide le problème de l'arrêt. On construit une machine $M'$ qui décide le problème de l'acceptation :

1. Sur la donnée $(M, \omega)$, on demande à $M_{arr}$ si $M$ s'arrête sur $\omega$.
2. Si la réponse est “non” (la machine $M$ ne s'arrête pas), alors $M$ n'accepte certainement pas $\omega$ : on rejette.
3. Si la réponse est “oui” (la machine $M$ s'arrête), on simule $M$ sur $\omega$ (on sait qu'elle va s'arrêter !) et on accepte si et seulement si $M$ accepte.

$M'$ déciderait le problème de l'acceptation. Or on a prouvé que c'est impossible. Donc $M_{arr}$ ne peut pas exister.

> [!note] Pause café
> Le problème de l'arrêt a des conséquences pratiques. Il explique pourquoi :
> - Les compilateurs ne peuvent pas toujours détecter les boucles infinies.
> - Les antivirus ne peuvent pas détecter *tous* les virus.
> - La vérification automatique de programmes a des limites fondamentales.
>
> Ce n'est pas une question de technologie ou de budget, c'est une **impossibilité mathématique**.
> C'est aussi pourquoi votre ordinateur affiche parfois *“Installation de la mise à jour… Ne pas éteindre”* pendant ce qui semble être une éternité. Votre ordinateur n'est peut être pas planté mais il ne peut pas non plus vous *prouver* que l'installation va aboutir. 😊
