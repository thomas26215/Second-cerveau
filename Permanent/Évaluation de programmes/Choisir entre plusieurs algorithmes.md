---
type: methode
matiere: Évaluation de programmes
theme: Mesurer la complexité
cours: "[[Fiche 6 - Algorithmes et complexité (TD 4)]]"
td: 4
resume: "Calculer les coûts pour la taille donnée, chercher les points de croisement, choisir par plage de n"
liens: ["[[Pourquoi les constantes ne comptent pas]]", "[[Choisir entre 2n², 10n et 40 log₂ n]]", "[[Hiérarchie des complexités]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Calculer le coût de chaque algorithme** pour la taille demandée.
2. **Comparer** : le plus petit coût gagne pour cette taille.
3. **Chercher les points de croisement** : résoudre $A_1(n) = A_2(n)$ pour savoir où l'un passe devant l'autre.
4. **Découper en plages de $n$** et donner le meilleur algorithme sur chaque plage.
5. **Conclure** : les petites constantes gagnent sur les petites entrées, la plus faible complexité asymptotique gagne dès que $n$ est assez grand.
