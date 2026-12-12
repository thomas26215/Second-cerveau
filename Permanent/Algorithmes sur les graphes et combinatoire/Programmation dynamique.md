---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation dynamique
chapitre: 3
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Principe d'optimalité de Bellman : la solution optimale se calcule à partir des solutions optimales des sous-problèmes ; on mémorise les sous-solutions (approche ascendante)"
liens: ["[[Mémoïsation]]", "[[Concevoir un algorithme de programmation dynamique]]", "[[Algorithme de Bellman-Ford]]", "[[Glouton ou dynamique]]"]
tags: [agc, concept, hors-cours, revision]
---
La **programmation dynamique** réduit le temps de calcul d'une solution optimale quand :
- il existe un très grand nombre de solutions (combinatoire), qu'on ne peut pas toutes calculer ;
- on cherche une solution **optimale** (coût minimal ou maximal) ;
- la solution optimale se calcule à partir des **solutions optimales de sous-problèmes** : c'est le **principe d'optimalité de Bellman**, ou **sous-structure optimale**.

**Exemple** : le plus court chemin de $u$ à $v$ passe forcément par un voisin $w$ de $v$, donc

$$d(u, v) = \min_{w \in \Gamma(v)} \big( d(u, w) + d(w, v) \big)$$

Écrite telle quelle, cette formule donne une **récursion exponentielle**, car les mêmes sous-problèmes sont recalculés plusieurs fois (la distance de $A$ à $J$ sert à la fois pour aller en $K$ et en $G$). La programmation dynamique **mémorise** les sous-solutions dans un tableau ([[Mémoïsation]]) et les calcule de façon **ascendante**, des plus petits sous-problèmes vers le problème posé.

- **Indices** qu'une programmation dynamique est possible : une complexité naïve élevée et beaucoup de sous-solutions recalculées.
- **Prix à payer** : la mémoire. On gagne du temps en stockant les solutions intermédiaires, et c'est la taille du tableau qui peut devenir bloquante.
- Si les solutions optimales des sous-problèmes ne donnent pas la solution optimale du problème, la programmation dynamique **ne s'applique pas** : il faut le montrer avant tout.
