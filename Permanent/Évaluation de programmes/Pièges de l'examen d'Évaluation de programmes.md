---
type: concept
matiere: Évaluation de programmes
theme: Méthode
cours: "[[Fiche de révision - Évaluation de programmes]]"
resume: "Indécidable contre non traitable, problème contre instance, algorithme mécanique, NP n'est pas non polynomial, seuil k pour passer à la décision, exposant log_b a dans le Master Theorem, M(0) = 0"
liens: ["[[Problème traitable et non traitable]]", "[[Problème décidable et indécidable]]", "[[Instance d'un problème]]", "[[Problème de décision]]", "[[Algorithme]]", "[[Master Theorem]]", "[[Pièges de la récursivité]]", "[[Pièges de P et NP]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
**Définitions**

| Piège | Ce qu'il faut écrire |
| --- | --- |
| « Le puzzle des singes est indécidable » | Il est **décidable** (on peut tout essayer) mais **non traitable** (trop long). **Indécidable** = aucun algorithme n'existe ; **non traitable** = un algorithme existe, mais il est trop lent. |
| « On donne une réponse approchée à un problème indécidable » | L'approximation et les heuristiques servent aux problèmes **non traitables** (NP-difficiles), pas aux indécidables. |
| « Un problème, c'est ce qu'on peut transformer en algorithme » | Un **problème** = des **données** + une **question** sur ces données. |
| Confondre instance et problème de décision | Une **instance** = une **valeur concrète** pour chaque donnée. Un **problème de décision** = une question à réponse **oui ou non**. |
| « Un algorithme est une méthode sans ambiguïté » | Il manque **mécanique** : une méthode **sans ambiguïté et mécanique**. |
| « NP = non polynomial » | NP = **polynomial non déterministe** : une solution se **vérifie** en temps polynomial. P ⊆ NP. |
| Passer de l'optimisation à la décision en changeant la question | Garder le problème et **ajouter un seuil k** : « existe-t-il une solution de coût **au plus k** ? » |
| Pavage de Wang | Wang pensait le problème décidable ; **Berger (1966)** a prouvé qu'il est **indécidable**. |

**Calculs**

| Piège | Ce qu'il faut écrire |
| --- | --- |
| Mettre a en exposant : 4T(n/2) + n donnerait n⁴ | L'exposant est $\log_b a$ : $\log_2 4 = 2$, donc on compare n à n², et le résultat est **Θ(n²)**. |
| Répondre « plus petit » | La comparaison n'est qu'une étape : la réponse est une **complexité** (Θ(…)). |
| M(n) = M(n) + 1 | L'appel porte sur un problème **plus petit** : M(n) = M(n − 1) + 1 ou M(n/2) + 1. |
| M(0) = 1 parce que la fonction renvoie 1 | M compte les **opérations**, pas le résultat : au cas de base, **M(0) = 0** multiplication. |
| Master Theorem sur T(n) = T(n − 1) + … | Il ne s'applique qu'à **n/b** : pour n − 1, on **déroule**. |
| Calculer un log | $\log_b x$ = le **nombre de divisions par b** pour arriver à 1 : $\log_2 32 = 5$, $\log_3 27 = 3$, $\log_5 1 = 0$. |
