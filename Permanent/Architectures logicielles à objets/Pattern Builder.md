---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Création
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Construire un objet complexe étape par étape ; utile quand le problème est le nombre de paramètres, les options ou l'ordre de construction"
liens: ["[[Confusions fréquentes entre design patterns]]", "[[Pattern Fabrique]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : création (aussi appelé **Monteur**).

**Intention** (GoF) : « dissocier la construction d'un objet complexe de sa représentation, afin que le même processus de construction puisse créer des représentations différentes ».

**Quand l'utiliser** : l'objet final est imposant et sa création complexe ; **beaucoup d'arguments** sont passés à la construction ; certains sont **optionnels** (un bateau n'a pas forcément de capitaine, mais toujours une taille) ou ont plusieurs variantes (taille en mètres ou en pieds).

**Variantes**
- **Builder fluent** (le plus courant) : des méthodes chaînées puis un `build()` final : `new Bateau.Builder().taille(12).capitaine(c).build()`.
- **Builder « officiel »** du GoF : un `Directeur` qui fixe l'ordre des étapes (`buildPartHull()`, `buildPartPropulsion()`…) et des builders concrets (`KayakBuilder`) qui les réalisent. Vite volumineux, à réserver aux constructions ordonnées complexes.

**Indices dans un énoncé** : création avec beaucoup de paramètres optionnels, construction progressive. Smell associé : un constructeur avec une longue liste de paramètres optionnels.
