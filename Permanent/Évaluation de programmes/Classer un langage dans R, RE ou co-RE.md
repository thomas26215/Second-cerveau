---
type: methode
matiere: Évaluation de programmes
theme: Décidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Le langage est-il RE ? son complémentaire ? les deux donnent R, un seul RE \\ R ou co-RE \\ R ; justifier la non-décidabilité"
liens: ["[[Relations entre R, RE et co-RE]]", "[[Classement des langages usuels en R, RE et co-RE]]", "[[Classe du complémentaire de l'arrêt]]", "[[Montrer qu'un problème est indécidable par réduction]]", "[[Appliquer le théorème de Rice]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Le langage est-il RE ?** Peut-on accepter les bons mots en simulant (quitte à boucler sur les autres) ?
2. **Son complémentaire est-il RE ?** Même question pour les mots qui ne sont pas dans le langage.
3. **Les deux sont RE** : le langage est dans R.
4. **Un seul des deux est RE** : le langage est dans $RE \setminus R$, ou dans $\text{co-}RE \setminus R$. Aucun des deux : ni RE ni co-RE.
5. **Justifier la non-décidabilité** avec un résultat connu, une réduction ([[Montrer qu'un problème est indécidable par réduction]]) ou Rice ([[Appliquer le théorème de Rice]]).
