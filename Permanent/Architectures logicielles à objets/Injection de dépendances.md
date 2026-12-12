---
type: concept
matiere: Architectures logicielles à objets
theme: Architecture
chapitre: 6
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Recevoir ses dépendances de l'extérieur au lieu de faire new ; par constructeur (recommandée : objet complet, dépendances final), par mutateur, par interface ; point de composition"
liens: ["[[Principe d'inversion des dépendances]]", "[[Architecture en couches]]"]
tags: [alo, concept, definition, hors-cours, revision, piege-qcm]
---
Le principe d'inversion des dépendances demande de dépendre d'abstractions, mais il faut bien créer les implémentations quelque part. L'**injection de dépendances** consiste à ce qu'une classe **reçoive ses dépendances de l'extérieur** au lieu de les créer elle-même avec `new`.

**Trois formes**
- **par constructeur** : les dépendances sont passées au constructeur. **Forme recommandée** : l'objet est **complet et utilisable dès sa création**, ses dépendances peuvent être **`final`**, et on ne peut pas oublier d'en fournir une ;
- **par mutateur** (setter) : pour une dépendance **optionnelle** ou **modifiable à l'exécution** ;
- **par interface** : la classe implémente une interface qui permet d'injecter la dépendance (plus rare).

L'assemblage est regroupé en un seul endroit, souvent `main`, appelé **point de composition** :

```java
ClientRepository repository = new ClientRepositoryMemoire();
ServiceFidelite service = new ServiceFidelite(repository);
FideliteController controller = new FideliteController(service);
```

Dans les grandes applications, un **conteneur d'injection** (Spring, Jakarta CDI, Guice) crée et relie les objets à partir d'annotations ou de configuration.

**Question type** : un service métier fait `new` de son objet d'accès aux données. Problèmes : couplage à une implémentation concrète, impossible de changer de technologie ou de tester sans base. Remède : une interface définie côté métier, implémentée par la classe d'accès aux données, injectée par le constructeur (le D de SOLID).
