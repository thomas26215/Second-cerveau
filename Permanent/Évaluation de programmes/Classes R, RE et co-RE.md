---
type: concept
matiere: Évaluation de programmes
theme: Décidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "R = RE ∩ co-RE, avec la classe des problèmes classiques"
liens: ["[[Langage décidable]]", "[[Langage semi-décidable]]", "[[Problème de l'acceptation]]", "[[Problème de l'arrêt]]", "[[co-NP]]", "[[Chapitre 2 - Les machines de Turing]]", "[[Chapitre 4 - Classes de complexité]]"]
tags: [evalprog, concept, definition, formule]
---
> [!important] À retenir
> - **R** (langages **récursifs**, ou décidables) : il existe une machine de Turing qui s'arrête sur toutes les entrées et donne toujours la bonne réponse.
> - **RE** (récursivement énumérables, semi-décidables) : il existe une machine de Turing qui accepte les mots du langage, mais peut boucler sur les mots qui n'en font pas partie.
> - **co-RE** : les langages dont le **complémentaire** est dans RE. Autrement dit, $L \in$ co-RE s'il existe une machine qui s'arrête et rejette les mots *hors de $L$*, mais peut boucler sur les mots *dans $L$*.
>
> **Théorème fondamental :**
>
> $$\mathbf{R} = \text{RE} \cap \text{co-RE}$$
>
> Un langage est **décidable** si et seulement si lui-même *et* son complémentaire sont tous les deux semi-décidables.

| Langage | Classe | Description |
| --- | --- | --- |
| [[Problème de l'acceptation|Problème de l'acceptation]] $L_{\mathsf{acc}}$ | RE \ R | $\{\langle M, \omega \rangle \mid M \text{ accepte } \omega\}$ |
| $\overline{L_{\mathsf{acc}}}$ | co-RE \ R | $\{\langle M, \omega \rangle \mid M \text{ rejette ou boucle}\}$ |
| [[Problème de l'arrêt|Problème de l'arrêt]] $L_{\mathsf{HALT}}$ | RE \ R | $\{\langle M, \omega \rangle \mid M \text{ s'arrête sur } \omega\}$ |
| $\overline{L_{\mathsf{HALT}}}$ | co-RE \ R | $\{\langle M, \omega \rangle \mid M \text{ boucle sur } \omega\}$ |
| $\{a^n b^n \mid n \ge 0\}$ | R | Langage algébrique, décidable |

> [!tip] À vous de jouer !
> L'ensemble de *tous* les langages est **bien plus grand** que RE $\cup$ co-RE. Il existe des langages qui ne sont ni dans RE ni dans co-RE. Par un argument de comptage (il y a une infinité non dénombrable de langages sur $\{0, 1\}^*$, mais seulement une infinité dénombrable de machines de Turing), la *quasi-totalité* des langages est totalement hors de portée de toute machine de Turing.
