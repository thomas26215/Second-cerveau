---
type: concept
matiere: Fondement du test
theme: Fondamentaux
chapitre: 1
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Évaluer les produits d'activités, déclencher des défaillances et trouver des défauts, réduire le risque, vérifier, valider, informer, renforcer la confiance ; jamais prouver l'absence de défauts"
liens: ["[[Test et débogage]]", "[[Les sept principes du test]]", "[[Vérification et validation]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Le test logiciel est un ensemble d'activités pour **découvrir des défauts** et **évaluer la qualité** des produits d'activités logiciels. Il comprend la **vérification** (l'objet respecte-t-il les exigences spécifiées ?) et la **validation** (répond-il aux besoins des utilisateurs et des parties prenantes dans son environnement ?). Il peut être **dynamique** (exécution du logiciel) ou **statique** (sans exécution : revues, analyse statique).

**Objectifs typiques du test**
- évaluer les produits d'activités (exigences, user stories, conception, code) ;
- **déclencher des défaillances et trouver des défauts** ;
- assurer la **couverture** requise de l'objet de test ;
- **réduire le niveau de risque** d'une qualité logicielle insuffisante ;
- vérifier que les exigences spécifiées sont satisfaites ;
- vérifier la conformité aux exigences contractuelles, légales et réglementaires ;
- **fournir des informations** aux parties prenantes pour qu'elles décident en connaissance de cause ;
- **renforcer la confiance** dans la qualité de l'objet de test ;
- valider que l'objet est complet et fonctionne comme attendu.

Les objectifs varient selon le contexte : produit testé, niveau de test, risques, cycle de vie, facteurs métier (structure de l'entreprise, concurrence, délai de mise sur le marché).

**Piège** : un objectif qui commence par « **prouver** » (qu'il n'y a plus de défaut, qu'il n'y aura pas de défaillance, que toutes les combinaisons sont testées) est **faux** : le test montre la présence de défauts, pas leur absence, et le test exhaustif est impossible.
