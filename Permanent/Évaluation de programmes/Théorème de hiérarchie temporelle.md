---
type: concept
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Plus de temps permet de résoudre strictement plus de problèmes ; P ≠ EXPTIME"
liens: ["[[Hiérarchie des vitesses]]", "[[Hiérarchie des classes de complexité]]", "[[Classes DTime, DSpace, NTime et NSpace]]", "[[Chapitre 5 - P vs NP]]"]
tags: [evalprog, concept, theoreme, formule]
---
Le [[Hiérarchie des vitesses|tableau des vitesses]] ne fait qu'illustrer une vérité profonde, prouvée rigoureusement par Hartmanis et Stearns en 1965 :

> [!important] À retenir
> **Théorème de la hiérarchie temporelle :** Si $f(n) \cdot \log^2(f(n)) = o(g(n))$, alors
>
> $$\text{DTime}(f(n)) \subsetneq \text{DTime}(g(n))$$
>
> En clair : **avec plus de temps, on peut résoudre strictement plus de problèmes.** Il existe des problèmes résolubles en temps $n^3$ qui ne sont *pas* résolubles en temps $n^2$.

> [!tip] À vous de jouer !
> Ce théorème a une conséquence spectaculaire : il prouve que $\mathcal{P} \ne$ EXPTIME (la classe des problèmes résolubles en temps exponentiel). On sait **avec certitude** qu'il existe des problèmes résolubles en temps exponentiel mais *pas* en temps polynomial. Ce qu'on ne sait pas, c'est *lesquels* (sont-ce les problèmes $\mathcal{NP}$-complets ?).
