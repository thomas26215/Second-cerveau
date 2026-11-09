---
type: concept
matiere: Évaluation de programmes
theme: Machine de Turing
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Ruban, tête de lecture et écriture, états, table de transitions"
liens: ["[[Machine de Turing]]", "[[Fonction de transition]]", "[[Configuration d'une machine de Turing]]"]
tags: [evalprog, concept]
---
1. **Un ruban** : une bande de papier infinie (dans les deux sens), divisée en cases. Chaque case contient un symbole. C'est la *mémoire* de notre machine. La plupart des cases contiennent un symbole spécial $B$ (pour “Blanc” ou “vide”).
2. **Une tête de lecture/écriture** : elle est positionnée sur une case du ruban. Elle peut *lire* le symbole qui s'y trouve, *écrire* un nouveau symbole à la place, puis se *déplacer* d'une case vers la gauche ou la droite. C'est le *bus* entre le processeur et la mémoire.
3. **Un ensemble fini d'états** : c'est le “cerveau” de la machine. À chaque instant, la machine est dans un état donné. C'est le *processeur*.
4. **Une table de transitions** : c'est le “programme”. Elle dit à la machine : “Si tu es dans tel état et que tu lis tel symbole, alors écris tel symbole, déplace-toi dans telle direction, et passe dans tel état.”

![[Machine de Turing au cours d'un calcul.png]]

*Figure : Machine de Turing au cours d'un calcul.*
