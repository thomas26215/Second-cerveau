---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Cycles
chapitre: 5
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Cycle hamiltonien : chaque sommet une fois ; voyageur de commerce NP-complet ; avec l'inégalité triangulaire, arbre couvrant minimal + parcours en profondeur = facteur 2 ; Christofides 3/2"
liens: ["[[Cycles eulériens et postier chinois]]", "[[Arbre couvrant de poids minimal]]", "[[Problème du voyageur de commerce]]", "[[Optimisation combinatoire]]"]
tags: [agc, concept, hors-cours, revision, piege-qcm]
---
- **Cycle hamiltonien** : cycle qui passe **une et une seule fois par chaque sommet**. Un graphe qui en a un est **hamiltonien**.
- Pas de condition simple et nécessaire et suffisante comme pour Euler. **Théorème de Dirac** (condition suffisante) : un graphe non orienté d'au moins 3 sommets dont chaque sommet a un degré $\ge n/2$ est hamiltonien.
- **Voyageur de commerce** : trouver le cycle hamiltonien de coût minimal dans un graphe complet pondéré. Problème **NP-complet**.

**Algorithme d'approximation** : il donne en temps polynomial une solution dont le rapport à l'optimum est **garanti** par un **facteur d'approximation** $\rho(n)$, avec $C^*$ le coût optimal et $C$ celui trouvé :

$$1 \le \max\left(\frac{C}{C^*}, \frac{C^*}{C}\right) \le \rho(n)$$

Les problèmes qui ont un tel algorithme polynomial forment la classe **APX**.

**Facteur 2 pour le voyageur de commerce**, si les coûts respectent l'**inégalité triangulaire** $c(u, w) \le c(u, v) + c(v, w)$ :
1. calculer un arbre couvrant de poids minimal (Prim) ;
2. le parcourir en profondeur en passant deux fois par chaque arête (aller et retour) ;
3. supprimer les sommets déjà visités (l'inégalité triangulaire garantit que le cycle ne s'allonge pas).

Comme $ACPM(G) \le C^* \le C \le 2\,ACPM(G) \le 2C^*$, la tournée coûte au plus 2 fois l'optimum. L'**heuristique de Christofides** (couplage minimal des sommets de degré impair de l'arbre, puis parcours eulérien) améliore la garantie à $3/2$.
