---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Examen
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Pile (empty, peek, pop, push), File (add, empty, peek, poll), Liste (add, addAll, contains, empty, get, remove, set, size), indices à partir de 0"
liens: ["[[Réussir l'examen d'AGC]]", "[[Parcours en largeur]]", "[[Parcours en profondeur]]"]
tags: [agc, concept, hors-cours, revision, piege-qcm]
---
Dans les devoirs et à l'examen, un algorithme ne peut utiliser **que** ces trois objets (syntaxe inspirée de Java), en plus des tableaux et des matrices.

| Objet | Fonctions |
| --- | --- |
| `Pile<type>` | `boolean empty()` pile vide · `type peek()` lit le sommet sans dépiler · `type pop()` dépile · `push(type)` empile |
| `File<type>` | `add(type)` ajoute à la fin · `boolean empty()` file vide · `type peek()` lit le premier sans le retirer · `type poll()` lit et retire le premier |
| `Liste<type>` | `add(type)` ajoute à la fin · `addAll(List)` concatène · `boolean contains(type)` · `boolean empty()` · `type get(int)` lit sans supprimer · `type remove(index)` · `set(index, type)` · `int size()` |

- Pour les listes, **les indices commencent à 0**.
- Une **file** sert au [[Parcours en largeur]] (premier entré, premier sorti), une **pile** au [[Parcours en profondeur]] (dernier entré, premier sorti).
- Pas de file de priorité, de tri ou d'ensemble « tout prêt » : si l'algorithme en a besoin, il faut l'écrire avec ces objets.
