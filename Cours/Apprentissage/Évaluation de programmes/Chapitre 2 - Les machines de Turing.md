---
type: cours
matiere: Évaluation de programmes
chapitre: 2
titre: "Les machines de Turing"
moc: "[[MOC Évaluation de programmes]]"
tags: [evalprog, cours]
---
> [!info] Un peu d'histoire
> Nous sommes en 1936. Alan Turing a 24 ans. Il est étudiant à Cambridge et il s'attaque à l'un des problèmes les plus profonds des mathématiques : le *Entscheidungsproblem* (problème de décision) posé par David Hilbert en 1928.
> Hilbert croyait qu'on pourrait construire une procédure mécanique capable de déterminer la vérité de n'importe quel énoncé mathématique. Turing va prouver que c'est **impossible**. Pour cela, il invente un modèle de calcul d'une simplicité désarmante : un ruban infini, une tête de lecture, et quelques règles.
> Fait remarquable : la même année, indépendamment, l'Américain Emil **Post** invente un modèle quasi identique (les “systèmes de Post”). Et Alonzo **Church** propose une approche entièrement différente (le $\lambda$-calcul) qui aboutit aux mêmes conclusions. Trois chemins indépendants vers la même vérité : c'est en soi un argument puissant en faveur de la thèse de Church-Turing.
> Turing n'a jamais construit sa machine. C'est une expérience de pensée, un outil mathématique. Mais c'est grâce à elle qu'on a pu définir précisément ce qui est calculable et ce qui ne l'est pas. Et accessoirement, cette idée a mené à l'invention des vrais ordinateurs quelques années plus tard.
> (Et si vous vous demandez : oui, c'est le même Turing qui a cassé le code Enigma pendant la Seconde Guerre mondiale.)

> [!important] À retenir
> **Objectifs du chapitre :**
> - Comprendre le modèle formel de la **machine de Turing**.
> - Maîtriser les notions de **langage reconnu** et de **langage décidé**.
> - Découvrir les variantes : machines à plusieurs rubans, non déterministes.
> - Comprendre la **thèse de Church-Turing** et la **machine universelle**.

## 2.1 Le vocabulaire de base

Avant de plonger dans les machines de Turing, il faut poser quelques définitions.

![[Alphabet]]

![[Mot sur un alphabet]]

![[Langage formel]]

## 2.2 Présentation intuitive

Imaginez le dispositif le plus simple possible pour faire du calcul :

![[Composants d'une machine de Turing]]

## 2.3 Définition formelle

![[Machine de Turing]]

![[Fonction de transition]]

**Exemple 2.2**

![[Machine des mots de longueur paire]]

*Mais que fait cette machine ? Patience, on va le découvrir en regardant comment elle calcule.*

## 2.4 Configurations et calculs

### 2.4.1 Configuration

Pour décrire précisément ce que fait une machine de Turing à un instant donné, on utilise la notion de **configuration**.

![[Configuration d'une machine de Turing]]

### 2.4.2 Étape de calcul

![[Étape de calcul]]

### 2.4.3 Exemple de calcul complet

Reprenons la machine de l'exemple 2.2.

![[Calcul sur la machine des mots de longueur paire]]

## 2.5 Mots et langages reconnus

Quand une machine de Turing calcule sur un mot, trois choses peuvent se produire :

![[Langage reconnu]]

## 2.6 Langages et fonctions décidables

![[Langage décidable]]

### 2.6.1 Fonctions décidables

On peut aussi utiliser les machines de Turing pour *calculer des fonctions*, pas seulement pour répondre oui/non.

![[Fonction décidable]]

![[Machine qui ajoute 1 à un nombre binaire]]

## 2.7 Variations sur la machine de Turing

On peut se demander : “Et si on ajoutait un deuxième ruban ? Ou plusieurs têtes de lecture ? La machine serait-elle plus puissante ?”

Réponse surprenante : **non**.

### 2.7.1 Machine à plusieurs rubans

![[Machine à plusieurs rubans]]

### 2.7.2 Machine non déterministe

![[Machine non déterministe]]

> [!tip] À vous de jouer !
> Cette différence entre déterministe et non déterministe va devenir *cruciale* quand on parlera de [[P vs NP|$\mathcal{P}$ vs $\mathcal{NP}$]]. Retenez bien cette distinction !

### 2.7.3 La thèse de Church-Turing

Et c'est là que ça devient vraiment impressionnant.

![[Thèse de Church-Turing]]

## 2.8 Machines de Turing comme énumérateurs

Jusqu'ici, on a vu les machines de Turing comme des “décideurs” (qui répondent oui/non) ou des “calculateurs” (qui calculent une fonction). Mais il existe un troisième rôle, tout aussi important.

![[Énumérateur]]

![[Langage récursivement énumérable]]

On verra au chapitre suivant que le [[Problème de l'arrêt|problème de l'arrêt]] est semi-décidable mais *pas* décidable.

## 2.9 La machine de Turing universelle

Jusqu'ici, chaque machine de Turing était conçue pour une tâche spécifique : reconnaître des mots de longueur paire, vérifier si un nombre est premier, trier une liste… Mais voici une nouvelle idée : peut-on construire une **seule** machine de Turing qui **simule toutes les autres** ?

> [!info] Un peu d'histoire
> C'est la question qu'Alan Turing pose dans son article fondateur de 1936. John von Neumann lira cet article dans les années 1940 et en tirera les principes de l'**architecture de Von Neumann**, qui structure encore tous les ordinateurs modernes : un processeur qui lit et exécute des instructions stockées en mémoire, traitées *comme des données*. Votre ordinateur, votre téléphone, les serveurs du cloud ;tous sont des réalisations de cette idée.

### 2.9.1 L'idée clé : un programme est une donnée

![[Un programme est une donnée]]

### 2.9.2 Définition formelle

![[Machine de Turing universelle]]

### 2.9.3 Importance conceptuelle

![[Importance de la machine universelle]]

## 2.10 La hiérarchie de Chomsky

![[Hiérarchie de Chomsky]]

### 2.10.1 Langages réguliers (Type 3)

![[Langage régulier]]

### 2.10.2 Langages algébriques / hors-contexte (Type 2)

![[Langage algébrique]]

### 2.10.3 Langages contextuels (Type 1)

![[Langage contextuel]]

### 2.10.4 Les machines de Turing

![[Langages reconnus par les machines de Turing]]

## 2.11 Récapitulatif

![[Quiz du chapitre 2]]

> [!abstract] Question de réflexion
> On a dit qu'une machine non déterministe peut être simulée par une machine déterministe, mais potentiellement avec un ralentissement exponentiel. Pensez-vous que ce ralentissement est *inévitable* ? Ou bien existe-t-il peut-être une simulation plus astucieuse qui ne ralentisse que polynomialement ? (Si vous trouvez la réponse à cette question, vous gagnerez un million de dollars.)

---

**La suite…** Nous avons maintenant un modèle de calcul universel. Mais que se passe-t-il quand on demande à une machine de Turing d'analyser une *autre* machine de Turing ? C'est là que les choses deviennent intéressantes : au chapitre suivant, nous découvrirons les **limites fondamentales du calcul** et le célèbre **[[Problème de l'arrêt|problème de l'arrêt]]**.
