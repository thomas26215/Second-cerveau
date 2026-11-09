---
type: concept
matiere: Évaluation de programmes
theme: Décidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Il est décidable : on inverse la réponse de la machine"
liens: ["[[Langage décidable]]", "[[Machine des mots de longueur paire]]", "[[Intersection et union de langages décidables]]", "[[Classes R, RE et co-RE]]"]
tags: [evalprog, concept, methode]
---
Si on sait dire “oui” ou “non” pour chaque mot d'un langage $L$, alors on sait aussi dire “non” ou “oui” , il suffit d'inverser la réponse !

**Idée de la preuve** : Soit $M$ la machine qui décide $L$. On construit $M'$ qui fait exactement la même chose que $M$, sauf qu'à la fin :

- Là où $M$ accepte, $M'$ rejette.
- Là où $M$ rejette, $M'$ accepte.

Concrètement : on ajoute un nouvel état $q_n$ (pour “non”), et partout où $M$ s'arrêtait dans un état non final, $M'$ va dans $q_n$ qui est son seul état final. Les anciens états finaux de $M$ ne sont plus finaux dans $M'$.

> [!example] Exemple
> *Reprenons [[Machine des mots de longueur paire|notre machine]] qui reconnaît les mots de longueur paire sur $\{1\}$ :*
>
> | $\delta$ | $1$ | $B$ |
> | --- | --- | --- |
> | $q_0$ | $(q_i, 1, D)$ | $(q_f, B, G)$ |
> | $q_i$ | $(q_p, 1, D)$ | |
> | $q_p$ | $(q_i, 1, D)$ | $(q_f, B, G)$ |
>
> *La machine $M'$ qui reconnaît les mots de longueur **impaire** :*
>
> | $\delta'$ | $1$ | $B$ |
> | --- | --- | --- |
> | $q_0$ | $(q_i, 1, D)$ | |
> | $q_i$ | $(q_p, 1, D)$ | $(q_n, B, G)$ |
> | $q_p$ | $(q_i, 1, D)$ | |
>
> *L'état final est maintenant $q_n$ (au lieu de $q_f$). On a ajouté une transition pour $q_i$ lisant $B$ : au lieu de rester bloqué, la machine va dans l'état final $q_n$.*
