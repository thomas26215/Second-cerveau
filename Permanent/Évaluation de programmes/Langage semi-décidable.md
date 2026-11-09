---
type: concept
matiere: Évaluation de programmes
theme: Décidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "La machine dit oui de manière fiable mais peut boucler sur les autres mots"
liens: ["[[Langage récursivement énumérable]]", "[[Langage décidable]]", "[[Problème de l'arrêt]]", "[[Classes R, RE et co-RE]]", "[[Chapitre 2 - Les machines de Turing]]"]
tags: [evalprog, concept, definition, theoreme]
---
> [!important] À retenir
> Un langage $L$ est **semi-décidable** (ou **récursivement énumérable**, noté **RE**) s'il existe une machine de Turing $M$ telle que :
> - Pour tout $\omega \in L$ : $M$ **s'arrête et accepte** $\omega$.
> - Pour tout $\omega \notin L$ : $M$ **ne s'arrête pas** ou **rejette** $\omega$.
>
> Autrement dit, la machine peut dire “oui” de manière fiable, mais elle peut **boucler indéfiniment** sur les mots qui ne sont pas dans $L$. Elle ne sait pas dire “non” de manière fiable.
> **Théorème :** Un langage $L$ est **décidable** si et seulement si $L$ *et* $\overline{L}$ (son complémentaire) sont tous les deux semi-décidables.

**Idée de la preuve** : si on a une machine $M_1$ qui s'arrête quand $\omega \in L$ et une machine $M_2$ qui s'arrête quand $\omega \notin L$, on les fait tourner “en parallèle” (en alternant une étape de chaque). L'une des deux finira forcément par s'arrêter (car $\omega$ est soit dans $L$, soit dans $\overline{L}$). On a alors une machine qui s'arrête toujours et qui décide $L$.

> [!example] Exemple
> *Le **[[Problème de l'arrêt|problème de l'arrêt]]** est **semi-décidable** : on peut simuler la machine $M$ sur $\omega$ pas à pas. Si $M$ s'arrête, on répond “oui”. Mais si $M$ ne s'arrête pas, notre simulation ne s'arrête pas non plus, on ne saura jamais dire “non”.*
> *En revanche, son complémentaire (“$M$ ne s'arrête **pas** sur $\omega$”) n'est **pas** semi-décidable. Si c'était le cas, le problème de l'arrêt serait décidable (par le théorème ci-dessus), ce qui est une contradiction.*
