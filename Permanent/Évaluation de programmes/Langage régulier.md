---
type: concept
matiere: Évaluation de programmes
theme: Langages formels
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Type 3 : expressions régulières et automates finis, sans mémoire auxiliaire"
liens: ["[[Hiérarchie de Chomsky]]", "[[Langage algébrique]]"]
tags: [evalprog, concept, definition]
---
Les langages les plus simples. Décrits par des **expressions régulières** (`regex`) et reconnus par des **automates finis** (AF), avec un ensemble fini d'états et **sans mémoire auxiliaire**.

> [!example] Exemple
> - *Les mots contenant un nombre pair de `a`.*
> - *Les identifiants Python : `[a-zA-Z_][a-zA-Z0-9_]*`.*
> - *...*
>
> *Le langage $\{a^n b^n \mid n \ge 0\}$ (autant de $a$ que de $b$) **n'est pas** régulier : un automate fini n'a pas de mémoire pour “compter” jusqu'à $n$.*
