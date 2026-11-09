---
type: concept
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "DTime(f) ⊆ NTime(f) ⊆ union des DTime(c^f)"
liens: ["[[Classes DTime, DSpace, NTime et NSpace]]", "[[Machine non déterministe]]", "[[P vs NP]]", "[[Chapitre 2 - Les machines de Turing]]"]
tags: [evalprog, concept, formule]
---
$$\text{DTime}(f(n)) \subseteq \text{NTime}(f(n)) \subseteq \bigcup_{c \ge 1} \text{DTime}(c^{f(n)})$$

En français :

1. Tout ce qu'une machine déterministe fait en temps $f(n)$, une machine non déterministe peut le faire aussi (trivial : une machine déterministe *est* une machine non déterministe qui n'utilise pas le non-déterminisme).
2. Tout ce qu'une machine non déterministe fait en temps $f(n)$, une machine déterministe peut le simuler, mais potentiellement en temps **exponentiel**.

> [!tip] À vous de jouer !
> Mais la question brûlante est : ce ralentissement exponentiel est-il **inévitable** ? Ou peut-on faire mieux ? Spoiler : c'est exactement la question [[P vs NP]].
