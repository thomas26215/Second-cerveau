---
type: exemple
matiere: Évaluation de programmes
theme: Outils mathématiques
cours: "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"
td: "5 à 8"
resume: "Départ fixé, 3! = 6 ordres, divisés par 2 pour le sens : 3 tours ; (n − 1)!/2 en général"
liens: ["[[Compter des possibilités]]", "[[Problème du voyageur de commerce]]", "[[TSP à 4 villes par énumération]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
Avec 4 villes :

1. **Ce qu'on choisit** : un ordre de visite des villes.
2. **Formule** : en fixant le départ A, il reste 3 villes à ordonner, soit $3! = 6$ ordres.
3. **Doublons** : chaque tour est compté deux fois (une fois dans chaque sens), donc $6 / 2 = 3$.
4. **Vérification** : ABCDA, ABDCA et ACBDA. Les trois autres ordres sont les mêmes tours dans l'autre sens ✓.
5. **Conclusion** : $(n-1)!/2$ tours en général, ce qui est factoriel.
