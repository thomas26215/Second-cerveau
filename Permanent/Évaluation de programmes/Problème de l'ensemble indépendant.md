---
type: exemple
matiere: Évaluation de programmes
theme: Problèmes NP-complets
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "k sommets sans arête entre eux ; NP-complet par réduction depuis la clique"
liens: ["[[Problème de la clique]]", "[[Prouver qu'un problème est NP-complet]]", "[[Réduction polynomiale]]", "[[Vérificateur et certificat]]"]
tags: [evalprog, exemple, definition, preuve]
---
Montrons que le problème de l'**ensemble indépendant** est [[Problème NP-complet|$\mathcal{NP}$-complet]] en le réduisant depuis le problème de la **[[Problème de la clique|clique]]** (déjà connu comme $\mathcal{NP}$-complet).

> [!abstract] Problème de l'ensemble indépendant
> **Données :** Un graphe $G = (V, E)$ et un entier $k$.
> **Question :** Existe-t-il un sous-ensemble de $k$ sommets **sans aucune arête entre eux** ?

**Étape 1 : Ensemble Indépendant $\in \mathcal{NP}$.** Le certificat est un sous-ensemble $S$ de $k$ sommets. On vérifie en $O(k^2) \le O(n^2)$ qu'aucune paire de sommets de $S$ n'est reliée par une arête. C'est polynomial.

**Étape 2 : Réduction depuis Clique.** Soit $(G, k)$ une instance de Clique. On construit le **graphe complémentaire** $\overline{G} = (V, \overline{E})$, où $\overline{E} = \{(u, v) \mid (u, v) \notin E\}$. Autrement dit, on *inverse* toutes les arêtes : là où il y avait une arête, on l'enlève, et là où il n'y en avait pas, on en ajoute une.

**Affirmation :** $G$ a une clique de taille $k$ si et seulement si $\overline{G}$ a un ensemble indépendant de taille $k$.

**Preuve :**

- ($\Rightarrow$) Si $S$ est une clique dans $G$ : tous les sommets de $S$ sont reliés entre eux dans $G$, donc **aucun** n'est relié dans $\overline{G}$. Donc $S$ est un ensemble indépendant dans $\overline{G}$.
- ($\Leftarrow$) Inversement : si $S$ est indépendant dans $\overline{G}$, aucune paire n'est reliée dans $\overline{G}$, donc toutes sont reliées dans $G$ : c'est une clique.

**Complexité de la réduction :** construire $\overline{G}$ prend $O(n^2)$, qui est polynomial. $\square$

> [!note] Pause café
> Cette réduction est élégante car elle est presque triviale : il suffit d'inverser les arêtes ! C'est un excellent premier exemple de réduction pour s'entraîner. Les réductions plus complexes (comme SAT vers 3-coloration) nécessitent des constructions beaucoup plus ingénieuses.

> [!question] Quiz rapide
> Parmi ces problèmes, lequel n'est **pas** $\mathcal{NP}$-complet ?
> - a) SAT
> - b) Le tri d'une liste
> - c) Le problème du voyageur de commerce
> - d) La 3-coloration de graphe

> [!success]- Réponse
> **b)** Le tri d'une liste est dans $\mathcal{P}$ (on sait le faire en $O(n \log n)$). Il est donc dans $\mathcal{NP}$ mais n'est pas $\mathcal{NP}$-complet (sauf si $\mathcal{P} = \mathcal{NP}$, ce que personne ne croit).
