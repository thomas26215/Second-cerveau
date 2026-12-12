---
type: concept
matiere: Architectures logicielles à objets
theme: UML
chapitre: 2
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Association, agrégation (losange vide), composition (losange plein), héritage (trait plein + triangle), réalisation (pointillé + triangle), dépendance (pointillé + flèche)"
liens: ["[[Multiplicités en UML]]", "[[Agrégation ou composition]]", "[[Classe d'association]]", "[[Représenter une classe en UML]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
| Relation | Notation | Signification | En Java |
| --- | --- | --- | --- |
| **Association** | trait plein (flèche ouverte si navigable) | A connaît B de façon durable | attribut de type B dans A |
| **Agrégation** | trait plein, **losange vide** côté tout | A est composé de B, B peut exister sans A | collection de B, B créé à l'extérieur |
| **Composition** | trait plein, **losange plein** côté tout | A est composé de B, B n'existe pas sans A | B créé et détruit par A |
| **Héritage** (généralisation) | trait plein, **triangle vide** vers la mère | B est un A | `class B extends A` |
| **Réalisation** | **pointillé**, triangle vide vers l'interface | B implémente le contrat A | `class B implements A` |
| **Dépendance** | pointillé, flèche ouverte | A utilise B ponctuellement | B en paramètre, variable locale, appel statique |

- **Association** : peut porter un **nom** (un verbe, avec un petit triangle pour le sens de lecture), des **rôles** à chaque bout (qui deviennent souvent le nom de l'attribut en Java), des **multiplicités** et une **navigabilité** (A → B : A connaît B, pas l'inverse).
- **Association réflexive** : relie une classe à elle-même (un employé encadre d'autres employés) ; les rôles sont alors indispensables.
- **Héritage et réalisation** : les attributs et méthodes hérités ne sont pas répétés dans la sous-classe, sauf une méthode abstraite qu'elle implémente.
- **Dépendance** : la relation la plus faible ; une modification de la classe utilisée peut obliger à modifier la classe dépendante.
