---
type: cours
matiere: Évaluation de programmes
chapitre: 4
titre: "Classes de complexité (Tous les algorithmes ne se valent pas)"
moc: "[[MOC Évaluation de programmes]]"
tags: [evalprog, cours]
---
> [!info] Un peu d'histoire
> Bon, résumons ce qu'on sait. Il existe des problèmes indécidables : fin de la discussion, aucun algorithme ne peut les résoudre. Mais parmi les problèmes décidables ; ceux qu'on *peut* résoudre ; il y a une question : **à quelle vitesse peut-on les résoudre ?**
> Cette question a été formalisée pour la première fois par Juris **Hartmanis** et Richard **Stearns** en **1965**, dans un article fondateur intitulé “On the Computational Complexity of Algorithms”. C'est cet article qui a donné son nom au domaine : la **complexité computationnelle**. La même année, Jack **Edmonds** introduit la notion de “bon algorithme” (temps polynomial) et Alan **Cobham** définit la classe $\mathcal{P}$. Ces travaux parallèles établissent le consensus que “polynomial = raisonnable”.

> [!important] À retenir
> **Objectifs du chapitre :**
> - Comprendre les notions de **complexité en temps** et **en espace**.
> - Maîtriser la notation $O(\cdot)$ et l'analyse asymptotique.
> - Découvrir les classes $\mathcal{P}$, $\mathcal{NP}$, PSPACE et EXPTIME.
> - Comprendre le **théorème de Savitch** et la hiérarchie des classes.

## 4.1 Pourquoi mesurer la complexité ?

![[Complexité en temps et en espace]]

## 4.2 Calculer la complexité

En pratique, on ne traduit pas chaque algorithme en machine de Turing pour compter ses étapes. On identifie des **opérations fondamentales** et on les compte.

![[Opération fondamentale]]

## 4.3 La notation grand-O

Les fonctions qui comptent le nombre d'opérations en fonction de la taille de l'entrée peuvent être très compliquées. On ne veut pas connaître le nombre *exact* d'opérations; on veut savoir comment ça *évolue* quand $n$ grandit.

![[Notation grand-O]]

On utilise aussi les notations $\Omega$ et $\Theta$ pour des comparaisons plus fines :

![[Notation Oméga]]

![[Pourquoi les constantes ne comptent pas]]

### 4.3.1 Règles de comptage

![[Règles de comptage]]

### 4.3.2 Comparaison d'algorithmes

![[Notation Thêta]]

![[Comparaison des tris par insertion et fusion]]

## 4.4 Complexité d'une machine de Turing

### 4.4.1 Compter les étapes et les cases

![[Complexité d'une machine de Turing]]

### 4.4.2 Et pour les machines non déterministes ?

![[Complexité d'une machine non déterministe]]

## 4.5 Les grandes classes de complexité

On peut maintenant classer les problèmes selon les ressources nécessaires pour les résoudre.

### 4.5.1 Les quatre familles

![[Classes DTime, DSpace, NTime et NSpace]]

### 4.5.2 La relation entre déterministe et non déterministe

Un résultat fondamental :

![[Relation entre déterministe et non déterministe]]

### 4.5.3 $\mathcal{P}$ et $\mathcal{NP}$

![[Classe P]]

![[Classe NP]]

![[Vérificateur et certificat]]

### 4.5.4 co-$\mathcal{NP}$

![[co-NP]]

### 4.5.5 Pour bien comprendre : un exemple avec le Sudoku

![[Sudoku et NP]]

### 4.5.6 La thèse de l'invariance

![[Thèse de l'invariance]]

## 4.6 La hiérarchie des vitesses

![[Hiérarchie des vitesses]]

### 4.6.1 Le théorème de hiérarchie temporelle

![[Théorème de hiérarchie temporelle]]

## 4.7 Le théorème de Savitch : espace déterministe vs non déterministe

![[Théorème de Savitch]]

### 4.7.1 Intuition : la technique de bissection

![[Technique de bissection]]

### 4.7.2 Conséquences et hiérarchie complète

![[Hiérarchie des classes de complexité]]

![[Problème QBF]]

## 4.8 Exercices

![[Exercices du chapitre 4]]

## 4.9 Résumé : la grande image

![[La grande image de la complexité]]

![[Quiz du chapitre 4]]

> [!abstract] Question de réflexion
> Existe-t-il des problèmes qui sont dans $\mathcal{NP}$ mais dont on a prouvé qu'ils ne sont *pas* dans $\mathcal{P}$ ? (Indice : la réponse est liée à la question P vs NP.) Et si on n'arrive pas à prouver que $\mathcal{P} \ne \mathcal{NP}$, qu'est-ce que cela signifierait ?

---

**La suite…** On a posé les classes de complexité et leur hiérarchie. Mais laquelle de ces inclusions est stricte ? La question $\mathcal{P} \stackrel{?}{=} \mathcal{NP}$ est la plus célèbre et elle vaut un million de dollars. C'est le sujet du chapitre final.
