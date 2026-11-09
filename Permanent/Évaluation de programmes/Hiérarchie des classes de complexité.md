---
type: concept
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "P ⊆ NP ⊆ PSPACE = NPSPACE ⊆ EXPTIME"
liens: ["[[Classe P]]", "[[Classe NP]]", "[[Théorème de Savitch]]", "[[Théorème de hiérarchie temporelle]]", "[[Problème QBF]]", "[[Classes au-delà de NP]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, formule]
---
> [!important] À retenir
> **Hiérarchie complète des classes de complexité :**
>
> $$\mathcal{P} \subseteq \mathcal{NP} \subseteq \text{PSPACE} = \text{NPSPACE} \subseteq \text{EXPTIME}$$
>
> - $\mathcal{NP} \subseteq$ PSPACE : l'exploration de l'arbre de calcul non déterministe peut se faire en DFS avec une pile de profondeur $p(n)$ , espace polynomial.
> - PSPACE = NPSPACE : **[[Théorème de Savitch|théorème de Savitch]]**. Le non-déterminisme ne coûte qu'un facteur quadratique.
> - PSPACE $\subseteq$ EXPTIME : en espace polynomial $n^k$, il y a au plus $2^{O(n^k)}$ configurations distinctes, donc le calcul s'arrête en temps exponentiel.
>
> On sait que $\mathcal{P} \ne$ EXPTIME ([[Théorème de hiérarchie temporelle|théorème de hiérarchie temporelle]]). Mais on ne sait pas si les inclusions intermédiaires sont strictes. Est-ce que $\mathcal{NP} \subsetneq$ PSPACE ? Mystère.

> [!tip] À vous de jouer !
> Pourquoi le théorème de Savitch ne s'applique-t-il **pas** au *temps* ? La technique de bissection mémorise les configurations intermédiaires, ce qui réutilise l'*espace*. Mais pour le temps, chaque appel récursif doit *recalculer* les sous-problèmes depuis zéro (on ne peut pas “revenir en arrière dans le temps”). C'est une raison profonde pour laquelle l'espace et le temps se comportent différemment vis-à-vis du non-déterminisme.
