---
type: concept
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Toute propriété non triviale du langage reconnu par une machine est indécidable"
liens: ["[[Problème de l'acceptation]]", "[[Réduction]]", "[[Langage reconnu]]", "[[Langage récursivement énumérable]]"]
tags: [evalprog, concept, theoreme, piege-qcm]
---
> [!important] À retenir
> **Théorème de Rice :** Toute propriété **non triviale** portant sur le langage reconnu par une machine de Turing est **indécidable**.
> Plus formellement : soit $P$ une propriété des langages récursivement énumérables (c'est-à-dire, un ensemble de langages RE). Si $P$ n'est pas triviale (c'est-à-dire, il existe au moins un langage RE qui a la propriété et au moins un qui ne l'a pas), alors le problème “étant donné une machine de Turing $M$, est-ce que $L(M)$ possède la propriété $P$ ?” est indécidable.

> [!note] Pause café
> En langage courant, le théorème de Rice dit : **on ne peut rien décider d'intéressant sur le comportement d'un programme**.
> Voici quelques questions auxquelles aucun algorithme ne peut répondre pour tous les programmes :
> - “Ce programme accepte-t-il au moins un mot ?” (indécidable)
> - “Ce programme accepte-t-il tous les mots ?” (indécidable)
> - “Ce programme reconnaît-il un langage fini ?” (indécidable)
> - “Ce programme est-il équivalent à ce programme ?” (indécidable)
>
> **Attention :** le théorème porte sur le *langage reconnu* (le comportement entrée/sortie), pas sur le code source. Des propriétés “syntaxiques” comme “le programme a-t-il 42 lignes ?” ou “le programme contient-il une boucle `while` ?” sont parfaitement décidables il suffit de lire le code !

**Idée de la preuve :** On réduit le [[Problème de l'acceptation|problème de l'acceptation]] au problème de décision de $P$. Si on pouvait décider “$L(M)$ a la propriété $P$”, on pourrait construire une machine qui décide si une machine $M_0$ accepte un mot $\omega_0$ donné, en construisant une machine $M'$ dont le langage dépend de la réponse. C'est essentiellement une réduction astucieuse.

> [!note] Pause café
> **Rice, ChatGPT et la modération de code.** Peut-on écrire un programme qui détecte automatiquement si un programme génère du code malveillant ? Le théorème de Rice dit que non (en toute généralité). C'est exactement le défi auquel font face les systèmes de modération automatique de code dans des outils comme GitHub Copilot ou ChatGPT : ils utilisent des heuristiques et des analyses partielles, mais aucun d'entre eux ne peut *garantir* qu'un programme donné est inoffensif.
> De même, votre antivirus ne peut pas détecter *tous* les virus possibles : c'est une conséquence directe de Rice. Il fonctionne par signatures connues et heuristiques — pas par analyse sémantique exhaustive (qui est impossible).
