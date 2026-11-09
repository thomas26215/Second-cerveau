---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "SAT avec exactement 3 littéraux par clause ; NP-complet"
liens: ["[[Problème SAT]]", "[[Forme normale conjonctive]]", "[[Réduction polynomiale]]", "[[Prouver qu'un problème est NP-complet]]", "[[Problème de la clique]]", "[[Coloration de graphe]]"]
tags: [evalprog, concept, definition, theoreme]
---
> [!important] À retenir
> **3-SAT** est la restriction de [[Problème SAT|SAT]] aux formules en [[Forme normale conjonctive|FNC]] dont chaque clause contient **exactement 3 littéraux**.
> Exemple : $(p \lor \neg q \lor r) \land (\neg p \lor q \lor \neg r) \land (p \lor q \lor r)$ est une instance de 3-SAT.

> [!important] À retenir
> **Théorème :** 3-SAT est [[Problème NP-complet|$\mathcal{NP}$-complet]].
> **Idée de la preuve :** on montre que SAT $\le_p$ 3-SAT. Toute clause de plus de 3 littéraux peut être “cassée” en plusieurs clauses de 3 littéraux en introduisant des variables auxiliaires, de manière à préserver la satisfaisabilité. La construction est polynomiale.

> [!tip] À vous de jouer !
> Pourquoi 3-SAT est-il si important ? Parce que ses clauses ont une taille fixe (3 littéraux), ce qui rend les constructions de réductions beaucoup plus maniables. C'est le point de départ de la plupart des preuves de $\mathcal{NP}$-complétude : on réduit 3-SAT (et non SAT directement) au problème cible. C'est par exemple le cas pour les réductions vers [[Problème de la clique|Clique]], [[Coloration de graphe|3-Coloration]], ou [[Problème de l'ensemble indépendant|Ensemble Indépendant]].
