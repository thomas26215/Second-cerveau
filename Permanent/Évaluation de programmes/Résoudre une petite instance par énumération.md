---
type: methode
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "Compter les possibilités, les lister, calculer chacune, éliminer celles hors contrainte, garder la meilleure"
liens: ["[[Nombre de candidats du TSP et du sac à dos]]", "[[TSP à 4 villes par énumération]]", "[[Sac à dos à 4 objets par énumération]]", "[[Compter des possibilités]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Compter les possibilités** avec la bonne formule : $(n-1)!/2$ tours pour le TSP, $2^n$ sous-ensembles pour le sac à dos.
2. **Les lister toutes.** Pour le TSP, on fixe la ville de départ et on ne compte pas deux fois le même tour parcouru dans l'autre sens.
3. **Calculer le coût**, ou le poids et la valeur, de chacune.
4. **Éliminer** celles qui ne respectent pas la contrainte (par exemple poids $> W$).
5. **Garder la meilleure.**
