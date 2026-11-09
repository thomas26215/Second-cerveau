---
type: concept
matiere: Évaluation de programmes
theme: P vs NP
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Tour infinie de classes qui généralise NP et co-NP, avec des quantificateurs"
liens: ["[[Classe NP]]", "[[co-NP]]", "[[P vs NP]]", "[[Hiérarchie des classes de complexité]]", "[[Chapitre 4 - Classes de complexité]]"]
tags: [evalprog, concept, definition, formule]
---
> [!important] À retenir
> La **hiérarchie polynomiale** (PH) est une tour infinie de classes de complexité qui généralise [[Classe NP|$\mathcal{NP}$]] et [[co-NP|co-$\mathcal{NP}$]] :
> - $\Sigma_0^P = \Pi_0^P = \mathcal{P}$
> - $\Sigma_1^P = \mathcal{NP}$ (“$\exists$ un certificat polynomial tel que…”)
> - $\Pi_1^P = \text{co-}\mathcal{NP}$ (“$\forall$ les certificats polynomiaux, on a…”)
> - $\Sigma_2^P$ (“$\exists \ldots \forall \ldots$ tel que…”) deux alternances de quantificateurs
> - Et ainsi de suite…
>
> $\text{PH} = \bigcup_{k \ge 0} \Sigma_k^P$

> [!note] Pause café
> L'idée est simple : $\mathcal{NP}$ correspond à un *seul* quantificateur existentiel (“il existe un certificat”). Que se passe-t-il si on empile les quantificateurs ? “Il existe un $x$ tel que pour tout $y$, il existe un $z$ tel que…” Chaque niveau ajoute un quantificateur. Plus on monte, plus on est expressif.
> **Conséquence spectaculaire :** si $\mathcal{P} = \mathcal{NP}$, alors **toute** la hiérarchie polynomiale s'effondre sur $\mathcal{P}$. C'est l'un des arguments les plus convaincants *contre* $\mathcal{P} = \mathcal{NP}$ : un tel effondrement semble extrêmement improbable.
