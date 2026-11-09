---
type: concept
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Langages dont le complémentaire est dans NP"
liens: ["[[Classe NP]]", "[[Classe P]]", "[[Problème SAT]]", "[[Classes R, RE et co-RE]]", "[[Hiérarchie polynomiale]]", "[[Chapitre 3 - Décidabilité et indécidabilité]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, definition]
---
> [!important] À retenir
> Un langage $L$ est dans **co-$\mathcal{NP}$** si son complémentaire $\overline{L}$ est dans [[Classe NP|$\mathcal{NP}$]].
> Autrement dit : $L \in$ co-$\mathcal{NP}$ si on peut **réfuter** efficacement , s'il existe un certificat polynomial prouvant que $x \notin L$.

> [!example] Exemple
> - ***[[Problème SAT|SAT]]** est dans $\mathcal{NP}$ : le certificat est une affectation satisfaisante.*
> - ***UNSAT** (“la formule n'est satisfaisable par aucune affectation”) est dans co-$\mathcal{NP}$ : pour réfuter, il suffit de donner une affectation satisfaisante (certificat pour SAT).*
> - ***TAUTOLOGIE** (“la formule est vraie pour toute affectation”) est dans co-$\mathcal{NP}$.*

> [!tip] À vous de jouer !
> On sait que $\mathcal{P} \subseteq \mathcal{NP} \cap \text{co-}\mathcal{NP}$ (tout langage décidable en temps polynomial est à la fois “vérifiable” et “réfutable”). Mais on ne sait pas si $\mathcal{NP} = \text{co-}\mathcal{NP}$. Si $\mathcal{P} = \mathcal{NP}$, alors $\mathcal{NP} = \text{co-}\mathcal{NP}$. Mais la réciproque n'est pas connue !
