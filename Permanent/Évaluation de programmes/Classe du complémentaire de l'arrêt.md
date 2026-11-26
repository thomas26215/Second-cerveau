---
type: exemple
matiere: Évaluation de programmes
theme: Décidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Le complémentaire de L_HALT n'est pas RE mais L_HALT l'est : il est dans co-RE \\ R"
liens: ["[[Classer un langage dans R, RE ou co-RE]]", "[[Problème de l'arrêt]]", "[[Complémentaire d'un langage décidable]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Est-il RE ?** Non. Pour dire « $M$ ne s'arrête pas », il faudrait attendre indéfiniment.
2. **Son complémentaire ($L_{HALT}$) est-il RE ?** Oui : on simule $M$ et on accepte si elle s'arrête.
3. **Les deux sont RE ?** Non.
4. **Un seul** : c'est le complémentaire qui est RE, donc le langage est $\text{co-}RE \setminus R$.
5. **Non décidable** : sinon $L_{HALT}$ serait décidable (on inverserait la réponse).
