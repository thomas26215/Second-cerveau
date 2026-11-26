---
type: exemple
matiere: Évaluation de programmes
theme: Indécidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Lacc ≤m L_HALT : M′ simule M, s'arrête si M accepte et boucle si M rejette, donc L_HALT est indécidable"
liens: ["[[Montrer qu'un problème est indécidable par réduction]]", "[[Problème de l'acceptation]]", "[[Problème de l'arrêt]]", "[[Contraposée dans une réduction]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Problème connu** : $L_{acc}$ est indécidable.
2. **Construire $f$** : à partir de $\langle M, \omega \rangle$, on fabrique $\langle M', \omega \rangle$. La machine $M'$ simule $M$. Si $M$ accepte, $M'$ s'arrête. Si $M$ rejette, $M'$ boucle à l'infini.
3. **Sens 1** : si $M$ accepte $\omega$, alors $M'$ s'arrête sur $\omega$, donc $\langle M', \omega \rangle \in L_{HALT}$.
4. **Sens 2** : si $M$ n'accepte pas $\omega$ (elle rejette ou boucle), alors $M'$ boucle, donc $\langle M', \omega \rangle \notin L_{HALT}$.
5. **Conclure** : $f$ est calculable, donc $L_{acc} \leq_m L_{HALT}$. Comme $L_{acc}$ est indécidable, $L_{HALT}$ est indécidable.
