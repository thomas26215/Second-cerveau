---
type: exemple
matiere: Évaluation de programmes
theme: Mesurer la complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Le tri fusion est environ 770 fois plus rapide dans le pire cas pour n = 10 000"
liens: ["[[Notation Thêta]]", "[[Hiérarchie des vitesses]]"]
tags: [evalprog, exemple]
---
> [!example] Exemple
> ***Deux algorithmes de tri comparés :***
>
> | ***Algorithme*** | ***Meilleur cas*** | ***Pire cas*** | ***En moyenne*** |
> | --- | --- | --- | --- |
> | *Tri par insertion* | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ |
> | *Tri fusion* | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ |
>
> *Pour $n = 10\,000$ sur un ordinateur à $10^9$ opérations/seconde :*
> - *Tri par insertion (pire cas) : $10^8$ opérations $\approx 0,1$ s*
> - *Tri fusion (pire cas) : $\approx 1,3 \times 10^5$ opérations $\approx 0,00013$ s*
>
> *Le tri fusion est environ **770 fois plus rapide** dans le pire cas. Et l'écart grandit avec $n$.*
