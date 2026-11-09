---
type: concept
matiere: Évaluation de programmes
theme: Langages formels
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Type 2 : automates à pile, syntaxe des langages de programmation"
liens: ["[[Hiérarchie de Chomsky]]", "[[Langage régulier]]", "[[Langage contextuel]]"]
tags: [evalprog, concept, definition]
---
Reconnus par des **automates à pile** (AP). Ce sont les langages qui décrivent la **syntaxe** des langages de programmation modernes.

> [!example] Exemple
> - *$\{a^n b^n \mid n \ge 0\}$ : la pile sert à compter les $a$, puis à les débiter en lisant les $b$.*
> - *La syntaxe de Python, C, Java : les analyseurs syntaxiques (parsers) des compilateurs exploitent les grammaires hors-contexte.*
> - *Les expressions arithmétiques bien parenthésées : $(1 + (2 \times 3))$.*
>
> *$\{a^n b^n c^n \mid n \ge 0\}$ **n'est pas** algébrique : une seule pile ne suffit pas à vérifier deux compteurs simultanément.*
