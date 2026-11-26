---
type: concept
matiere: Évaluation de programmes
theme: Indécidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Sens de la réduction, Rice ne vaut que pour le sémantique, prouver non triviale, RE n'est pas décidable, deux sens"
liens: ["[[Réduction]]", "[[Théorème de Rice]]", "[[Langage semi-décidable]]", "[[Montrer qu'un problème est indécidable par réduction]]", "[[Pièges de P et NP]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
- **Le sens de la réduction.** On réduit le problème connu indécidable vers le nouveau : $A_{\text{connu}} \leq_m B_{\text{nouveau}}$. « Réduire $A$ à $B$ » veut dire que $B$ est au moins aussi dur que $A$, pas qu'on simplifie $A$.
- **Rice et le syntaxique.** Rice ne parle que de ce que fait la machine (son langage). « Nombre d'états », « nombre pair de transitions » : c'est syntaxique, et c'est décidable.
- **Oublier « non triviale ».** Avant d'appliquer Rice, il faut donner un exemple qui a la propriété et un exemple qui ne l'a pas.
- **RE ne veut pas dire décidable.** Une machine RE peut boucler sur les mots qui ne sont pas dans le langage.
- **Les deux sens dans une réduction.** Il faut vérifier « $x \in A \Rightarrow f(x) \in B$ » et « $x \notin A \Rightarrow f(x) \notin B$ ».
