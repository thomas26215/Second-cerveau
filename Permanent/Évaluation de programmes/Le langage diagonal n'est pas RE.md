---
type: exemple
matiere: Évaluation de programmes
theme: Indécidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Si Mk reconnaissait Ld, ⟨Mk⟩ serait à la fois dans L(Mk) et hors de L(Mk)"
liens: ["[[Montrer qu'un langage n'est pas RE]]", "[[Langage diagonal]]", "[[Preuve de l'indécidabilité du langage diagonal]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
1. **Supposer le contraire** : une machine $M_k$ vérifie $L(M_k) = L_d$.
2. **Question piège** : est-ce que $\langle M_k \rangle \in L(M_k)$ ?
3. **Cas oui** : alors $\langle M_k \rangle \in L_d$. Par définition de $L_d$, $M_k$ n'accepte pas $\langle M_k \rangle$, donc $\langle M_k \rangle \notin L(M_k)$. Contradiction.
4. **Cas non** : alors $\langle M_k \rangle \notin L_d$. Par définition de $L_d$, $M_k$ accepte $\langle M_k \rangle$, donc $\langle M_k \rangle \in L(M_k)$. Contradiction.
5. **Conclure** : $L_d$ n'est pas RE.
