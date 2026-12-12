---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Comportement
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Ajouter des opérations à une structure d'objets stable sans modifier ses classes : un visiteur par traitement, une méthode visiter par type, les objets n'ont qu'accepter(visiteur)"
liens: ["[[Pattern Composite]]", "[[Choisir le bon design pattern]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : comportement.

**Intention** : **séparer un algorithme de la structure de données** qu'il parcourt. Ajouter un traitement = écrire une nouvelle classe visiteur, **sans modifier** les classes visitées.

**Deux hiérarchies**
- les **objets visités** (les données) : chacun n'a qu'une méthode `accepter(Visiteur v)` qui appelle `v.visiterObjetDeTypeA(this)` ;
- les **visiteurs** (les traitements) : une méthode `visiter...` **par type d'objet** traité.

**Atouts** : les classes visitées ne changent plus ; un visiteur peut avoir un **état** (le niveau d'indentation pour afficher un arbre). Compagnon idéal du **Composite**.

**Limite** : ajouter un **nouveau type** d'objet visité oblige à modifier tous les visiteurs. Il convient donc à une structure **stable** avec des traitements qui varient.

**Indices dans un énoncé** : des traitements différents à appliquer à une structure d'objets stable (rapports, exports, calculs).
