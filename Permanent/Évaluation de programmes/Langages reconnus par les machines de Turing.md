---
type: concept
matiere: Évaluation de programmes
theme: Langages formels
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Sommet de la hiérarchie : RE, dont les décidables R"
liens: ["[[Hiérarchie de Chomsky]]", "[[Langage récursivement énumérable]]", "[[Langage décidable]]", "[[Classes R, RE et co-RE]]"]
tags: [evalprog, concept]
---
Les **machines de Turing** (sans restriction) reconnaissent la classe la plus grande : les langages **récursivement énumérables** (RE). Elles sont au sommet de la hiérarchie.

> [!important] À retenir
> À l'intérieur des langages RE, on distingue encore :
> - Les langages **décidables** (R) : la machine s'arrête toujours et donne la bonne réponse. C'est le sous-ensemble des problèmes que les algorithmes peuvent vraiment *résoudre*.
> - Les langages **semi-décidables** (RE \ R) : la machine accepte les mots du langage mais peut boucler sur les autres (voir [[Langage récursivement énumérable]]).

> [!note] Pause café
> Imaginez des poupées russes.
> En pratique :
> - Les `regex` de votre éditeur → Type 3 (réguliers).
> - La syntaxe de Python ou de C → Type 2 (hors-contexte).
> - Les algorithmes que vous écrivez → Type 0 (décidables).
> - Ce qu'aucun algorithme ne peut décider → au-delà du sommet.
