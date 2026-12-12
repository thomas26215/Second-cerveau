---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Faire émerger un pattern quand le code en montre le besoin : switch sur un type → Stratégie, switch sur l'état → État, explosion de sous-classes → Décorateur…"
liens: ["[[Code smell]]", "[[Choisir le bon design pattern]]"]
tags: [alo, concept, hors-cours, revision]
---
Plutôt que de plaquer un pattern dès la conception, on le fait **émerger** quand le code en montre le besoin (Kerievsky, *Refactoring to Patterns*, 2004).

| Code smell observé | Pattern souvent adapté |
| --- | --- |
| switch sur un type pour choisir un algorithme | Stratégie |
| switch sur l'état de l'objet, répété dans chaque méthode | État |
| explosion de sous-classes pour combiner des options | Décorateur |
| client qui teste « est-ce un élément ou un groupe ? » | Composite |
| constructeur avec une longue liste de paramètres optionnels | Builder |
| `new` de classes concrètes dispersés, suivis de `if` sur le type | Fabrique |
| méthodes presque identiques dans plusieurs sous-classes | Patron de méthode |
| objet qui appelle directement tous ceux qui doivent réagir à ses changements | Observateur |

**Travers inverse** : un pattern sans besoin réel d'extension est lui-même un smell (généralisation spéculative).
