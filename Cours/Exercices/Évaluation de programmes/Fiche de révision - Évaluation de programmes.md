---
type: fiche
matiere: Évaluation de programmes
titre: "L'essentiel d'Évaluation de programmes pour l'examen"
moc: "[[MOC Évaluation de programmes]]"
examen: 2027-01-27
resume: "Définitions de base, calcul de complexité (O, sommes, boucles), récursivité et Master Theorem, machines de Turing, P, NP et NP-complétude, décidabilité et réductions, dans l'ordre de rentabilité"
liens: ["[[Pièges de l'examen d'Évaluation de programmes]]", "[[MOC Évaluation de programmes]]", "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]", "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]", "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"]
tags: [evalprog, fiche, revision]
---
> [!summary] L'essentiel
> Les points les plus sûrs sont **mécaniques** : les définitions (problème, instance, algorithme, décidable, traitable), le **calcul de complexité** (notation O, boucles imbriquées, sommes usuelles), la **récursivité** (écrire la récurrence, Master Theorem ou déroulage) et la **machine de Turing** (septuplet, transitions, calcul sur un mot). Viennent ensuite **P, NP** (certificat, vérification polynomiale) et la **NP-complétude** (dans NP + réduction depuis un NP-complet connu). La **décidabilité** (réductions, Rice, diagonalisation) passe en dernier : elle rapporte moins pour plus d'efforts. Les sections sont classées dans cet ordre.

## Pièges à revoir en premier

![[Pièges de l'examen d'Évaluation de programmes]]

## 1. Définitions de base

![[Problème informatique]]

![[Instance d'un problème]]

![[Problème de décision]]

![[Algorithme]]

![[Problème décidable et indécidable]]

![[Problème traitable et non traitable]]

![[Carte de l'informatique théorique]]

## 2. Calculer une complexité

![[Complexité en temps et en espace]]

![[Opération fondamentale]]

![[Notation grand-O]]

![[Notation Thêta]]

![[Règles de comptage]]

![[Hiérarchie des complexités]]

![[Règles de calcul sur les puissances et les logs]]

![[Règles de calcul sur la notation O]]

![[Sommes usuelles]]

![[Compter les opérations de boucles imbriquées]]

![[Prouver ou réfuter f = O(g)]]

![[Comparer deux ordres de grandeur]]

![[Calculer le gain d'un processeur plus rapide]]

![[Pièges des ordres de grandeur]]

## 3. Récursivité et Master Theorem

![[Récurrence de type diviser pour régner]]

![[Master Theorem]]

![[Récurrences classiques]]

![[Analyser un algorithme récursif]]

![[Complexité de la puissance, de Hanoï et de Fibonacci]]

![[Pièges de la récursivité]]

## 4. Machines de Turing

![[Composants d'une machine de Turing]]

![[Machine de Turing]]

![[Fonction de transition]]

![[Configuration d'une machine de Turing]]

![[Langage reconnu]]

![[Langage décidable]]

![[Machine des mots de longueur paire]]

![[Calcul sur la machine des mots de longueur paire]]

![[Machine qui ajoute 1 à un nombre binaire]]

![[Complexité d'une machine de Turing]]

![[Machine non déterministe]]

![[Thèse de Church-Turing]]

## 5. P et NP

![[Vocabulaire de P et NP]]

![[Classe P]]

![[Classe NP]]

![[Vérificateur et certificat]]

![[Frontière entre P et NP]]

![[Relations entre P, NP et les problèmes NP-complets]]

![[Montrer qu'un problème est dans NP]]

![[Certificats de l'ensemble stable, de la clique, de SAT et de la 3-coloration]]

![[Hiérarchie des classes de complexité]]

## 6. NP-complétude

![[Réduction polynomiale]]

![[Conséquences d'une réduction polynomiale]]

![[Problème NP-complet]]

![[Problème NP-difficile]]

![[Problème SAT]]

![[Théorème de Cook-Levin]]

![[Problèmes de graphes classiques]]

![[Construire une réduction polynomiale]]

![[Prouver qu'un problème est NP-complet en 5 étapes]]

![[Réduction de la clique à l'ensemble stable]]

![[Réduction de l'ensemble stable à la couverture de sommets]]

![[Frontière entre 2 et 3]]

![[Complexité pseudo-polynomiale]]

![[Quatre stratégies face à un problème NP-difficile]]

![[Pièges de P et NP]]

![[Pièges des problèmes NP-complets]]

## 7. Décidabilité (en dernier)

![[Décidable, semi-décidable, indécidable]]

![[Classes R, RE et co-RE]]

![[Problème de l'arrêt]]

![[Réduction]]

![[Conséquences d'une réduction many-one]]

![[Contraposée dans une réduction]]

![[Théorème de Rice en bref]]

![[Appliquer le théorème de Rice]]

![[Pièges de la décidabilité]]

## S'entraîner

| Support | Contenu |
| --- | --- |
| [[Quiz du chapitre 1]] · [[Quiz du chapitre 2]] · [[Quiz du chapitre 3]] · [[Quiz du chapitre 4]] · [[Quiz final]] | questions de cours |
| [[Exercices du chapitre 3]] · [[Exercices du chapitre 4]] · [[Exercices du chapitre 5]] | exercices du cours |
| [[Fiche 6 - Algorithmes et complexité (TD 4)\|Fiche 6 (TD 4)]] | ordres de grandeur, boucles |
| [[Fiche 1 - Récursivité et Master Theorem (TD 5)\|Fiche 1 (TD 5)]] | récurrences, Master Theorem |
| [[Fiche 3 - P, NP et NP-complétude (TD 7)\|Fiche 3 (TD 7)]] · [[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)\|Fiche 4 (TD 8)]] | P, NP, réductions |
| [[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)\|Fiche 2 (TD 6)]] | décidabilité |
| `EvalProg - td1_2026.pdf` à `td8_2026.pdf` | sujets de TD avec corrigés à la fin |
