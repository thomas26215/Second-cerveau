---
type: concept
matiere: Évaluation de programmes
theme: P vs NP
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Ce qu'on sait, ce qu'on ignore, les preuves ratées et la cryptographie post-quantique"
liens: ["[[P vs NP]]", "[[Problème NP-complet]]", "[[Enjeux de P vs NP]]"]
tags: [evalprog, concept, histoire]
---
> [!important] À retenir
> **Ce qu'on sait :**
> - $\mathcal{P} \subseteq \mathcal{NP}$
> - Si un seul problème $\mathcal{NP}$-complet est dans $\mathcal{P}$, alors $\mathcal{P} = \mathcal{NP}$
> - Des milliers de problèmes sont $\mathcal{NP}$-complets
> - Personne n'a trouvé d'algorithme polynomial pour aucun d'entre eux
>
> **Ce qu'on ne sait pas :**
> - Si $\mathcal{P} = \mathcal{NP}$ ou $\mathcal{P} \ne \mathcal{NP}$
> - Pourquoi c'est si difficile à prouver dans un sens ou dans l'autre

> [!info] Un peu d'histoire
> De nombreuses tentatives de preuves ont été publiées, tant pour $\mathcal{P} = \mathcal{NP}$ que pour $\mathcal{P} \ne \mathcal{NP}$. Toutes ont été réfutées. En 2010, Vinay Deolalikar de HP Labs a soumis une preuve de 100 pages que $\mathcal{P} \ne \mathcal{NP}$. Elle a été analysée par la communauté en quelques semaines et des erreurs fondamentales ont été trouvées.
> Le consensus de la communauté (pas unanime, mais très large) est que $\mathcal{P} \ne \mathcal{NP}$. Mais le consensus ne fait pas une preuve. En mathématiques, seule la preuve compte.
> **Factorisation et cryptographie post-quantique.** En 1994, Peter Shor a montré qu'un **ordinateur quantique** pourrait factoriser des entiers en temps polynomial brisant ainsi la sécurité de RSA. Ce résultat a déclenché une course mondiale : en 2024, le NIST (l'organisme de standardisation américain) a officiellement standardisé de nouveaux algorithmes cryptographiques dits “post-quantiques”, conçus pour résister même à un futur ordinateur quantique.
> Cela illustre comment un résultat de complexité (même *théorique* et *conditionnel* à l'existence d'ordinateurs quantiques suffisamment puissants) peut avoir des conséquences concrètes majeures sur la sécurité informatique mondiale.

> [!note] Pause café
> **Le décompte des preuves ratées.** Le blog de Scott Aaronson (informaticien à l'Université du Texas) tient un décompte informel des preuves soumises de $\mathcal{P} = \mathcal{NP}$ ou $\mathcal{P} \ne \mathcal{NP}$. Le compteur dépasse allègrement la centaine. Toutes ont été réfutées.
> **Conseil :** si vous pensez avoir une preuve, vérifiez d'abord qu'elle ne prouve pas *aussi* que $1 = 2$. 😊

> [!note] Pause café
> Pour finir sur une note philosophique : le problème P vs NP touche à quelque chose de profond sur la nature de la créativité.
> Si $\mathcal{P} = \mathcal{NP}$, cela signifierait que la **découverte** (trouver une preuve, une solution, une œuvre d'art) n'est pas fondamentalement plus difficile que la **vérification** (vérifier qu'une preuve est correcte, qu'une solution marche, qu'une œuvre est belle).
> La plupart des gens mathématiciens, artistes, philosophes pensent intuitivement que créer est plus difficile que juger. Mais transformer cette intuition en une preuve mathématique rigoureuse ?
