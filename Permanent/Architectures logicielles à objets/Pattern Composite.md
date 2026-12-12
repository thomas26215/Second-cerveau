---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Structure
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Traiter uniformément un objet simple et un assemblage d'objets (arborescence) : le composite implémente la même interface que ses composants et itère sur eux"
liens: ["[[Choisir le bon design pattern]]", "[[Confusions fréquentes entre design patterns]]", "[[Pattern Visiteur]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : structure.

**Intention** : composer des hiérarchies **composant / composé** et permettre au client de traiter **de la même façon** un objet individuel et un groupe d'objets, quelle que soit la profondeur d'imbrication.

**Participants**
- `Composant` : interface commune, avec `operation()`.
- `Feuille` : élément simple, implémente `operation()`.
- `Composite` : implémente aussi `Composant` et **contient une liste de `Composant`** ; son `operation()` **itère** sur ses composants et appelle leur `operation()`.

Le secret : composants et composés **partagent la même interface**.

**Indices dans un énoncé** : des éléments qui contiennent d'autres éléments du même type, une hiérarchie, un groupe qui se comporte comme un élément, des opérations **récursives** (durée totale, prix total, nombre de spectateurs).

**Exemples** : des formes graphiques groupées (un groupe se déplace comme une forme) ; un festival composé de soirées, elles-mêmes composées de concerts, avec `duree()` récursive ; une **macro** = une commande composée d'autres commandes (Commande + Composite).
