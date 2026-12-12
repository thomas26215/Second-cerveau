---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "d(u, v) longueur de la plus courte chaîne ; diamètre = plus grande distance ; degré = arêtes incidentes ; somme des degrés = 2|E|"
liens: ["[[Chemin, chaîne, cycle et circuit]]", "[[Parcours en largeur]]", "[[Cycles eulériens et postier chinois]]"]
tags: [agc, concept, formule, hors-cours, revision]
---
- **Distance** $d(u, v)$ : longueur de la plus courte chaîne (ou du plus court chemin) entre $u$ et $v$. Un [[Parcours en largeur]] la calcule.
- **Diamètre** $D(G)$ : la plus grande distance entre deux sommets, $D(G) = \max_{x, y} d(x, y)$.
- **Degré** $d_G(x)$ : nombre d'arêtes incidentes à $x$. Un sommet isolé a un degré nul.

$$\sum_{x \in V} d_G(x) = 2|E|$$

Chaque arête a deux extrémités et compte donc deux fois : **la somme des degrés est toujours paire**.
