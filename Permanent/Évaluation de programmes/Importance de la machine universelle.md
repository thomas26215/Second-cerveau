---
type: concept
matiere: Évaluation de programmes
theme: Modèles de calcul
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Logiciels, interpréteurs, architecture de Von Neumann, limites du calcul"
liens: ["[[Machine de Turing universelle]]", "[[Un programme est une donnée]]", "[[Problème indécidable]]"]
tags: [evalprog, concept]
---
L'existence de [[Machine de Turing universelle|$\mathcal{U}$]] a des conséquences profondes :

- **Logiciels :** un ordinateur réel est une approximation de $\mathcal{U}$. Le matériel est fixe, mais le *logiciel* peut lui faire exécuter n'importe quel algorithme.
- **Interpréteurs et compilateurs :** Python, la JVM (Java), le moteur JavaScript de votre navigateur sont des instances de machines universelles.
- **Ordinateurs à programme enregistré :** L'architecture de Von Neumann (CPU + mémoire + programme stocké) est la réalisation physique de $\mathcal{U}$.
- **Limites fondamentales :** l'existence de $\mathcal{U}$ entraîne directement les résultats d'indécidabilité. Puisqu'une machine peut simuler n'importe quelle autre, certaines questions sur le comportement des machines deviennent *fondamentalement* insolubles (voir [[Problème indécidable]]).

> [!note] Pause café
> La machine universelle, c'est comme une console de jeu : au lieu de construire un boîtier différent pour chaque jeu, on construit **une seule machine** capable de lire une cartouche (le programme) et d'exécuter le jeu correspondant. Votre PC, votre smartphone, votre console de jeu *sont* tous des machines universelles avec une mémoire finie en pratique, mais l'idée est la même.
> La différence avec les machines spécialisées ? En changeant le *logiciel*, on change le comportement sans toucher au *matériel* ( hardware/software).

> [!abstract] Question de réflexion
> Si $\mathcal{U}$ peut simuler toute machine de Turing, peut-elle se simuler elle-même ? Que se passe-t-il si on lui donne son propre code $\langle \mathcal{U} \rangle$ en entrée, et qu'on lui pose la question “vas-tu t'arrêter ?”
