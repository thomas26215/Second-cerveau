---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Complémentaire, inverse, couplage, union et intersection, complet Kn (n(n−1)/2 arêtes), clique, coupe, biparti (pas de cycle impair), Kp,q, planaire (K3,3 ne l'est pas)"
liens: ["[[Graphe, sommet, arête et arc]]", "[[Coloration gloutonne d'un graphe]]", "[[Calculer les composantes connexes]]"]
tags: [agc, concept, definition, hors-cours, revision, piege-qcm]
---
- **Graphe complémentaire** $\bar G$ : mêmes sommets ; $u$ et $v$ y sont adjacents si et seulement s'ils **ne le sont pas** dans $G$.
- **Graphe inverse** $G^{-1}$ (orienté) : mêmes sommets, tous les arcs **retournés** : $(u, v) \in \tilde E \iff (v, u) \in E$.
- **Couplage** : ensemble d'arêtes sans extrémité commune.
- **Union** $G \cup H$ et **intersection** $G \cap H$ : union (intersection) des sommets et des arêtes.
- **Graphe complet** $K_n$ : chaque paire de sommets est reliée. Il a $\frac{n(n-1)}{2}$ arêtes, des degrés $n - 1$ et un diamètre 1.
- **Clique** : sous-graphe complet d'un graphe.
- **Coupe** : partition des sommets en deux classes $V_1$ et $V_2$ ; on appelle aussi coupe l'ensemble des arêtes qui ont une extrémité dans chaque classe.
- **Graphe biparti** : il existe une coupe $(V_1, V_2)$ telle que **toute** arête va de $V_1$ à $V_2$. Un graphe non orienté est biparti **si et seulement s'il n'a pas de cycle de longueur impaire**. Pour le prouver, on donne la coupe et on vérifie chaque arête.
- **Biparti complet** $K_{p,q}$ : chaque sommet de $V_1$ est relié à chaque sommet de $V_2$ ; $p + q$ sommets, $p \times q$ arêtes.
- **Graphe planaire** : on peut le dessiner sans croisement d'arêtes. $K_{2,2}$ l'est, $K_{3,3}$ ne l'est pas.
