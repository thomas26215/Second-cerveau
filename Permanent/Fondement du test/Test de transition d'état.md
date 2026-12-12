---
type: methode
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "États, transitions « événement [garde] / action », table d'états (cases vides = transitions invalides) ; couvertures : tous les états < transitions valides (0-switch) < toutes les transitions"
liens: ["[[Familles de techniques de test]]", "[[Test par tables de décision]]"]
tags: [fdt, methode, hors-cours, revision, piege-qcm]
---
Un **diagramme d'états** modélise le comportement par ses **états** et ses **transitions** valides. Une transition est déclenchée par un **événement**, éventuellement qualifié par une **condition de garde**, et peut produire une **action** : syntaxe `événement [garde] / action`.

Une **table d'états** est équivalente : **lignes = états**, **colonnes = événements** (avec gardes), cases = état cible et action. Contrairement au diagramme, elle montre **explicitement les transitions invalides** (**cases vides**).

Un cas de test est une **suite d'événements** qui produit une suite de changements d'état ; un cas couvre en général **plusieurs transitions**.

| Couverture | Éléments de couverture | Remarques |
| --- | --- | --- |
| **Tous les états** | les états | la plus faible : souvent atteinte sans exercer toutes les transitions |
| **Transitions valides** (couverture **0-switch**) | chaque transition valide | la plus utilisée ; 100 % garantit 100 % des états |
| **Toutes les transitions** | toutes les transitions de la table, valides et invalides | on exerce les valides et on **tente** les invalides, **une invalide par cas de test** (pour éviter le masquage de défauts) ; 100 % garantit les deux autres ; minimum pour les logiciels critiques |

**Calculer le nombre minimal de cas** : repérer les transitions qui ne peuvent pas être dans le même cas (deux transitions qui partent du même état initial, deux qui mènent à l'état final) ; leur nombre donne un minimum de cas de test.

**Piège** : une suite d'événements qui déclenche une transition **impossible** depuis l'état courant rend le test **infaisable** (par exemple « Ajouter » quand le stock est plein).
