---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 1, 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Une sous-classe doit pouvoir remplacer sa mère sans altérer le programme ; tester « B est un A » et « remplacer A par B partout » ; violation : Carré hérite de Rectangle"
liens: ["[[Principes SOLID]]", "[[Encapsulation, héritage et polymorphisme]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
**L de SOLID — Liskov Substitution Principle (LSP)** : une classe dérivée doit pouvoir **se substituer à sa classe parente** sans altérer le bon fonctionnement du programme. Les sous-classes respectent le **contrat** de leurs parents. Il rejoint la « règle des 100 % » : 100 % de la définition de la mère s'applique à la fille.

**Test** pour un héritage de B vers A :
1. peut-on dire « B **est un** A » ?
2. peut-on **remplacer A par B dans toutes les situations** sans incohérence ?

**Violation classique** : `Carre extends Rectangle`. Un carré « est un » rectangle, mais `setLargeur(5)` sur un carré change aussi la hauteur. Le code `r.setLargeur(5); r.setHauteur(4);` attend une aire de 20 et obtient 16 avec un carré.

**Corrections** : une abstraction commune (`interface Forme { int aire(); }` implémentée séparément par `Rectangle` et `Carre`), ou une méthode `estCarre()` dans `Rectangle`.

**Autres violations** : `Pingouin extends Oiseau` alors que `Oiseau.voler()` est censée voler ; une sous-classe qui lève `UnsupportedOperationException` ou redéfinit une méthode héritée **pour ne rien faire** (smell **héritage refusé**, corrigé par **Remplacer l'héritage par une délégation**).
