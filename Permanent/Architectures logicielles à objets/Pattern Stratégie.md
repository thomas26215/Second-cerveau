---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Comportement
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Rendre interchangeables les algorithmes d'une même famille : une interface Strategie, une classe par algorithme, le contexte délègue et peut changer de stratégie à l'exécution"
liens: ["[[Confusions fréquentes entre design patterns]]", "[[Principe ouvert-fermé]]", "[[Privilégier la composition à l'héritage]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : comportement.

**Intention** : définir une **famille d'algorithmes**, encapsuler chacun et les rendre **interchangeables**. Les algorithmes évoluent indépendamment des objets qui les utilisent, et on peut **changer d'algorithme à l'exécution**.

**Participants**
- `Strategie` : interface commune, avec `faireAction(...)`.
- `StrategieConcreteA`, `StrategieConcreteB` : une implémentation par algorithme.
- `Entite` (le contexte) : possède une référence vers une `Strategie`, lui transmet les données en arguments et **lui délègue** le travail.

**Quand l'utiliser** : de nombreuses classes similaires qui ne diffèrent que par un comportement ; une classe qui contient beaucoup d'algorithmes pour un même calcul ; un algorithme à choisir selon le contexte.

**Indices dans un énoncé** : plusieurs façons interchangeables de faire un même traitement, un mode de calcul, des tarifs exclusifs choisis à la vente, un itinéraire le plus rapide / le plus court / sans péage.

**Exemples** : les remises (`StrategieRemise`) ; les comportements de vol et de cancan des canards ; les tarifs d'un festival (`TarifBillet`).
