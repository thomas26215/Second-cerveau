---
type: cours
matiere: Évaluation de programmes
chapitre: 1
titre: "Introduction"
moc: "[[MOC Évaluation de programmes]]"
tags: [evalprog, cours]
---
> [!info] Un peu d'histoire
> Nous sommes dans les années 1930. Le monde est en crise, mais dans les couloirs des universités, des logiciens brillants se posent une question étrange : *qu'est-ce que calculer ?*
> Kurt Gödel, Alonzo Church et Alan Turing vont, chacun à leur manière, tenter d'y répondre. Leurs travaux vont littéralement **inventer** l'informatique théorique, cette science qui n'existe pas encore. Ces gens ont défini les limites fondamentales de ce que les ordinateurs peuvent faire alors qu'il n'existait pas encore d'ordinateur.

> [!important] À retenir
> **Objectifs du chapitre :**
> - Comprendre ce qu'est un **problème** en informatique.
> - Découvrir la notion d'**algorithme** et ses limites.
> - Apprendre que certains problèmes sont **indécidables**.
> - Avoir un premier aperçu de la **complexité** et de la question P vs NP.

## 1.1 Problème

Commençons par le commencement. Il faut définir les termes. En informatique, tout part d'un **problème**. Un problème au sens informatique, c'est quoi ?

![[Problème informatique]]

> [!tip] À vous de jouer !
> Regardez bien ces quatre problèmes. Lequel vous semble le plus “facile” ? Lequel vous semble le plus “difficile” ? Gardez votre réponse en tête => on y reviendra.

![[Instance d'un problème]]

### 1.1.1 Problèmes de décision et problèmes d'optimisation

Dans ce cours, nous nous intéresserons principalement aux **problèmes de décision** : des problèmes dont la réponse est **oui** ou **non**.

![[Problème de décision]]

> [!tip] À vous de jouer !
> Pourquoi se concentrer sur les problèmes de décision ? Parce que si on ne sait même pas répondre “oui” ou “non” à une question, on ne pourra certainement pas calculer une réponse complète. Les problèmes de décision sont le cas le plus simple et pourtant, comme on va le voir, même certains d'entre eux sont **impossibles** à résoudre !

## 1.2 Algorithme

Maintenant qu'on sait ce qu'est un problème, l'étape suivante consiste à essayer de le résoudre. Et pour ça, on a besoin d'un **algorithme**.

![[Algorithme]]

![[Programme]]

> [!question] Quiz rapide
> Parmi les instructions suivantes, laquelle n'est **pas** compatible avec la définition d'un algorithme ?
> - a) “Ajouter 3 grammes de sel.”
> - b) “Saler selon votre goût.”
> - c) “Diviser $n$ par 2.”
> - d) “Si le résultat est pair, écrire OUI.”

> [!success]- Réponse
> **b)** “Saler selon votre goût” est ambigu.

## 1.3 Existe-t-il un algorithme pour chaque problème ?

C'est LA question fondamentale de ce cours. Et la réponse va peut-être vous surprendre.

> [!tip] À vous de jouer !
> Avant de lire la suite, prenez 30 secondes pour y réfléchir. Selon vous, peut-on trouver un algorithme pour *n'importe quel* problème ?

La réponse est **non**.

Oui, il existe des problèmes pour lesquels **aucun** algorithme ne peut donner la réponse. Pas parce qu'on n'est pas assez malins pour le trouver, pas parce qu'on n'a pas assez de puissance de calcul, mais parce que **c'est mathématiquement impossible**. Aucun algorithme, aucun programme, aucun ordinateur aussi puissant soit-il ne pourra jamais résoudre ces problèmes.

### 1.3.1 Un exemple concret : le problème de pavage

![[Problème de pavage de Wang]]

### 1.3.2 Que signifie “aucun algorithme n'existe” ?

Soyons précis, car c'est un point subtil.

![[Inexistence d'un algorithme]]

### 1.3.3 Décidable, indécidable

![[Problème décidable et indécidable]]

> [!info] Un peu d'histoire
> Dans les années 1930, Alonzo Church avance une thèse fondamentale, appelée **[[Thèse de Church-Turing]]** :
> *Il existe un algorithme répondant à un problème donné si et seulement s'il existe une machine de Turing qui détermine la solution de ce problème.*
> Autrement dit, les machines de Turing qu'on va découvrir au chapitre suivant capturent *exactement* la notion intuitive d'algorithme. Rien de plus, rien de moins.

![[Calculabilité]]

C'est l'un des sujets principaux de ce cours.

## 1.4 Tous les algorithmes sont-ils utilisables ?

Admettons qu'on ait trouvé un algorithme pour notre problème. Victoire ? Pas si vite. Un algorithme qui met 490 millions d'années à s'exécuter, est-ce vraiment un algorithme “utile” ?

Prenons un exemple concret : le puzzle des singes.

![[Puzzle des singes]]

### 1.4.1 Problèmes traitables et non traitables

![[Problème traitable et non traitable]]

## 1.5 Complexité et algorithmique

![[Complexité d'un algorithme]]

Nous l'aborderons en détail dans les chapitres de ce cours.

![[Algorithmique]]

Nous n'en ferons pas le cœur de ce cours, mais nous en verrons quelques aperçus.

## 1.6 La grande carte de l'informatique théorique

Voici la “grande carte” que nous allons explorer dans ce cours :

![[Carte de l'informatique théorique]]

![[Frontière entre P et NP]]

Nous y reviendrons en détail.

![[Quiz du chapitre 1]]

> [!abstract] Question de réflexion
> Votre GPS utilise un algorithme pour calculer le plus court chemin entre deux points. Pensez-vous que ce problème est traitable ? Et si on changeait la question en “trouver le plus court chemin passant par *toutes* les villes d'un pays” ([[Problème du voyageur de commerce|problème du voyageur de commerce]]), est-ce toujours le cas ? Nous y reviendrons…

---

**La suite…** On a vu qu'un algorithme est une méthode mécanique et sans ambiguïté. Mais comment *formaliser* cette notion de manière rigoureuse ? C'est exactement ce que permet la **[[Machine de Turing|machine de Turing]]**, que nous allons découvrir au chapitre suivant.
