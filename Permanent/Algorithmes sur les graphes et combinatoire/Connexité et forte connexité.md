---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Connexe : une chaîne entre tout couple ; fortement connexe : un chemin entre tout couple (orienté) ; composantes = sous-graphes maximaux ; k-connexité"
liens: ["[[Calculer les composantes connexes]]", "[[Chemin, chaîne, cycle et circuit]]", "[[Arbre, forêt et arborescence]]"]
tags: [agc, concept, definition, hors-cours, revision, piege-qcm]
---
- **Graphe connexe** (non orienté) : il existe une **chaîne** entre toute paire de sommets. Un graphe orienté est connexe si le graphe non orienté associé l'est (on oublie le sens des arcs).
- **Composante connexe** : sous-graphe connexe **maximal**, qui n'est inclus strictement dans aucun autre sous-graphe connexe. Un sommet seul est connexe, mais ce n'est une composante que s'il est isolé.
- **Graphe fortement connexe** (orienté) : il existe un **chemin** (en respectant le sens) entre toute paire de sommets.
- **Composante fortement connexe** : sous-graphe fortement connexe maximal. Deux sommets sont dans la même si chacun peut atteindre l'autre.
- Un graphe orienté peut être connexe sans être fortement connexe (un sommet d'où aucun arc ne sort, par exemple).
- Si le graphe orienté est **symétrique**, forte connexité et connexité se confondent.
- **k-connexe** : au moins $k$ chaînes disjointes entre toute paire de sommets ; supprimer $k - 1$ sommets ne déconnecte pas le graphe. Un graphe connexe est 1-connexe ; un graphe 2-connexe n'a pas de point d'articulation. **k-arête-connexe** : on ne peut pas le déconnecter en supprimant $k - 1$ arêtes.
