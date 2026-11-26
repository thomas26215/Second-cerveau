---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "Problème de décision, P, NP, certificat, réduction polynomiale, NP-difficile, NP-complet"
liens: ["[[Problème de décision]]", "[[Classe P]]", "[[Classe NP]]", "[[Vérificateur et certificat]]", "[[Réduction polynomiale]]", "[[Problème NP-difficile]]", "[[Problème NP-complet]]"]
tags: [evalprog, concept, hors-cours, revision, definition]
---
| Notion | Définition | En clair |
| --- | --- | --- |
| [[Problème de décision]] | Un problème dont la réponse est oui ou non | « Existe-t-il une clique de taille $\geq k$ ? » |
| [[Classe P\|P]] | Les problèmes de décision qu'on peut résoudre en temps polynomial | Facile à trouver |
| [[Classe NP\|NP]] | Les problèmes de décision dont on peut vérifier une réponse « oui » en temps polynomial, à l'aide d'un certificat | Facile à vérifier, peut-être dur à trouver |
| [[Vérificateur et certificat\|Certificat]] | Une information qui prouve que la réponse est oui, et qu'on peut vérifier vite | Pour CLIQUE : la liste des sommets de la clique |
| [[Réduction polynomiale\|Réduction]] $A \leq_p B$ | Une fonction $f$ calculée en temps polynomial telle que $x \in A \Leftrightarrow f(x) \in B$ | $A$ n'est pas plus dur que $B$ |
| [[Problème NP-difficile\|NP-difficile]] | Tout problème de NP se réduit à lui | Au moins aussi dur que tout NP |
| [[Problème NP-complet\|NP-complet]] | NP-difficile et dans NP | Les plus durs de NP |
