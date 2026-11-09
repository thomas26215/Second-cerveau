---
type: concept
matiere: Évaluation de programmes
theme: P vs NP
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Si P ≠ NP, il existe des problèmes de NP ni dans P, ni NP-complets"
liens: ["[[P vs NP]]", "[[Problème NP-complet]]", "[[Classe P]]", "[[Classe NP]]"]
tags: [evalprog, concept, theoreme]
---
Si $\mathcal{P} \ne \mathcal{NP}$, le monde de $\mathcal{NP}$ n'est pas une simple dichotomie “facile / NP-complet”.

> [!important] À retenir
> **Théorème de Ladner (1975) :** Si $\mathcal{P} \ne \mathcal{NP}$, alors il existe des problèmes dans $\mathcal{NP}$ qui ne sont **ni** dans $\mathcal{P}$, **ni** $\mathcal{NP}$-complets. Ces problèmes sont dits **$\mathcal{NP}$-intermédiaires**.

> [!tip] À vous de jouer !
> Quels problèmes pourraient être $\mathcal{NP}$-intermédiaires ? Voici les candidats les plus sérieux :
> - **Factorisation d'entiers** : décomposer un nombre en facteurs premiers. Personne n'a trouvé d'algorithme polynomial, mais personne n'a prouvé que c'est $\mathcal{NP}$-complet non plus. (La sécurité de RSA repose sur sa difficulté supposée.)
> - **Isomorphisme de graphes** : deux graphes sont-ils “les mêmes” à un renommage des sommets près ? En 2015, László Babai a montré un algorithme quasi-polynomial, ce qui renforce l'idée que ce problème n'est pas $\mathcal{NP}$-complet.
