---
type: methode
matiere: Évaluation de programmes
theme: Indécidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Diagonalisation : supposer qu'une machine Mk reconnaît L, demander si ⟨Mk⟩ ∈ L(Mk), contradiction dans les deux cas"
liens: ["[[Langage diagonal]]", "[[Preuve de l'indécidabilité du langage diagonal]]", "[[Le langage diagonal n'est pas RE]]", "[[Prouver par contraposée ou par l'absurde]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Supposer le contraire.** Par l'absurde, une machine $M_k$ reconnaît exactement le langage : $L(M_k) = L$.
2. **Poser la question piège.** Est-ce que $\langle M_k \rangle \in L(M_k)$ ?
3. **Cas oui.** On utilise la définition du langage et on tombe sur « non » : contradiction.
4. **Cas non.** On utilise la définition du langage et on tombe sur « oui » : contradiction.
5. **Conclure.** Aucune machine ne peut reconnaître $L$, donc $L$ n'est pas RE.
