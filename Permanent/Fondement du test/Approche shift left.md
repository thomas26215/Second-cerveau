---
type: concept
matiere: Fondement du test
theme: Cycle de vie
chapitre: 2
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Tester plus tôt dans le cycle : revoir les spécifications du point de vue du test, écrire les tests avant le code, intégration et livraison continues, analyse statique avant le test dynamique, non fonctionnel dès les composants"
liens: ["[[Les sept principes du test]]", "[[DevOps et test]]", "[[TDD, ATDD et BDD]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Le **décalage vers la gauche** (*shift left*) consiste à **tester plus tôt** dans le cycle de vie (principe « tester tôt économise du temps et de l'argent »).

**Bonnes pratiques**
- **revoir les spécifications** du point de vue du test (ces revues trouvent ambiguïtés, incomplétudes, incohérences) ;
- **écrire les cas de test avant le code** et exécuter le code dans un harnais de test pendant son écriture (TDD) ;
- utiliser l'**intégration continue**, voire la **livraison continue**, avec un retour rapide et des tests de composants automatisés ;
- faire l'**analyse statique** du code **avant** le test dynamique, ou dans un processus automatisé ;
- faire du **test non fonctionnel** dès le niveau du test de composants quand c'est possible.

Le shift left peut demander plus de formation, d'effort et de coût au début, mais doit faire économiser ensuite ; les parties prenantes doivent en être convaincues.

**Piège** : « créer les scripts de test avant de mettre en place la gestion de la configuration » n'est **pas** du shift left : les scripts de test doivent être sous gestion de configuration.
