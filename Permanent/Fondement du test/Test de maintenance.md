---
type: concept
matiere: Fondement du test
theme: Cycle de vie
chapitre: 2
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Tester les changements d'un système en production (correctifs, évolutions, migration, retrait) et vérifier l'absence de régression ; portée selon le risque et la taille ; analyse d'impact"
liens: ["[[Test de confirmation et test de régression]]", "[[Niveaux de test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
La **maintenance** d'un logiciel en production peut être **corrective**, **adaptative** (changements de l'environnement) ou viser à améliorer les **performances** ou la **maintenabilité**. Elle passe par des livraisons **planifiées** ou **non planifiées** (correctifs à chaud, *hot fixes*).

Le **test de maintenance** évalue le succès du changement et vérifie l'absence de **régression** dans les parties inchangées (la plus grande partie du système). Une **analyse d'impact** peut être faite **avant** le changement pour décider s'il faut le faire.

**Sa portée dépend** : du **niveau de risque** du changement, de la **taille du système** existant, de la **taille du changement**.

**Déclencheurs**
- **modifications** : évolutions planifiées, corrections, correctifs à chaud ;
- **mises à niveau ou migrations** de l'environnement opérationnel (changement de plateforme, avec test de **conversion des données** si des données sont migrées) ;
- **retrait** d'une application en fin de vie : test de l'**archivage** des données si leur conservation est longue, et des procédures de **restauration et de récupération**.
