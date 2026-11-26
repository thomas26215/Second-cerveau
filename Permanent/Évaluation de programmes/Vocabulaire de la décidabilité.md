---
type: concept
matiere: Évaluation de programmes
theme: Décidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Décidable, semi-décidable, co-RE, complémentaire, Ld, Lacc, L_HALT, réduction, propriété sémantique, syntaxique, non triviale"
liens: ["[[Classes R, RE et co-RE]]", "[[Langage diagonal]]", "[[Problème de l'acceptation]]", "[[Problème de l'arrêt]]", "[[Réduction]]", "[[Théorème de Rice]]", "[[Langage reconnu]]", "[[Codage des machines de Turing]]"]
tags: [evalprog, concept, hors-cours, revision, definition]
---
Une machine de Turing $M$, lancée sur un mot $\omega$, peut faire trois choses : accepter, rejeter ou boucler (ne jamais s'arrêter). $L(M)$ est le langage de $M$, c'est-à-dire l'ensemble des mots qu'elle accepte ([[Langage reconnu]]). $\langle M \rangle$ désigne le code de la machine $M$, écrit comme un mot ([[Codage des machines de Turing]]).

| Notion | Définition | En clair |
| --- | --- | --- |
| [[Langage décidable\|Décidable]] (classe R) | Il existe une machine qui s'arrête toujours et répond oui ou non correctement | On a un vrai algorithme |
| [[Langage semi-décidable\|Semi-décidable]] (classe RE) | Il existe une machine qui accepte exactement les mots du langage. Sur les autres mots, elle peut boucler | On sait dire « oui », mais pas toujours « non » |
| co-RE | Les langages dont le complémentaire est dans RE | On sait dire « non », mais pas toujours « oui » |
| Complémentaire d'un langage $L$ | Tous les mots qui ne sont pas dans $L$ (noté $\overline{L}$) | La réponse inverse |
| [[Langage diagonal\|$L_d$ (langage diagonal)]] | Les codes $\langle M_i \rangle$ des machines qui n'acceptent pas leur propre code | La machine dit « non » sur elle-même |
| [[Problème de l'acceptation\|$L_{acc}$]] | Les couples $\langle M, \omega \rangle$ où $M$ accepte $\omega$ | Problème de l'acceptation |
| [[Problème de l'arrêt\|$L_{HALT}$]] | Les couples $\langle M, \omega \rangle$ où $M$ s'arrête sur $\omega$ | Problème de l'arrêt |
| [[Réduction]] $A \leq_m B$ | Une fonction $f$ calculable, définie partout, telle que : $x \in A \Leftrightarrow f(x) \in B$ | On transforme une question de $A$ en une question de $B$ qui a la même réponse. $B$ est au moins aussi dur que $A$ |
| Propriété sémantique | Une propriété du langage $L(M)$, c'est-à-dire de ce que fait la machine | « $L(M)$ est vide », « $L(M)$ est fini » |
| Propriété syntaxique | Une propriété du code de la machine | « $M$ a 101 états » |
| Propriété non triviale | Au moins un langage RE l'a, et au moins un langage RE ne l'a pas | Elle n'est ni toujours vraie, ni toujours fausse |
