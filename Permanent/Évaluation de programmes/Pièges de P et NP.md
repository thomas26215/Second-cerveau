---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
cours: "[[Fiche 3 - P, NP et NP-complétude (TD 7)]]"
td: 7
resume: "NP n'est pas non polynomial, sens de la réduction, deux conditions pour NP-complet, certificat du oui, pire cas, réduction polynomiale"
liens: ["[[Frontière entre P et NP]]", "[[Problème NP-complet]]", "[[Vérificateur et certificat]]", "[[Stratégies face à la NP-complétude]]", "[[Pièges de la décidabilité]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
- **NP ne veut pas dire « non polynomial ».** NP veut dire « polynomial non déterministe » : vérifiable vite. D'ailleurs, tous les problèmes de P sont aussi dans NP.
- **Le sens de la réduction.** Pour prouver que $L$ est dur, on réduit un problème connu dur vers $L$ (connu $\leq_p L$), jamais l'inverse.
- **NP-complet demande deux conditions** : être dans NP et être NP-difficile. On oublie souvent la première.
- **Le certificat sert à prouver un « oui »**, pas un « non ».
- **NP-complet parle du pire cas.** Même si $P \neq NP$, on peut résoudre vite certaines instances, utiliser des heuristiques ou des approximations.
- **Penser à vérifier que la réduction est polynomiale.** Une équivalence juste ne suffit pas : la construction doit se faire en temps polynomial.
