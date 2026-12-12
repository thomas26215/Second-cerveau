---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Création
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Créer des familles d'objets liés sans connaître leurs classes concrètes ; garantit la cohérence d'une famille (thème clair ou sombre)"
liens: ["[[Pattern Fabrique]]", "[[Confusions fréquentes entre design patterns]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : création (Abstract Factory).

**Intention** : fournir une interface pour créer des **familles d'objets liés**, sans spécifier leurs classes concrètes. Là où la Fabrique crée **un** produit, la Fabrique abstraite en crée **plusieurs** qui doivent rester **cohérents** entre eux.

**Participants**
- `FabriqueAbstraite` : une méthode de création par produit de la famille.
- `FabriqueConcrete` : une par famille (thème clair, thème sombre).
- `ProduitAbstrait` (A, B) et `ProduitConcret` de chaque famille.
- `Client` : n'utilise que les interfaces de la fabrique et des produits.

**Atout** : le choix de la famille est fait **une seule fois** (en choisissant la fabrique) et l'application reste cohérente. Ajouter une **famille** est facile.

**Limite** : ajouter un **nouveau type de produit** oblige à modifier l'interface de la fabrique et toutes ses implémentations. Adapté quand les familles varient mais que la liste des produits est stable.

**Indices dans un énoncé** : un choix global entre plusieurs gammes, modes ou familles cohérentes (thème, plateforme, fournisseur, univers médiéval ou futuriste) à ne pas mélanger.
