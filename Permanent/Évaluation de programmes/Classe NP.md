---
type: concept
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Problèmes résolubles en temps polynomial par une machine non déterministe"
liens: ["[[Classe P]]", "[[Vérificateur et certificat]]", "[[Machine non déterministe]]", "[[Sudoku et NP]]", "[[P vs NP]]", "[[co-NP]]", "[[Frontière entre P et NP]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]", "[[Chapitre 2 - Les machines de Turing]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, definition, formule]
---
> [!important] À retenir
> - $\mathcal{NP} = \bigcup_{c \in \mathbb{R}^+} \text{NTime}(n^c)$
>
>   Les problèmes de classe $\mathcal{NP}$ sont ceux résolubles en temps **polynomial** par une machine **non déterministe**.

> [!note] Pause café
> Voici une façon plus intuitive de comprendre $\mathcal{NP}$ :
> Un problème est dans $\mathcal{NP}$ si, quand quelqu'un vous donne une “solution candidate”, vous pouvez **vérifier** rapidement (en temps polynomial) si c'est vraiment une solution. Résoudre un Sudoku est difficile (vous devez chercher). Mais **vérifier** qu'une grille remplie est correcte, c'est facile : il suffit de vérifier chaque ligne, colonne et carré. Pas besoin de génie, juste de méthode.
> $\mathcal{P}$ = facile à **trouver** la solution.
> $\mathcal{NP}$ = facile à **vérifier** une solution.
