---
type: concept
matiere: Fondement du test
theme: Gestion des tests
chapitre: 5
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Identifier, contrôler et suivre les produits de test comme éléments de configuration (versions, relations, baselines) ; permet de reproduire des résultats et maintient la traçabilité"
liens: ["[[Traçabilité en test]]", "[[DevOps et test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
En test, la **gestion de la configuration** fournit une discipline pour **identifier, contrôler et suivre** les produits d'activités (plans et stratégies de test, conditions, cas, scripts, résultats, journaux, rapports) comme **éléments de configuration**.

- Pour un élément **complexe** (un **environnement de test**), elle enregistre les éléments qui le composent, leurs **relations** et leurs **versions**.
- Un élément approuvé pour le test devient une **baseline**, modifiable seulement par un **processus formel de contrôle des changements**.
- Elle garde trace des éléments modifiés à chaque nouvelle baseline : on peut **revenir à une baseline** antérieure pour **reproduire** des résultats.

**Elle garantit** : que tous les éléments, y compris les éléments de test, sont **identifiés de façon unique**, **versionnés**, suivis dans leurs changements et **reliés** entre eux (traçabilité) ; que la documentation et les logiciels sont référencés sans ambiguïté dans le testware.

En DevOps, la gestion de configuration automatisée fait partie du pipeline.

**Pièges** : mettre à jour un script de test pour une nouvelle version et garder l'ancienne relève de la **gestion de la configuration** (pas de la traçabilité, qui relie des produits différents) ; un outil de gestion de configuration n'exécute pas de tests, ne calcule pas de couverture, ne gère pas de licences et ne génère pas de données.
