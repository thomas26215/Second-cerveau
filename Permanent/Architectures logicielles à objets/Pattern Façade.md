---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Structure
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Offrir une interface unique et simple à un sous-système complexe ; réduit le couplage, applique la loi de Déméter, délègue sans logique métier"
liens: ["[[Confusions fréquentes entre design patterns]]", "[[Pattern Adaptateur]]", "[[Architecture en couches]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : structure (Facade).

**Intention** : fournir une **interface unifiée et simplifiée** à un ensemble d'interfaces d'un sous-système, de plus haut niveau, pour le rendre plus facile à utiliser.

**Problème résolu** : sans façade, le client doit connaître beaucoup de classes du sous-système, l'**ordre** dans lequel les appeler et leurs dépendances. La façade concentre cette connaissance en un point.

**Participants**
- `Facade` : sait quelles classes du sous-système traitent chaque requête et **délègue** les appels.
- Classes du sous-système : font le travail ; elles ne connaissent pas la façade et restent utilisables directement.

**À retenir** : la façade **ne masque pas** le sous-système, elle offre un raccourci. Elle applique la **loi de Déméter** (moindre connaissance). Elle ne doit pas devenir une **God class** : elle délègue, sans logique métier complexe. Elle sert aussi de point d'entrée d'une couche.

**Indices dans un énoncé** : un point d'entrée unique et simple vers plusieurs services.
