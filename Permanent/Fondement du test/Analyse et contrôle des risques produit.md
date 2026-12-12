---
type: concept
matiere: Fondement du test
theme: Gestion des tests
chapitre: 5
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Analyse : identification puis évaluation (probabilité, impact, niveau, quantitative ou qualitative par matrice) qui oriente la portée, les niveaux, les techniques et l'effort ; contrôle : atténuation (par le test) et surveillance ; réponses : atténuer, accepter, transférer, plan de contingence"
liens: ["[[Risque en test]]", "[[Priorisation des cas de test]]", "[[Traçabilité en test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
**Analyse des risques produit** : faire prendre conscience des risques pour **concentrer l'effort de test** et minimiser le **risque résiduel**. Elle commence idéalement **tôt**.
1. **Identification** : établir une liste complète de risques (brainstorming, ateliers, entretiens, diagrammes de cause à effet).
2. **Évaluation** : catégoriser les risques, déterminer **probabilité, impact et niveau**, les prioriser, proposer des traitements. Approche **quantitative** (niveau = probabilité × impact), **qualitative** (matrice de risques) ou mixte.

**Ses résultats servent à** : déterminer la **portée** du test, les **niveaux** et **types** de test, les **techniques** et la **couverture** visée, **estimer l'effort**, **prioriser** pour trouver tôt les défauts critiques, et décider d'éventuelles activités hors test pour réduire le risque.

**Contrôle des risques produit**
- **atténuation** : mettre en œuvre les actions proposées pour réduire le niveau de risque ;
- **surveillance** : vérifier l'efficacité des actions, affiner l'évaluation, repérer les **risques émergents**.

**Réponses possibles à un risque analysé**
- **atténuation par le test** ;
- **acceptation** du risque (souvent pour ce qu'on ne maîtrise pas : les goûts des consommateurs) ;
- **transfert** du risque (une assurance contre l'inondation de la salle des serveurs) ;
- **plan de contingence** (plan B si le risque survient).

**Atténuer par le test** : choisir des testeurs à l'expérience adaptée, un niveau d'**indépendance** suffisant, faire des **revues** et de l'**analyse statique**, choisir les **techniques et niveaux de couverture**, les **types de test** qui visent les caractéristiques touchées, faire du test dynamique dont le **test de régression**.

**Associer** : temps de réponse longs → test de performance ; rapports faux au-delà d'un certain âge → problème de borne, **analyse des valeurs limites**.
