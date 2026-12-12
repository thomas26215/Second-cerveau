---
type: concept
matiere: Fondement du test
theme: Fondamentaux
chapitre: 1
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Relier base de test, testware, résultats et défauts ; permet d'évaluer la couverture, d'analyser l'impact des changements, d'auditer, et de rendre les rapports compréhensibles (risque résiduel)"
liens: ["[[Activités et testware du processus de test]]", "[[Gestion de la configuration]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
La **traçabilité** relie les éléments de la **base de test** (exigences, risques), le **testware** (conditions et cas de test), les **résultats de test** et les **défauts**.

**Ce qu'elle apporte**
- **évaluer la couverture** : traçabilité entre éléments de la base de test et tests (les critères d'acceptation sont-ils tous couverts ?) ;
- **analyser l'impact des changements** ;
- faciliter les **audits** et la gouvernance ;
- rendre les **rapports de test** compréhensibles : statut de chaque élément de la base de test (exigences testées et réussies, échouées, en attente) ;
- communiquer les aspects techniques aux parties prenantes dans leurs termes ;
- évaluer la qualité du produit, la capacité du processus et l'**avancement du projet par rapport aux objectifs métier**.

**Exemples justes** : traçabilité entre exigences utilisateur et résultats d'exécution → mesure de l'avancement par rapport aux objectifs métier ; traçabilité entre **tous** les risques et les résultats de test → évaluation du **risque résiduel** (les risques sans test réussi).

**Piège** : la traçabilité relie des produits d'activités **différents** ; suivre les versions successives d'un même produit (un script de test) relève de la **gestion de la configuration**.
