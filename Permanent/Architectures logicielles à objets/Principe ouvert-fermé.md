---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Ouvert à l'extension, fermé à la modification : ajouter un comportement en écrivant une classe, pas en modifiant un if/else ; souvent par une Stratégie"
liens: ["[[Principes SOLID]]", "[[Pattern Stratégie]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
**O de SOLID — Open/Closed Principle (OCP)** : une classe devrait être **ouverte à l'extension** mais **fermée à la modification**. On doit pouvoir ajouter un comportement sans modifier le code existant.

**Pourquoi** : modifier du code qui fonctionne introduit des risques de régression.

**Violation** : `CalculateurRemise.calculer(typeClient, montant)` avec un `if / else if` sur `"standard"`, `"premium"`, `"vip"`. Chaque nouveau type de client oblige à modifier la classe.

**Correction** : une interface `StrategieRemise { double calculer(double montant); }`, une classe par remise (`RemiseStandard`, `RemisePremium`…), et `CalculateurRemise` qui délègue à la stratégie reçue. Ajouter une remise VIP = écrire `RemiseVip`, sans toucher au calculateur. C'est le pattern **Stratégie**.

Le smell associé est le **switch sur un type**, corrigé par **Remplacer le conditionnel par du polymorphisme**.
