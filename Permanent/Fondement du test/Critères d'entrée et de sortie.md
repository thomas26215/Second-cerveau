---
type: concept
matiere: Fondement du test
theme: Gestion des tests
chapitre: 5
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Entrée : préconditions (ressources, testware, qualité initiale de l'objet) ; sortie : mesures de rigueur (couverture, défauts non résolus, densité de défauts) et d'achèvement (tests exécutés, régression automatisée) ; en Agile, Definition of Ready et Definition of Done"
liens: ["[[Plan de test]]", "[[Pilotage, contrôle et clôture des tests]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
- **Critères d'entrée** : les **préconditions** pour commencer une activité. S'ils ne sont pas remplis, l'activité sera plus difficile, longue, coûteuse et risquée.
- **Critères de sortie** : ce qui doit être atteint pour déclarer une activité **terminée**.

On les définit pour chaque niveau de test ; ils dépendent des objectifs.

| Critères d'entrée typiques | Critères de sortie typiques |
| --- | --- |
| **disponibilité des ressources** : personnes, outils, **environnements**, données de test, budget, temps | **mesures de rigueur** : niveau de **couverture** atteint, nombre de **défauts non résolus**, **densité de défauts** (estimée), nombre de tests échoués |
| **disponibilité du testware** : base de test, **exigences testables**, user stories, cas de test | **critères d'achèvement** : tests planifiés exécutés, test statique fait, défauts trouvés rapportés, **tests de régression automatisés** |
| **qualité initiale** de l'objet de test : tous les **smoke tests** réussis | |

Manquer de **temps ou de budget** peut aussi être un critère de sortie valable, si les parties prenantes ont examiné et **accepté le risque** de livrer sans tester davantage.

**En Agile** : les critères de sortie s'appellent la **Definition of Done** (critères objectifs d'un élément livrable) ; les critères d'entrée d'une story, la **Definition of Ready**.

**Pièges** : environnement de test prêt, ressources disponibles, exigences traduites dans un format testable → **entrée** ; densité de défauts, couverture, régression automatisée → **sortie**.
