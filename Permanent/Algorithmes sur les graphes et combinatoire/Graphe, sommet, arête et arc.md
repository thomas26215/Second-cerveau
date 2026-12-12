---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "G(V, E) : sommets et arêtes (non orienté) ou arcs (orienté) ; p-graphe, boucle ; symétrique, antisymétrique ; sous-graphe et graphe partiel"
liens: ["[[Adjacence, incidence et successeurs]]", "[[Chemin, chaîne, cycle et circuit]]", "[[Caractérisation des graphes]]"]
tags: [agc, concept, definition, hors-cours, revision]
---
Un **graphe** $G(V, E)$ est formé d'un ensemble $V$ de **sommets** (les entités) et d'une famille $E$ d'**arêtes** (les relations entre entités). Le dessin avec des points et des liens s'appelle le **diagramme sagittal**.

- **Non orienté** : la relation n'a pas de sens (« $a$ est en contact avec $b$ »). On parle d'**arête**, notée $\{x, y\}$.
- **Orienté** : la relation a un sommet initial et un sommet terminal (« $a$ a appelé $b$ »). On parle d'**arc**, noté $(x, y)$ ; $(a, b)$ et $(b, a)$ sont deux arcs différents.
- **Boucle** : arête d'un sommet vers lui-même.
- **p-graphe** : au plus $p$ arêtes entre deux sommets. Dans la suite, « graphe » veut dire **1-graphe sans boucle**.
- **Graphe symétrique** (orienté) : pour tout arc $(x, y)$, l'arc $(y, x)$ existe aussi. Il peut se dessiner comme un graphe non orienté.
- **Graphe antisymétrique** (orienté) : aucun arc n'a son inverse. Un graphe orienté sans circuit (DAG) est antisymétrique.
- **Sous-graphe engendré par $V'$** : on garde les sommets de $V' \subseteq V$ et **toutes** les arêtes de $G$ entre eux.
- **Graphe partiel** : on garde **tous** les sommets ($V' = V$) et seulement une partie des arêtes ($E' \subseteq E$).
- **Sous-graphe partiel** : un sous-graphe dont on a retiré des arêtes.
