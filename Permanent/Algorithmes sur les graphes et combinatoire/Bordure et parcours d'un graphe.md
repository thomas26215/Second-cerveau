---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Graphes
chapitre: 1
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Bordure = voisins hors du sous-graphe ; parcours = permutation où chaque sommet est pris dans la bordure ; largeur = voisin du premier ouvert, profondeur = du dernier ouvert"
liens: ["[[Parcours en largeur]]", "[[Parcours en profondeur]]", "[[Adjacence, incidence et successeurs]]"]
tags: [agc, concept, definition, hors-cours, revision]
---
- **Bordure** $B(T, G)$ d'un sous-graphe $T$ : l'ensemble des sommets **hors de $T$** qui sont voisins (ou successeurs) d'au moins un sommet de $T$.
- **Parcours** : une permutation de **tous** les sommets, chacun pris une seule fois, où chaque nouveau sommet est choisi **dans la bordure** des sommets déjà parcourus (tant qu'elle n'est pas vide).
- **Sommet ouvert** : il a encore au moins un voisin non parcouru. **Fermé** : tous ses voisins sont parcourus.
- **Parcours en largeur** : le sommet suivant est un voisin du **premier** sommet ouvert. On visite tous les sommets à distance $k$ avant ceux à distance $k + 1$.
- **Parcours en profondeur** : le sommet suivant est un voisin du **dernier** sommet ouvert. On descend le plus loin possible puis on revient en arrière.

Pour vérifier qu'une suite est un parcours en largeur (ou en profondeur), on contrôle à chaque étape que le sommet ajouté est voisin du premier (ou du dernier) sommet encore ouvert.
