---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Tout NP s'y réduit, sans qu'il soit forcément dans NP"
liens: ["[[Problème NP-complet]]", "[[Problème de l'arrêt]]", "[[Problème du voyageur de commerce]]", "[[Problème de décision]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]"]
tags: [evalprog, concept, definition, piege-qcm]
---
> [!important] À retenir
> Un problème est **$\mathcal{NP}$-difficile** (ou **$\mathcal{NP}$-dur**, *NP-hard*) si tout problème de $\mathcal{NP}$ se réduit polynomialement à lui mais il n'est **pas forcément** dans $\mathcal{NP}$ lui-même.
> Un problème est [[Problème NP-complet|$\mathcal{NP}$-complet]] s'il est $\mathcal{NP}$-difficile **et** dans $\mathcal{NP}$.
>
> $$\text{NP-complet} = \text{NP-difficile} \cap \mathcal{NP}$$

> [!tip] À vous de jouer !
> La distinction est subtile mais importante :
> - Le **[[Problème de l'arrêt|problème de l'arrêt]]** est $\mathcal{NP}$-difficile (tout problème de $\mathcal{NP}$ s'y réduit), mais il n'est **pas** dans $\mathcal{NP}$ (il n'est même pas décidable !). Donc il n'est pas $\mathcal{NP}$-complet.
> - Le **[[Problème du voyageur de commerce|voyageur de commerce]]** sous sa forme d'optimisation (“trouver le *plus court* tour”) est $\mathcal{NP}$-difficile, mais ce n'est pas un problème de décision (oui/non), donc on ne peut pas dire qu'il est dans $\mathcal{NP}$ au sens strict. Sa version décisionnelle (“existe-t-il un tour de longueur $\le B$ ?”) est, elle, $\mathcal{NP}$-complète.
