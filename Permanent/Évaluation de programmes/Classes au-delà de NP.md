---
type: concept
matiere: Évaluation de programmes
theme: P vs NP
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "co-NP, PSPACE, EXPTIME et BQP parmi plus de 460 classes"
liens: ["[[co-NP]]", "[[Hiérarchie des classes de complexité]]", "[[Classe NP]]", "[[Théorème de hiérarchie temporelle]]", "[[Chapitre 4 - Classes de complexité]]"]
tags: [evalprog, concept]
---
$\mathcal{P}$ et $\mathcal{NP}$ ne sont que la partie émergée de l'iceberg. Il existe **plus de 460 classes de complexité** répertoriées ! En voici quelques-unes :

- **[[co-NP|co-$\mathcal{NP}$]]** : les problèmes dont le *complémentaire* est dans $\mathcal{NP}$. Exemple : prouver qu'une formule *n'est pas* satisfaisable.
- **PSPACE** : les problèmes résolubles avec une quantité **polynomiale de mémoire** (mais potentiellement un temps exponentiel). On sait que $\mathcal{NP} \subseteq$ PSPACE.
- **EXPTIME** : les problèmes résolubles en temps exponentiel. On sait que PSPACE $\subseteq$ EXPTIME.
- **BQP** : les problèmes résolubles efficacement par un **ordinateur quantique**. Le rapport entre BQP et $\mathcal{NP}$ est encore mal compris.

$$\mathcal{P} \subseteq \mathcal{NP} \subseteq \text{PSPACE} \subseteq \text{EXPTIME}$$

On sait que $\mathcal{P} \ne$ EXPTIME (au moins une de ces inclusions est stricte), mais on ne sait pas *laquelle*.
