---
type: methode
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Atelier de spécification sur la story et ses critères, puis cas de test écrits avant l'implémentation : d'abord positifs, puis négatifs, puis non fonctionnels ; compréhensibles par les parties prenantes ; deviennent des exigences exécutables"
liens: ["[[TDD, ATDD et BDD]]", "[[User stories collaboratives et critères d'acceptation]]"]
tags: [fdt, methode, hors-cours, revision, piege-qcm]
---
L'**ATDD** est une approche **test-first** : les cas de test sont créés **avant d'implémenter** la user story, par des membres d'équipe aux **perspectives différentes** (clients, développeurs, testeurs). Ils peuvent être manuels ou automatisés.

**Étapes**
1. **Atelier de spécification** : la story et ses critères d'acceptation (s'ils n'existent pas encore) sont analysés, discutés et écrits ; les incomplétudes, ambiguïtés et défauts de la story sont résolus.
2. **Création des cas de test**, par l'équipe ou par le testeur, à partir des critères d'acceptation ; ce sont des **exemples** du fonctionnement attendu (les termes « exemple » et « test » s'emploient l'un pour l'autre). On peut y appliquer des techniques (partitions, valeurs limites, tables de décision).
   - d'abord les tests **positifs** (comportement correct, sans exception ni erreur) ;
   - puis les tests **négatifs** ;
   - enfin les caractéristiques **non fonctionnelles** (performance, utilisabilité).

**Règles d'écriture**
- les tests sont **compréhensibles par les parties prenantes** : phrases en langage naturel avec préconditions, entrées et postconditions ;
- ils couvrent **toutes** les caractéristiques de la story **sans aller au-delà** ;
- deux cas de test ne décrivent pas la même caractéristique.

Écrits dans un format reconnu par un framework d'automatisation, les tests sont automatisés par les développeurs pendant l'implémentation : les tests d'acceptation deviennent des **exigences exécutables**.
