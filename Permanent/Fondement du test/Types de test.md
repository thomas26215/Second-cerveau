---
type: concept
matiere: Fondement du test
theme: Cycle de vie
chapitre: 2
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Fonctionnel (quoi), non fonctionnel (comment, ISO 25010), boîte noire (spécifications), boîte blanche (structure) ; tous applicables à tous les niveaux"
liens: ["[[Niveaux de test]]", "[[Test de confirmation et test de régression]]", "[[ISO 25010]]", "[[Familles de techniques de test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Les **types de test** sont des groupes d'activités liés à des caractéristiques de qualité précises. **Tous peuvent s'appliquer à tous les niveaux de test**, avec des bases et des objectifs différents.

- **Test fonctionnel** : évalue les fonctions, **ce que** le système doit faire. Objectifs : **complétude, exactitude et pertinence fonctionnelles**.
- **Test non fonctionnel** : évalue les attributs autres que les fonctions, **comment** le système se comporte. Caractéristiques de l'**ISO 25010** : efficacité des performances, compatibilité, utilisabilité, fiabilité, sécurité, maintenabilité, portabilité (et sûreté). Il peut et devrait commencer tôt ; certains tests (utilisabilité) se font de préférence sur le système complet dans un environnement représentatif.
- **Test boîte noire** (basé sur les spécifications) : tests tirés d'une documentation **extérieure** à l'objet de test ; objectif : vérifier le comportement **par rapport aux spécifications**.
- **Test boîte blanche** (basé sur la structure) : tests tirés de l'**implémentation ou de la structure interne** (code, architecture, flux de travail, flux de données) ; objectif : **couvrir la structure** sous-jacente à un niveau acceptable.

**Pièges** : les tests **liés aux changements** (confirmation et régression) ne sont pas un type parmi les quatre ci-dessus ; le test de **fiabilité** est non fonctionnel ; un test de temps de réponse est un test de **performance** (non fonctionnel).
