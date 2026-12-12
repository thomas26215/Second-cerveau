---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Modifier la structure interne sans changer le comportement observable ; par petits pas, avec des tests, séparément des évolutions ; catalogue des refactorings courants"
liens: ["[[Code smell]]", "[[Des code smells vers les patterns]]"]
tags: [alo, concept, hors-cours, revision, definition]
---
Le **refactoring** (refactorisation, remaniement) est la **modification de la structure interne** d'un code **sans changer son comportement observable**. Le but est la lisibilité et l'évolutivité, **pas** d'ajouter une fonctionnalité ni de corriger un bug.

**Règles**
- **Par petits pas** : le code compile et fonctionne après chaque transformation.
- **Avec des tests** automatisés, qui garantissent que le comportement est inchangé avant et après.
- **Séparément des évolutions** : jamais mêlé à un ajout de fonctionnalité.

| Refactoring | Description |
| --- | --- |
| Extraire méthode | isoler un fragment dans une méthode au nom explicite |
| Renommer | un nom qui exprime l'intention |
| Extraire classe | déplacer un groupe cohérent d'attributs et de méthodes dans une nouvelle classe |
| Déplacer méthode | vers la classe qui possède les données utilisées |
| Introduire un objet paramètre | regrouper des paramètres qui vont toujours ensemble |
| Remplacer le conditionnel par du polymorphisme | un switch sur un type devient une méthode redéfinie par sous-classe |
| Remplacer un nombre magique par une constante | `static final` nommée |
| Encapsuler un attribut | le rendre privé et contrôler son accès |
| Remplacer l'héritage par une délégation | un héritage inadapté devient une composition |

**Exemple type** : une `Commande` avec des attributs publics, un `calculerTotal()` de trois blocs commentés, un `if/else` sur `typeClient` (String), des lignes en `double[]` et les nombres 0.1, 0.2, 5.9, 50, 1.2. Après refactoring : `LigneCommande`, une interface `PolitiqueRemise` (une **Stratégie**), des constantes `TAUX_TVA`, `FRAIS_DE_PORT`, `SEUIL_PORT_GRATUIT`, et des méthodes courtes `sousTotal()`, `fraisDePort()`.
