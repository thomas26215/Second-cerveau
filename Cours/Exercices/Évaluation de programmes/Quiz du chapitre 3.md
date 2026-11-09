---
type: exercice
matiere: Évaluation de programmes
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Bilan sur l'arrêt, l'acceptation et les réductions"
liens: ["[[Problème de l'arrêt]]", "[[Problème de l'acceptation]]", "[[Réduction]]"]
tags: [evalprog, exercice, quiz]
---
> [!question] Quiz rapide Bilan du chapitre
> 1. Le problème de l'arrêt est :
>     - a) Décidable
>     - b) Indécidable
>     - c) Semi-décidable mais pas décidable
> 2. Si on pouvait décider le problème de l'arrêt, on pourrait aussi décider :
>     - a) Le problème de l'acceptation
>     - b) Tous les problèmes
>     - c) Aucun autre problème
> 3. La technique de réduction consiste à :
>     - a) Rendre un problème plus petit
>     - b) Montrer qu'un problème est au moins aussi difficile qu'un autre problème connu
>     - c) Transformer une machine non déterministe en déterministe

> [!success]- Réponse
> 1. **c)** Le problème de l'arrêt est semi-décidable (on peut simuler la machine et dire “oui” si elle s'arrête) mais pas décidable (on ne peut pas dire “non” de manière fiable quand elle ne s'arrête pas).
> 2. **a)** On a montré par réduction que le problème de l'acceptation se réduit au problème de l'arrêt. Mais pas *tous* les problèmes !
> 3. **b)** On montre que si le nouveau problème était décidable, alors un problème connu comme indécidable le serait aussi.
