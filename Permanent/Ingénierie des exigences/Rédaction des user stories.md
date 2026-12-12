---
type: concept
matiere: Ingénierie des exigences
theme: Agile
chapitre: 3
cours: "[[Chapitre 3 - Développement des exigences]]"
resume: "Une user story contient une description, des critères d'acceptation et des tests qui documentent les détails ; format En tant que… je veux… afin de… ; l'affiner et écrire ses tests d'acceptation en même temps (BDD)"
liens: ["[[User story]]", "[[Critères d'acceptation]]", "[[Bonnes pratiques des user stories]]", "[[INVEST]]"]
tags: [idex, concept]
---
Les user stories gèrent les exigences **client / utilisateur** et décrivent les fonctionnalités utiles à l'utilisateur.

🎯 **Une user story contient**
- une **description écrite** de la story ;
- les **critères d'acceptation** de son implémentation ;
- les **tests** qui contiennent et documentent les détails.

**Format** : « En tant que [rôle utilisateur], je veux [le souhait] afin de [la raison] ».

**Exemple** : « En tant qu'utilisateur d'un PC, je veux une calculatrice avec des fonctionnalités basiques sur mon PC afin de pouvoir réaliser facilement des opérations mathématiques basiques. »

En **BDD** (*Behavior-Driven Development*), la story s'articule avec des **règles métier** et les **tests d'acceptation** associés (syntaxe Gherkin : Étant donné / Quand / Alors).

**Bonne pratique** : affiner la story, **détailler les critères d'acceptation** et **définir les tests d'acceptation en même temps**.
