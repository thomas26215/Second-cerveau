---
type: concept
matiere: Évaluation de programmes
theme: Modèles de calcul
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "U(⟨M⟩, ω) simule M(ω), avec trois rubans"
liens: ["[[Un programme est une donnée]]", "[[Machine de Turing]]", "[[Importance de la machine universelle]]", "[[Machine à plusieurs rubans]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]"]
tags: [evalprog, concept, definition, formule]
---
> [!important] À retenir
> Une **machine de Turing universelle** $\mathcal{U}$ est une machine de Turing telle que, pour toute machine de Turing $M$ et tout mot $\omega \in \Sigma^*$ :
>
> $$\mathcal{U}(\langle M \rangle, \omega) \text{ simule } M(\omega)$$
>
> Plus précisément :
> - Si $M$ **accepte** $\omega$, alors $\mathcal{U}(\langle M \rangle, \omega)$ accepte.
> - Si $M$ **rejette** $\omega$, alors $\mathcal{U}(\langle M \rangle, \omega)$ rejette.
> - Si $M$ **boucle** sur $\omega$, alors $\mathcal{U}(\langle M \rangle, \omega)$ boucle.

**Idée de construction :** $\mathcal{U}$ utilise trois rubans :

1. **Ruban de travail** : contient $\omega$, simulant le ruban de $M$ (mis à jour à chaque étape de la simulation).
2. **Ruban de code** : contient $\langle M \rangle$, la description de $M$ (inchangée pendant la simulation).
3. **Ruban d'état** : contient l'état courant de $M$ en cours de simulation.

À chaque pas, $\mathcal{U}$ lit l'état courant (ruban 3) et le symbole sous la tête (ruban 1), parcourt le code de $M$ (ruban 2) pour retrouver la transition $\delta(q, a)$, puis met à jour les trois rubans en conséquence.

> [!important] À retenir
> **Théorème :** La machine de Turing universelle existe.
> Si $M$ s'exécute en temps $T(n)$ sur une entrée de taille $n$, alors $\mathcal{U}$ la simule en temps $O(T(n) \cdot |\langle M \rangle|)$ , un surcoût au plus linéaire en la taille du code de $M$.
