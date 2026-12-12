---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Cinq principes de Robert C. Martin pour un faible couplage et une forte cohésion : S, O, L, I, D en une phrase chacun"
liens: ["[[Principe de responsabilité unique]]", "[[Principe ouvert-fermé]]", "[[Principe de substitution de Liskov]]", "[[Principe de ségrégation des interfaces]]", "[[Principe d'inversion des dépendances]]"]
tags: [alo, concept, hors-cours, revision]
---
Tous les principes de conception visent un **faible couplage** (les classes dépendent peu les unes des autres) et une **forte cohésion** (chaque classe regroupe des éléments qui ont un lien fort). Un tel code est plus facile à comprendre, tester, réutiliser et faire évoluer.

**SOLID** regroupe cinq principes popularisés par Robert C. Martin au début des années 2000 :

| Principe | En une phrase |
| --- | --- |
| **S** — Responsabilité unique | Une classe = une responsabilité (une seule raison de changer) |
| **O** — Ouvert/fermé | Étendre plutôt que modifier |
| **L** — Substitution de Liskov | Les sous-classes doivent être substituables à leurs parents |
| **I** — Ségrégation des interfaces | Plusieurs petites interfaces plutôt qu'une grosse |
| **D** — Inversion des dépendances | Dépendre des abstractions, pas des implémentations |

Ce sont des **guides**, pas des lois : ils ont un coût (plus de classes, plus d'indirections) et s'appliquent quand l'extension et la réutilisation comptent.
