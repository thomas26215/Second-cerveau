---
type: cours
matiere: Évaluation de programmes
chapitre: 3
titre: "Décidabilité et indécidabilité"
moc: "[[MOC Évaluation de programmes]]"
tags: [evalprog, cours]
---
> [!important] À retenir
> **Objectifs du chapitre :**
> - Comprendre la différence entre **décidable** et **semi-décidable**.
> - Découvrir des problèmes **indécidables** : l'acceptation, l'arrêt.
> - Maîtriser les techniques de **réduction** pour prouver l'indécidabilité.
> - Comprendre le **théorème de Rice** et ses conséquences pratiques.

## 3.1 Rappel : la thèse de Church-Turing

Avant de plonger dans l'indécidabilité, rappelons le pont entre “algorithme” et “machine de Turing”.

![[Indécidabilité et machine de Turing]]

## 3.2 Langages et problèmes décidables

Rappelons la définition :

![[Problème décidable par machine de Turing]]

### 3.2.1 Propriétés de fermeture des langages décidables

Les langages décidables ont de belles propriétés. Ce sont de “bons élèves” qui se comportent bien.

#### Le complémentaire d'un langage décidable est décidable.

![[Complémentaire d'un langage décidable]]

#### L'intersection et l'union de deux langages décidables sont décidables.

![[Intersection et union de langages décidables]]

## 3.3 Problèmes indécidables

Passons aux choses qui fâchent. Il existe des problèmes que **aucune** machine de Turing ne peut décider. Aucun algorithme, aucun programme, quelle que soit sa complexité.

![[Problème indécidable]]

### 3.3.1 Codage des machines de Turing

![[Codage des machines de Turing]]

### 3.3.2 Le langage diagonal $L_d$

On va maintenant construire un langage qui est **prouvablement** indécidable; grâce à la **diagonalisation** inspirée de la preuve de Cantor sur les infinis.

#### Construction.

![[Langage diagonal]]

![[Preuve de l'indécidabilité du langage diagonal]]

## 3.4 Réductions

On a maintenant un premier problème indécidable ($L_d$). Comment montrer que d'autres problèmes sont indécidables ? On utilise la technique de la **réduction**.

![[Réduction]]

### 3.4.1 Le problème de l'acceptation (problème universel)

![[Problème de l'acceptation]]

### 3.4.2 Le problème de l'arrêt

![[Problème de l'arrêt]]

![[Conjecture de Collatz]]

#### Preuve directe par auto-référence (diagonalisation)

![[Preuve directe de l'indécidabilité de l'arrêt]]

## 3.5 Semi-décidabilité

Entre décidable et complètement indécidable, il existe une zone intermédiaire.

![[Langage semi-décidable]]

### 3.5.1 La classe co-RE et la hiérarchie R / RE / co-RE

On peut maintenant dresser une **carte complète** des classes de langages autour de la décidabilité.

![[Classes R, RE et co-RE]]

## 3.6 Le théorème de Rice

Après avoir prouvé l'indécidabilité du problème de l'arrêt et de l'acceptation au cas par cas, on peut se demander : y a-t-il un résultat plus général ?

La réponse est oui, et c'est le **théorème de Rice** (1953).

![[Théorème de Rice]]

## 3.7 Bilan

Récapitulons ce que nous savons maintenant :

![[Décidable, semi-décidable, indécidable]]

![[Quiz du chapitre 3]]

> [!abstract] Question de réflexion
> Le problème de l'arrêt est indécidable dans le cas *général* (pour n'importe quel programme et n'importe quelle entrée). Mais en pratique, pour des programmes spécifiques et bien structurés, on peut souvent prouver qu'ils s'arrêtent. Les outils de vérification formelle font exactement cela. Est-ce une contradiction avec le théorème ? Pourquoi ?

## 3.8 Exercices

![[Exercices du chapitre 3]]

---

**La suite…** On sait maintenant que certains problèmes sont indécidables. Mais parmi les problèmes décidables, sont-ils tous **aussi faciles** les uns que les autres ? Spoiler : absolument pas. Au chapitre suivant, nous allons mesurer la **difficulté** des problèmes décidables et découvrir les classes de complexité.
