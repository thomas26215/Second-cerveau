---
type: methode
matiere: Évaluation de programmes
theme: Indécidabilité
cours: "[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]"
td: 6
resume: "Identifier P, vérifier qu'elle est sémantique, trouver un langage RE qui l'a et un qui ne l'a pas, conclure"
liens: ["[[Théorème de Rice]]", "[[Théorème de Rice en bref]]", "[[Exemples d'application du théorème de Rice]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Identifier la propriété $P$** dont on parle.
2. **Vérifier qu'elle est sémantique.** Elle doit porter sur $L(M)$ : deux machines qui ont le même langage ont la même réponse. Si elle porte sur le code, Rice ne s'applique pas.
3. **Trouver un langage RE qui a $P$.**
4. **Trouver un langage RE qui n'a pas $P$.**
5. **Conclure.** $P$ est non triviale, donc le problème est indécidable par Rice.
