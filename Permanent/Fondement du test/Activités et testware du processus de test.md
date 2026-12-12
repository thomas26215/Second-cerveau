---
type: concept
matiere: Fondement du test
theme: Fondamentaux
chapitre: 1
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Planification, pilotage et contrôle, analyse (quoi tester : conditions de test), conception (comment : cas de test, éléments de couverture), implémentation (procédures, données, environnement), exécution, clôture ; le testware de chacune"
liens: ["[[Contexte du processus de test]]", "[[Traçabilité en test]]", "[[Critères d'entrée et de sortie]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Les activités du processus de test sont souvent menées de façon **itérative** ou **en parallèle**, et adaptées au contexte.

| Activité | Ce qu'on y fait | Testware produit |
| --- | --- | --- |
| **Planification** | définir les objectifs de test et l'approche qui les atteint dans les contraintes | plan de test, calendrier, registre des risques, critères d'entrée et de sortie |
| **Pilotage et contrôle** | pilotage : vérifier en continu l'avancement par rapport au plan ; contrôle : prendre les mesures pour atteindre les objectifs | rapports d'avancement, directives de contrôle, informations sur les risques |
| **Analyse** | analyser la **base de test** pour identifier les caractéristiques testables, définir et **prioriser les conditions de test** avec les risques associés ; trouver des défauts dans la base de test. Répond à « **quoi tester ?** » | conditions de test priorisées (critères d'acceptation), rapports de défauts sur la base de test |
| **Conception** | transformer les conditions de test en **cas de test** et autre testware ; identifier les **éléments de couverture** ; définir les **exigences de données de test** ; concevoir l'**environnement de test** (infrastructure, outils). Répond à « **comment tester ?** » | cas de test priorisés, chartes de test, éléments de couverture, exigences de données et d'environnement |
| **Implémentation** | créer ou acquérir le testware nécessaire à l'exécution : **données de test**, **procédures de test** (scripts manuels et automatisés), **suites de test**, **calendrier d'exécution** ; **construire l'environnement** et vérifier sa configuration | procédures, scripts, suites, données de test, calendrier, éléments d'environnement (bouchons, pilotes, simulateurs, virtualisation de services) |
| **Exécution** | lancer les tests selon le calendrier (manuels ou automatisés), comparer résultats réels et attendus, consigner les résultats, analyser les anomalies, **rapporter les défauts** | journaux de test, rapports de défauts |
| **Clôture** | aux jalons (release, fin d'itération, fin de niveau) : défauts non résolus en demandes de changement ou éléments de backlog, archivage du testware utile, arrêt de l'environnement, **leçons apprises** (rétrospective) | rapport de clôture, actions d'amélioration, leçons apprises |

**Pièges** : les **données de test** se créent à l'**implémentation** (pas à la conception, qui n'en définit que les exigences) ; les **conditions de test** relèvent de l'**analyse** ; dériver des éléments de couverture avec une technique relève de la **conception** ; rapporter un défaut relève de l'**exécution** ; estimer l'effort relève de la **planification**.
