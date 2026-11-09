---
type: concept
matiere: Évaluation de programmes
theme: Modèles de calcul
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Plusieurs transitions possibles ; simulation déterministe en O(b^t)"
liens: ["[[Machine de Turing]]", "[[Classe NP]]", "[[P vs NP]]", "[[Complexité d'une machine non déterministe]]", "[[Relation entre déterministe et non déterministe]]", "[[Chapitre 4 - Classes de complexité]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, definition, piege-qcm]
---
Dans une machine **déterministe**, pour chaque état $q$ et symbole $a$, il y a **au plus une** transition possible.

Dans une machine **non déterministe**, il peut y en avoir **plusieurs**. La machine “choisit” laquelle appliquer. On peut imaginer qu'elle explore *tous* les chemins en parallèle.

> [!important] À retenir
> Une machine non déterministe **accepte** un mot s'il existe **au moins un** chemin de calcul qui mène à un état final.
> **Résultat** : toute machine non déterministe peut être simulée par une machine déterministe (mais avec un potentiel ralentissement **exponentiel**).
> **Pourquoi exponentiel ?** L'ensemble des calculs possibles d'une machine non déterministe sur une entrée $\omega$ forme un **arbre** :
> - La racine est la configuration initiale.
> - Chaque nœud a autant de fils qu'il y a de transitions possibles (au plus $b$, le **facteur de branchement**).
> - Chaque branche représente un chemin de calcul.
>
> Si le calcul dure au plus $t$ étapes, l'arbre a une profondeur $t$ et peut contenir jusqu'à $b^t$ feuilles (chemins). La machine déterministe doit explorer **tout l'arbre** (par exemple en parcours en largeur) pour vérifier s'il existe au moins un chemin acceptant. D'où le temps $O(b^t)$, qui est **exponentiel** en $t$.
