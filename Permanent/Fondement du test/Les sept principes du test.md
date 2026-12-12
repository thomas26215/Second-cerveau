---
type: concept
matiere: Fondement du test
theme: Fondamentaux
chapitre: 1
cours: "[[Fiche de révision - Fondement du test]]"
resume: "1 présence et non absence de défauts, 2 test exhaustif impossible, 3 tester tôt, 4 regroupement des défauts, 5 usure des tests, 6 dépend du contexte, 7 illusion d'absence de défauts"
liens: ["[[Objectifs du test]]", "[[Approche shift left]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
1. **Le test montre la présence de défauts, pas leur absence.** Il réduit la probabilité de défauts non découverts mais ne prouve pas la correction.
2. **Le test exhaustif est impossible**, sauf cas triviaux. On utilise des **techniques de test**, la **priorisation** et le **test basé sur les risques** pour échantillonner (partitions d'équivalence, valeurs limites).
3. **Tester tôt économise du temps et de l'argent.** Un défaut supprimé tôt ne se propage pas dans les produits dérivés (conception, code) ; d'où le test statique et le dynamique dès que possible (*shift left*).
4. **Les défauts se regroupent.** Un petit nombre de composants contient la plupart des défauts (principe de **Pareto**). Les regroupements prévus ou observés guident le test basé sur les risques.
5. **Les tests s'usent.** Répéter les mêmes tests les rend de moins en moins efficaces pour trouver de nouveaux défauts (anciennement « paradoxe du pesticide ») : il faut les modifier ou en écrire de nouveaux. Exception : le test de régression automatisé, dont la répétition est voulue.
6. **Le test dépend du contexte.** Il n'existe pas d'approche universelle.
7. **Illusion d'absence de défauts.** Vérifier le logiciel et corriger beaucoup de défauts ne garantit pas le succès du système : il faut aussi le **valider** (répond-il aux besoins des utilisateurs ?).

**Reconnaître le principe dans un énoncé** : tous les tests passent depuis plusieurs versions sans trouver de défaut → usure des tests ; beaucoup de défauts dans un seul module → regroupement ; « on a corrigé 500 défauts, le produit va réussir » → illusion d'absence de défauts.
