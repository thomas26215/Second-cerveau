---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Incidente, adjacente, consécutif ; successeur et prédécesseur ; Γ(x) ensemble des voisins ou successeurs"
liens: ["[[Graphe, sommet, arête et arc]]", "[[Bordure et parcours d'un graphe]]"]
tags: [agc, concept, definition, hors-cours, revision]
---
- **Incidence** : une arête (ou un arc) est **incidente** à un sommet si ce sommet est une de ses extrémités.
- **Arêtes adjacentes** : deux arêtes qui ont au moins une extrémité commune.
- **Arcs consécutifs** : $(y, z)$ est consécutif à $(x, y)$, le terminal du premier est l'initial du second. Cette relation n'est **pas symétrique**.
- **Sommets adjacents** (voisins) : reliés par au moins une arête. Dans un graphe orienté, $x$ est adjacent à $y$ s'il existe l'arc $(x, y)$ : la relation n'est pas symétrique.
- **Successeur / prédécesseur** (graphes orientés seulement) : pour l'arc $(x, y)$, $y$ est le successeur de $x$ et $x$ le prédécesseur de $y$. On préfère ces mots à « adjacent » dans un graphe orienté pour éviter toute confusion.
- **$\Gamma(x)$** : l'ensemble des voisins de $x$ (non orienté) ou de ses successeurs (orienté). Pour un ensemble $A$ de sommets :

$$\Gamma(A) = \bigcup_{x \in A} \Gamma(x)$$
