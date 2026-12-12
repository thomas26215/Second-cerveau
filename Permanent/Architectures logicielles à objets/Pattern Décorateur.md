---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Structure
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Ajouter dynamiquement des responsabilités à un objet par empilement ; le décorateur garde l'interface et contient un seul composant ; alternative à l'héritage"
liens: ["[[Choisir le bon design pattern]]", "[[Confusions fréquentes entre design patterns]]", "[[Privilégier la composition à l'héritage]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : structure.

**Intention** : **attacher dynamiquement** des responsabilités supplémentaires à un objet. Il ne s'agit pas de choisir un comportement parmi plusieurs (c'est Stratégie) mais d'**ajouter** au comportement initial. Alternative à l'héritage : les assemblages se font à l'exécution.

**Participants**
- `ComposantAbstrait` : interface commune aux composants concrets et aux décorateurs.
- `ComposantConcret` : l'objet qui reçoit les nouvelles responsabilités.
- `Decorateur` : classe abstraite qui implémente `ComposantAbstrait` et **possède une référence vers un composant**.
- `DecorateurConcretA`, `DecorateurConcretB` : ajoutent chacun une responsabilité, puis délèguent au composant décoré.

**Quand l'utiliser** : des assemblages de responsabilités **inconnus à la création des classes** ; l'héritage multiplierait les classes (une par combinaison).

**Indices dans un énoncé** : options ou ajouts **cumulables** (garnitures, bordures, chiffrement + compression), « en quantités quelconques », chaque ajout modifie le prix.

**Exemple** : une boisson au café agrémentée de lait, de caramel et de chantilly ; `new Chantilly(new Lait(new Cafe()))`, et `prix()` additionne en cascade.
