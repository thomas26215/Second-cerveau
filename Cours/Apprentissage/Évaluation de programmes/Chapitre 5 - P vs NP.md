---
type: cours
matiere: Évaluation de programmes
chapitre: 5
titre: "P vs NP"
moc: "[[MOC Évaluation de programmes]]"
tags: [evalprog, cours]
---
> [!info] Un peu d'histoire
> L'an 2000. Le millénaire change. L'Institut Clay de mathématiques publie une liste de sept problèmes mathématiques, les “Problèmes du Millénaire”, et offre **un million de dollars** pour la résolution de chacun.
> Depuis, un seul a été résolu : la conjecture de Poincaré, par le mathématicien russe Grigori Perelman en 2003 (qui a *refusé* le prix, parce que les mathématiciens sont des gens spéciaux :-) ).
> Parmi les six restants, l'un est au cœur de l'informatique : **P vs NP**. Et c'est le sujet de ce chapitre.
> La question peut se formuler simplement :
>
> *Si on peut vérifier rapidement qu'une solution est correcte, peut-on aussi la **trouver** rapidement ?*
>
> Simple à énoncer. Impossible (pour l'instant) à résoudre.

> [!important] À retenir
> **Objectifs du chapitre :**
> - Comprendre la notion de **$\mathcal{NP}$-complétude** et sa signification.
> - Connaître le **théorème de Cook-Levin** et les réductions polynomiales.
> - Découvrir les principaux problèmes $\mathcal{NP}$-complets.
> - Savoir quelles **stratégies pratiques** adopter face à un problème $\mathcal{NP}$-complet.

## 5.1 Retour sur $\mathcal{P}$ et $\mathcal{NP}$

Rappelons les définitions.

![[P vs NP]]

### 5.1.1 Pourquoi c'est important

![[Enjeux de P vs NP]]

## 5.2 Les problèmes $\mathcal{NP}$-complets

Parmi tous les problèmes $\mathcal{NP}$, certains sont plus intéressants que d'autres : les problèmes **$\mathcal{NP}$-complets**. Ce sont les problèmes les **plus difficiles** de $\mathcal{NP}$.

### 5.2.1 Transformations polynomiales (réductions)

![[Réduction polynomiale]]

### 5.2.2 Définition formelle de $\mathcal{NP}$-complet

![[Problème NP-complet]]

### 5.2.3 $\mathcal{NP}$-difficile vs $\mathcal{NP}$-complet

![[Problème NP-difficile]]

## 5.3 SAT, Le premier problème $\mathcal{NP}$-complet

### 5.3.1 Rappels de logique

![[Calcul propositionnel]]

### 5.3.2 Forme normale conjonctive

![[Forme normale conjonctive]]

### 5.3.3 Le problème SAT

![[Problème SAT]]

### 5.3.4 Le théorème de Cook-Levin (1971)

![[Théorème de Cook-Levin]]

### 5.3.5 3-SAT : la variante canonique

En pratique, pour les réductions, on utilise souvent une variante restreinte de SAT :

![[3-SAT]]

### 5.3.6 Pourquoi SAT est dans $\mathcal{NP}$

![[Pourquoi SAT est dans NP]]

## 5.4 La galaxie des problèmes $\mathcal{NP}$-complets

Depuis le théorème de Cook-Levin, des **milliers** de problèmes ont été identifiés comme $\mathcal{NP}$-complets. En voici quelques-uns parmi les plus célèbres :

### 5.4.1 Le problème du voyageur de commerce

![[Problème du voyageur de commerce]]

### 5.4.2 Le problème du sac à dos

![[Problème du sac à dos]]

### 5.4.3 La coloration de graphe

![[Coloration de graphe]]

### 5.4.4 Le problème de la clique

![[Problème de la clique]]

### 5.4.5 Comment prouver qu'un problème est $\mathcal{NP}$-complet

![[Prouver qu'un problème est NP-complet]]

### 5.4.6 Exemple complet de réduction : Clique $\le_p$ Ensemble Indépendant

![[Problème de l'ensemble indépendant]]

## 5.5 Les stratégies face à la $\mathcal{NP}$-complétude

![[Stratégies face à la NP-complétude]]

## 5.6 Au-delà de $\mathcal{NP}$ : un aperçu

![[Classes au-delà de NP]]

### 5.6.1 Problèmes $\mathcal{NP}$-intermédiaires : le théorème de Ladner

![[Théorème de Ladner]]

### 5.6.2 La hiérarchie polynomiale

On peut aller encore plus loin dans la stratification de $\mathcal{NP}$.

![[Hiérarchie polynomiale]]

## 5.7 L'état de la question : où en est-on ?

![[État de la question P vs NP]]

## 5.8 Quiz final

![[Quiz final]]

## 5.9 Exercices

![[Exercices du chapitre 5]]

## 5.10 Conclusion du cours

Nous avons parcouru un long chemin ensemble. Récapitulons :

1. **[[Chapitre 1 - Introduction à l'évaluation de programmes|Chapitre 1]] — Introduction.** Problèmes, algorithmes, et la question fondamentale : tous les problèmes ont-ils un algorithme ?
2. **[[Chapitre 2 - Les machines de Turing|Chapitre 2]] — Machines de Turing.** Le modèle de calcul universel aussi puissant que n'importe quel ordinateur.
3. **[[Chapitre 3 - Décidabilité et indécidabilité|Chapitre 3]] — Décidabilité et indécidabilité.** La preuve qu'il existe des problèmes qu'aucun algorithme ne peut résoudre. Le problème de l'arrêt. Les réductions.
4. **[[Chapitre 4 - Classes de complexité|Chapitre 4]] — Classes de complexité.** Parmi les problèmes décidables, certains sont “faciles” ($\mathcal{P}$) et d'autres semblent “difficiles” ($\mathcal{NP}$).
5. **Chapitre 5 — P vs NP.** La question à un million de dollars. Les problèmes $\mathcal{NP}$-complets. SAT. Les stratégies pratiques.

> [!abstract] Question de réflexion
> Voici une dernière question ouverte, pour la route :
> On a vu que le non-déterminisme permet de “deviner” la bonne solution. Les ordinateurs quantiques, avec la superposition d'états, permettent d'explorer plusieurs chemins “en parallèle”. Est-ce que les ordinateurs quantiques pourraient résoudre les problèmes $\mathcal{NP}$-complets en temps polynomial ?
> (Spoiler : probablement pas. Mais c'est un sujet de recherche actif, et la réponse définitive n'est pas encore connue.)

> [!note] Pause café
> Félicitations ! Vous êtes arrivé au bout de ce cours. Vous savez maintenant des choses que la grande majorité des gens ignorent :
> - Qu'il existe des limites *fondamentales* à ce que les ordinateurs peuvent faire.
> - Que ces limites ne sont pas technologiques mais *mathématiques.*
> - Qu'il existe une question ouverte qui vaut un million de dollars et que personne au monde n'a réussi à résoudre depuis plus de 50 ans.
>
> Si vous avez compris tout ça, vous pouvez vous considérer comme un(e) informaticien(ne) théorique en herbe. Et si un jour vous résolvez P vs NP… n'oubliez pas de citer ce cours dans votre publication. 😊
