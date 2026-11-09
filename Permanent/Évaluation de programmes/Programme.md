---
type: concept
matiere: Évaluation de programmes
theme: Problèmes et algorithmes
chapitre: 1
cours: "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"
resume: "Traduction d'un algorithme dans un langage de programmation"
liens: ["[[Algorithme]]", "[[Un programme est une donnée]]", "[[Chapitre 2 - Les machines de Turing]]"]
tags: [evalprog, concept, definition]
---
Un **programme**, c'est la traduction d'un [[Algorithme|algorithme]] dans un langage de programmation. C'est le passage de la théorie à la pratique.

> [!example] Exemple
> *Voici un programme en C pour le [[Problème informatique|problème 3]] :*
>
> ```c
> #include <stdio.h>
> int main(){
>   int n, r;
>   printf("Entrez votre nombre : ");
>   scanf("%d", &n);
>   r = n % 10;
>   if (r == 0){
>     printf("%d est divisible par 10.\n", n);
>   } else {
>     printf("%d n'est pas divisible par 10.\n", n);
>   }
>   return 0;
> }
> ```
