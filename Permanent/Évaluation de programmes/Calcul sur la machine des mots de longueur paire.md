---
type: exemple
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Calculs sur 111 et 1111 : la machine reconnaît les longueurs paires"
liens: ["[[Machine des mots de longueur paire]]", "[[Étape de calcul]]", "[[Langage reconnu]]"]
tags: [evalprog, exemple]
---
La [[Machine des mots de longueur paire|machine des mots de longueur paire]] :

**Calcul sur le mot 111 (trois 1) :**

$$q_0\,111 \;\vdash\; 1\,q_i\,11 \;\vdash\; 11\,q_p\,1 \;\vdash\; 111\,q_i$$

La machine s'arrête ! Pourquoi ? Parce que $q_i$ lit $B$ (le blanc après les trois 1) et $\delta(q_i, B)$ n'est pas défini.

Résultat : la machine est dans l'état $q_i$, qui n'est **pas** un état final. Le mot 111 n'est donc **pas accepté**.

**Calcul sur le mot 1111 (quatre 1) :**

$$q_0\,1111 \;\vdash\; 1\,q_i\,111 \;\vdash\; 11\,q_p\,11 \;\vdash\; 111\,q_i\,1 \;\vdash\; 1111\,q_p \;\vdash\; 111\,q_f\,1$$

La machine s'arrête dans l'état $q_f$, qui **est** un état final. Le mot 1111 est donc **accepté**.

> [!tip] À vous de jouer !
> Voyez-vous le motif ? La machine alterne entre les états $q_i$ (impair) et $q_p$ (pair) à chaque 1 qu'elle lit. Quand elle arrive au bout du mot, si elle est en $q_p$ (pair), elle passe en $q_f$ et accepte. Sinon, elle se bloque.
> **Conclusion** : cette machine accepte les mots contenant un **nombre pair** de 1. Autrement dit, elle reconnaît le langage des mots de longueur paire sur $\{1\}$.

> [!question] Quiz rapide
> Modifiez cette machine pour accepter uniquement les mots de taille impaire.
