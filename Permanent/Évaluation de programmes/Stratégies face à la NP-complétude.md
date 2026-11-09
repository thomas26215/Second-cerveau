---
type: methode
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Approximation, heuristiques, solveurs SAT, instances restreintes"
liens: ["[[Problème NP-complet]]", "[[Problème traitable et non traitable]]", "[[Problème SAT]]", "[[Problème du voyageur de commerce]]", "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"]
tags: [evalprog, methode]
---
> [!tip] À vous de jouer !
> Vous êtes développeur. Votre chef vous demande de résoudre un problème [[Problème NP-complet|$\mathcal{NP}$-complet]]. Que faites-vous ?

**D'abord :** vous lui expliquez poliment que ce n'est pas qu'une question de compétence, c'est un problème fondamental de l'informatique que personne au monde n'a réussi à résoudre efficacement.

(Vous pouvez aussi imprimer le théorème de Cook-Levin, l'encadrer, et le poser sur votre bureau. Quand le chef reviendra demander pourquoi c'est si long, pointez le cadre. 😊)

**Ensuite :** vous proposez des alternatives :

1. **Algorithmes d'approximation.** On ne cherche pas la solution *optimale*, mais une solution “assez bonne”. Par exemple, pour le [[Problème du voyageur de commerce|voyageur de commerce]], on peut trouver un trajet qui est au pire 1,5 fois plus long que le trajet optimal.
2. **Heuristiques.** Des méthodes qui marchent “souvent” en pratique, sans garantie théorique. Les algorithmes génétiques, le recuit simulé, les réseaux de neurones entrent dans cette catégorie.
3. **Solveurs SAT.** On traduit le problème en une instance de [[Problème SAT|SAT]] et on utilise un solveur SAT moderne. Ces solveurs sont extraordinairement efficaces en pratique, même si leur pire cas est exponentiel.
4. **Instances restreintes.** Le problème est peut-être $\mathcal{NP}$-complet dans le cas général, mais vos instances concrètes ont peut-être une structure particulière qui les rend traitables.
