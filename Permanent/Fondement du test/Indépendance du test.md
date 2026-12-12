---
type: concept
matiere: Fondement du test
theme: Fondamentaux
chapitre: 1
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Du moins au plus indépendant : l'auteur, un collègue de l'équipe, des testeurs hors de l'équipe, des testeurs hors de l'organisation ; détecte d'autres défaillances mais risque l'isolement et la déresponsabilisation"
liens: ["[[Approche équipe intégrée]]", "[[Compétences du testeur]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Un certain degré d'**indépendance** rend le testeur plus efficace pour trouver des défauts, car l'auteur et le testeur n'ont pas les **mêmes biais cognitifs**. Elle **ne remplace pas** la familiarité : les développeurs trouvent efficacement beaucoup de défauts dans leur propre code.

**Degrés d'indépendance**
1. **aucune** : l'auteur teste son propre produit ;
2. **un peu** : des collègues de la même équipe ;
3. **élevée** : des testeurs hors de l'équipe de l'auteur mais dans l'organisation ;
4. **très élevée** : des testeurs extérieurs à l'organisation.

Pour la plupart des projets, il vaut mieux **plusieurs niveaux d'indépendance** (développeurs pour le test de composants et d'intégration de composants, équipe de test pour le test système et d'intégration de systèmes, représentants métier pour le test d'acceptation).

| Avantages | Inconvénients |
| --- | --- |
| reconnaître d'autres types de défaillances (expériences, points de vue et biais différents) | **isolement** vis-à-vis de l'équipe de développement : manque de collaboration, problèmes de communication, relation conflictuelle |
| vérifier, contester ou **réfuter les hypothèses** des parties prenantes | les développeurs peuvent **perdre le sens de leur responsabilité** pour la qualité |
| | les testeurs indépendants peuvent être vus comme un **goulot d'étranglement** ou accusés des retards |
