---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Aucun client ne doit dépendre de méthodes qu'il n'utilise pas : plusieurs petites interfaces plutôt qu'une grosse ; violation : Robot qui implémente manger() et dormir()"
liens: ["[[Principes SOLID]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
**I de SOLID — Interface Segregation Principle (ISP)** : aucun client ne devrait être forcé de dépendre de **méthodes qu'il n'utilise pas**. Mieux vaut **plusieurs petites interfaces spécifiques** qu'une seule interface générale.

**Pourquoi** : une interface trop large crée des couplages inutiles et oblige des classes à implémenter des méthodes qui n'ont pas de sens pour elles.

**Violation** : `interface Travailleur { travailler(); manger(); dormir(); }` implémentée par `Robot`, obligé d'écrire deux méthodes vides.

**Correction** : `interface Travailleur { travailler(); }` et `interface EtreVivant { manger(); dormir(); }`. `Humain` implémente les deux, `Robot` seulement `Travailleur`.
