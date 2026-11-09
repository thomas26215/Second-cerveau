---
type: concept
matiere: Évaluation de programmes
theme: Complexité
chapitre: 1
cours: "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"
resume: "NP ne veut pas dire Non Polynomial : résoudre ou vérifier efficacement"
liens: ["[[Classe P]]", "[[Classe NP]]", "[[P vs NP]]", "[[Problème NP-complet]]", "[[Chapitre 4 - Classes de complexité]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, piege-qcm]
---
Et la grande question littéralement à un million de dollars ! : la **frontière entre $\mathcal{P}$ et $\mathcal{NP}$**. Plus précisément : [[Classe P|$\mathcal{P}$]] regroupe les problèmes qu'on sait **résoudre** efficacement (en temps polynomial), tandis que [[Classe NP|$\mathcal{NP}$]] regroupe les problèmes dont on sait **vérifier** une solution efficacement. La question $\mathcal{P} \stackrel{?}{=} \mathcal{NP}$ demande si tout problème dont on peut vérifier une solution rapidement peut aussi être *résolu* rapidement.

> [!tip] À vous de jouer !
> Attention au piège classique : “NP” ne veut **pas** dire “Non Polynomial” ! NP signifie “**N**on-deterministic **P**olynomial”. Un problème $\mathcal{NP}$ n'est pas forcément difficile — tous les problèmes de $\mathcal{P}$ sont aussi dans $\mathcal{NP}$ (si vous savez résoudre un problème vite, vous savez aussi vérifier une solution vite). Ce qui est “probablement difficile”, ce sont les problèmes **[[Problème NP-complet|$\mathcal{NP}$-complets]]** : les plus durs de $\mathcal{NP}$.
