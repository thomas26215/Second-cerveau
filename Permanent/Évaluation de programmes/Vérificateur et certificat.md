---
type: concept
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "x ∈ L si un certificat court est accepté par un vérificateur polynomial"
liens: ["[[Classe NP]]", "[[Problème SAT]]", "[[Prouver qu'un problème est NP-complet]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, definition, formule, methode]
---
> [!important] À retenir
> **Définition formelle de $\mathcal{NP}$ par vérificateur :**
> Un langage $L$ est dans $\mathcal{NP}$ s'il existe un **vérificateur** $V$ à temps polynomial et une constante $k$ tels que, pour tout mot $x$ :
>
> $$x \in L \iff \exists c \in \Sigma^*,\ |c| \le |x|^k,\ V(x, c) \text{ accepte}$$
>
> Le mot $c$ est appelé un **certificat** (ou **témoin**). C'est une “preuve” que $x \in L$, vérifiable en temps polynomial.

> [!tip] À vous de jouer !
> Cette définition est équivalente à la définition par machine non déterministe, mais elle est souvent plus pratique. Pour montrer qu'un problème est dans $\mathcal{NP}$, il suffit de :
> 1. Dire ce qu'est le certificat (la “solution candidate”).
> 2. Montrer qu'il est de taille polynomiale.
> 3. Montrer qu'on peut le vérifier en temps polynomial.
>
> Est-ce que tout ce qui est facile à vérifier est aussi facile à trouver ? C'est la question à un million de dollars. Littéralement.
