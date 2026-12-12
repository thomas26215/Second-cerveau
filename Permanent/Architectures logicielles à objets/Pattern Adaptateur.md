---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Structure
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Convertir l'interface d'une classe existante en celle attendue par le client, sans modifier ni l'un ni l'autre ; pour intégrer une bibliothèque externe ou du code ancien"
liens: ["[[Confusions fréquentes entre design patterns]]", "[[Pattern Façade]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : structure (Adapter).

**Intention** : **convertir l'interface** d'une classe existante en l'interface **attendue par le client**, pour que des classes aux interfaces incompatibles collaborent, **sans modifier** ni le client ni la classe existante. L'équivalent d'un adaptateur de prise électrique.

**Participants**
- `Cible` : interface attendue par le client.
- `Client` : travaille avec des objets conformes à `Cible`.
- `Adapte` : classe existante, à l'interface incompatible.
- `Adaptateur` : implémente `Cible` et **traduit** chaque appel en un ou plusieurs appels sur l'`Adapte`.

**Quand l'utiliser** : utiliser une classe existante dont l'interface ne convient pas ; isoler le code métier d'une bibliothèque externe pour pouvoir en changer ; faire cohabiter plusieurs bibliothèques tierces derrière une interface commune.

**Indices dans un énoncé** : intégrer une bibliothèque externe ou un système existant incompatible (une bibliothèque de géolocalisation en degrés-minutes-secondes alors que le code travaille en degrés décimaux).
