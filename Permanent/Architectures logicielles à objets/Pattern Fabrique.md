---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Création
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Définir une interface de création et laisser les sous-classes décider de la classe concrète à instancier ; centralise les new et les if sur le type"
liens: ["[[Pattern Fabrique abstraite]]", "[[Confusions fréquentes entre design patterns]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : création (Factory Method, méthode de fabrication).

**Intention** : définir une interface pour créer un objet, mais **laisser les sous-classes décider de la classe concrète** à instancier. Le code utilisateur ne dépend que du **type abstrait**.

**Problème résolu** : écrire `new ClasseConcrete()` couple le code à cette classe ; si la classe varie selon le contexte, des `if / else` autour des `new` se répètent partout. La Fabrique regroupe cette décision en un seul point (« encapsuler ce qui varie »).

**Participants**
- `Produit` : interface des objets créés ; `ProduitConcret` : son implémentation.
- `Createur` : déclare la méthode abstraite `fabriquer()` qui retourne un `Produit`, et contient souvent du code métier qui utilise le produit.
- `CreateurConcret` : redéfinit `fabriquer()` pour retourner un `ProduitConcret`.

**Indices dans un énoncé** : la classe à instancier dépend du contexte ou d'une sous-classe ; des `new` de classes concrètes dispersés suivis de `if` sur le type.
