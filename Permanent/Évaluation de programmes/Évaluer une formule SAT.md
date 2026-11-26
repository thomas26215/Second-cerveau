---
type: methode
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "Choisir une affectation, remplacer les littéraux, évaluer chaque clause puis la formule, sinon changer d'affectation"
liens: ["[[Problème SAT]]", "[[Forme normale conjonctive]]", "[[Tables de vérité de et, ou, implique]]", "[[Évaluation d'une formule 3-SAT]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Choisir une affectation.** On essaie d'abord tout à vrai.
2. **Remplacer chaque littéral par V ou F.** Attention : $\neg x$ inverse la valeur de $x$.
3. **Évaluer chaque clause.** Elle est vraie si au moins un de ses littéraux est vrai.
4. **Évaluer la formule.** Elle est vraie si toutes les clauses sont vraies.
5. **Conclure.** Si une clause est fausse, on essaie une autre affectation (il y en a au plus $2^n$).
