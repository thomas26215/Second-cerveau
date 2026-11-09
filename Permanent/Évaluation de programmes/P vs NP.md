---
type: concept
matiere: Évaluation de programmes
theme: P vs NP
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Tout ce qui se vérifie vite se trouve-t-il aussi vite ?"
liens: ["[[Classe P]]", "[[Classe NP]]", "[[Frontière entre P et NP]]", "[[Enjeux de P vs NP]]", "[[État de la question P vs NP]]", "[[Problème NP-complet]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]", "[[Chapitre 2 - Les machines de Turing]]", "[[Chapitre 4 - Classes de complexité]]"]
tags: [evalprog, concept, definition]
---
> [!important] À retenir
> - [[Classe P|$\mathcal{P}$]] = l'ensemble des problèmes qu'on peut **résoudre** en temps polynomial (par une machine déterministe).
> - [[Classe NP|$\mathcal{NP}$]] = l'ensemble des problèmes qu'on peut **vérifier** en temps polynomial. Plus formellement : les problèmes résolubles en temps polynomial par une machine non déterministe.

On sait que $\mathcal{P} \subseteq \mathcal{NP}$ (tout ce qu'on peut résoudre vite, on peut aussi le vérifier vite). La grande question :

$$\boxed{\mathcal{P} \stackrel{?}{=} \mathcal{NP}}$$

> [!tip] À vous de jouer !
> **Traduction concrète :** existe-t-il des problèmes dont la solution est facile à **vérifier** mais fondamentalement difficile à **trouver** ?
> Presque tout le monde pense que oui ($\mathcal{P} \ne \mathcal{NP}$). Mais personne n'a réussi à le prouver.
