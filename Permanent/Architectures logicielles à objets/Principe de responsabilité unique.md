---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Une classe ne doit avoir qu'une seule raison de changer ; violation : Employe qui calcule le salaire, s'enregistre en base et produit un PDF"
liens: ["[[Principes SOLID]]", "[[Code smell]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
**S de SOLID — Single Responsibility Principle (SRP)** : une classe ne devrait avoir **qu'une seule raison de changer**, c'est-à-dire n'être responsable que d'une seule fonctionnalité.

**Pourquoi** : quand une classe fait trop de choses, modifier une de ses responsabilités risque de casser les autres, et elle devient difficile à tester.

**Violation** : une classe `Employe` avec `calculerSalaire()`, `sauvegarderEnBase()` et `genererRapportPDF()`. Elle change si les règles de salaire changent, si la base change ou si le format du rapport change : **trois raisons de changer**.

**Correction** : `Employe` (calcul du salaire), `EmployeRepository` (sauvegarde), `RapportEmploye` (génération du PDF).

Le smell associé est la **grande classe** (God class), corrigée par **Extraire classe**.
