---
type: concept
matiere: Fondement du test
theme: Test statique
chapitre: 3
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Tester un produit d'activités sans exécuter le code, par revue (manuelle) ou analyse statique (outillée) ; trouve des défauts tôt, y compris du code inatteignable ; complète le test dynamique"
liens: ["[[Processus de revue]]", "[[Types de revues]]", "[[Erreur, défaut, défaillance et cause racine]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
- **Test dynamique** : nécessite l'**exécution** du logiciel ; il détecte des **défaillances**.
- **Test statique** : examine un produit d'activités **sans exécuter le code** ; il détecte directement des **défauts**. Deux formes :
  - la **revue** : évaluation **manuelle** par une ou plusieurs personnes ;
  - l'**analyse statique** : évaluation **outillée**, sans exécution, selon la forme, la structure, le contenu ou la documentation. Elle s'applique aux produits à structure formelle (code, modèles) et aux textes en langage naturel (orthographe, grammaire, lisibilité des exigences). Elle ne demande **aucun cas de test** et peu d'effort.

**Produits examinables** : presque tous, si les participants savent les lire : spécifications et exigences, épics, user stories et critères d'acceptation, architecture et conception, **code**, **testware** (plans, cas, procédures, scripts de test), guides utilisateur, pages web, contrats, plans de projet, budgets, modèles. **Ne conviennent pas** : ce qui est difficile à interpréter par un humain, et ce qui ne doit pas être analysé par des outils (code exécutable d'un tiers, pour des raisons juridiques).

**Valeur du test statique**
- évaluer la qualité des produits d'activités et **construire la confiance** (les exigences décrivent-elles les vrais besoins ?) ;
- **détecter les défauts tôt**, avant le test dynamique : ils coûtent beaucoup moins cher à corriger ;
- **améliorer la communication** entre parties prenantes ;
- trouver des défauts **inaccessibles au test dynamique** : **code inatteignable**, produits non exécutables ;
- coûts de mise en œuvre compensés par moins de défauts, moins d'effort de développement et plus de productivité.

**Défauts plus faciles à trouver en statique** : défauts des exigences (incohérences, ambiguïtés, contradictions, omissions, inexactitudes, redondances) ; défauts du code (variables non définies, déclarées mais jamais utilisées, **code inatteignable**, code dupliqué) ; écarts aux normes de codage ; spécifications d'interface incorrectes (unités différentes entre appelant et appelé) ; lacunes de **traçabilité** ou de couverture de la base de test.

**Pièges** : un bon test statique ne dispense **pas** du test dynamique, ils sont **complémentaires** ; des temps de réponse trop longs se trouvent en **dynamique** ; « gérer les défauts coûte moins cher plus tard » est faux.
