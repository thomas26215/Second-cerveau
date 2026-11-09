---
type: methode
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Montrer L dans NP, puis réduire un problème déjà NP-complet vers L"
liens: ["[[Problème NP-complet]]", "[[Vérificateur et certificat]]", "[[Réduction polynomiale]]", "[[3-SAT]]", "[[Problème de l'ensemble indépendant]]", "[[Chapitre 4 - Classes de complexité]]"]
tags: [evalprog, methode]
---
Pour montrer qu'un problème $L$ est [[Problème NP-complet|$\mathcal{NP}$-complet]] :

1. Montrer que $L \in \mathcal{NP}$ (exhiber un [[Vérificateur et certificat|certificat]] vérifiable en temps polynomial).
2. Trouver un problème $L'$ **déjà connu** comme $\mathcal{NP}$-complet et montrer que $L' \le_p L$ ([[Réduction polynomiale|réduction polynomiale]]).

> [!tip] À vous de jouer !
> La deuxième étape est souvent la plus créative. Il faut trouver le “bon” problème à réduire et la “bonne” transformation. C'est un art autant qu'une science.
