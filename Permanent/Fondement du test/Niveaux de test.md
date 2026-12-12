---
type: concept
matiere: Fondement du test
theme: Cycle de vie
chapitre: 2
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Composant, intégration de composants, système, intégration de systèmes, acceptation ; chacun a son objet, ses objectifs, sa base de test, ses défauts typiques et ses responsables"
liens: ["[[Types de test]]", "[[Le test dans le cycle de vie du développement]]", "[[Quadrants de test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Les **niveaux de test** sont des groupes d'activités de test organisés et gérés ensemble, chacun lié à une étape du développement. Ils se distinguent par l'**objet de test**, les **objectifs**, la **base de test**, les **défauts et défaillances** visés, l'**approche et les responsabilités**.

| Niveau | Ce qu'on teste | Points clés |
| --- | --- | --- |
| **Test de composants** (unitaire) | les composants **isolément** | demande souvent des harnais ou frameworks de test unitaire ; fait par les **développeurs** dans leur environnement ; trouve les **erreurs de logique** |
| **Test d'intégration de composants** | les **interfaces et interactions entre composants** (interface utilisateur et base de données) | dépend de la stratégie d'intégration (ascendante, descendante, big-bang) ; trouve les problèmes de **communication entre composants** |
| **Test système** | le comportement et les capacités du **système complet** : tâches de bout en bout et **caractéristiques non fonctionnelles** (sécurité, utilisabilité) | souvent par une **équipe de test indépendante**, à partir des spécifications du système ; base de test : les **règles de gestion** |
| **Test d'intégration de systèmes** | les **interfaces avec d'autres systèmes et services externes** | environnement de test proche de l'environnement opérationnel |
| **Test d'acceptation** | la **validation** et la démonstration que le système est **prêt à être déployé** : il répond aux **besoins métier** de l'utilisateur | idéalement par les **utilisateurs prévus** ; formes : acceptation utilisateur (UAT), opérationnelle, contractuelle et réglementaire, **alpha** (sur le site du développeur) et **bêta** (sur un site externe, par des personnes extérieures à l'organisation) |

**Associer défaillance et niveau** : erreur de logique → composants ; mauvaise communication entre composants → intégration de composants ; règle de gestion non respectée → système ; besoin métier non couvert → acceptation ; échange raté avec un service externe → intégration de systèmes.
