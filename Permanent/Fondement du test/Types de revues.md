---
type: concept
matiere: Fondement du test
theme: Test statique
chapitre: 3
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Revue informelle, relecture technique (dirigée par l'auteur), revue technique (pairs, modérateur, consensus), inspection (la plus formelle, modérateur formé, métriques, maximum d'anomalies)"
liens: ["[[Processus de revue]]", "[[Rôles dans une revue]]", "[[Facteurs de réussite des revues]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Le niveau de formalité dépend du cycle de vie, de la maturité du processus, de la **criticité** et de la complexité du produit, des exigences **légales ou réglementaires** et du besoin d'**audit**. Un même produit peut passer par plusieurs revues (une informelle, puis une inspection).

| | Revue informelle | Relecture technique (*walkthrough*) | Revue technique | Inspection |
| --- | --- | --- | --- | --- |
| Formalité | la moins formelle | | | **la plus formelle** |
| Objectif principal | **détecter des anomalies** | **évaluer la qualité, construire la confiance**, former les réviseurs, obtenir un consensus, générer des idées, motiver l'auteur, détecter des anomalies | **obtenir un consensus et prendre des décisions** sur un problème technique ; détecter des anomalies, évaluer la qualité | **trouver le maximum d'anomalies** ; évaluer la qualité, améliorer le processus |
| Dirigée par | — | **l'auteur** | un **modérateur** | un **modérateur formé** |
| Processus | aucun défini | | | **processus générique complet** |
| Préparation individuelle | facultative | facultative | requise | **requise** |
| Documentation | facultative | | | **requise** ; **métriques** collectées pour améliorer le cycle de vie |
| Participants | collègues de l'auteur (*buddy review*) | | pairs techniques | pairs, experts |

**Raisonner sur un énoncé**
- il existe un **scribe** → pas une revue informelle ;
- la réunion est **dirigée par l'auteur** → pas une inspection (et rarement une revue technique) → **relecture technique** ;
- objectif « **évaluer la qualité** » → relecture technique ;
- tous les types peuvent avoir des réviseurs individuels et produire un rapport de revue (facultatif pour l'informelle).

**Piège** : la principale différence entre relecture technique et inspection : la relecture technique est **dirigée par l'auteur**, l'inspection par un **modérateur formé** ; l'auteur est présent dans les deux.
