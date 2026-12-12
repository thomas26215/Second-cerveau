---
type: concept
matiere: Architectures logicielles à objets
theme: Architecture
chapitre: 6
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Modèle (données et traitements), Vue (présentation, plusieurs possibles), Contrôleur (synchronise, sans traitement) ; combinaison d'Observateur, Stratégie et Composite"
liens: ["[[Pattern Observateur]]", "[[Pattern Stratégie]]", "[[Pattern Composite]]", "[[Architecture logicielle]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
**MVC** (Modèle-Vue-Contrôleur, 1979) sépare la **présentation** des informations (la vue) de leur **représentation interne** (le modèle) ; un contrôleur assure la cohérence entre les deux. Surtout utilisé pour les interfaces graphiques (Java Swing).

- **Modèle** : la couche métier, le cœur. Il contient les données et fait les traitements ; on peut le consulter ou le mettre à jour, il ne présente rien.
- **Vue** : l'interface utilisateur. Elle présente les résultats du modèle (lecture seule) et capte les actions de l'utilisateur, qu'elle transmet au contrôleur. **Plusieurs vues** sont possibles pour les mêmes données.
- **Contrôleur** : reçoit les événements via la vue, transmet les mises à jour au modèle et dit à la vue de se rafraîchir. Il **n'effectue aucun traitement** et ne modifie aucune donnée lui-même.

**MVC est une combinaison de patterns** (ce n'est pas un pattern du GoF) :
- **Observateur** : la vue s'abonne au modèle et se met à jour quand il change ; le modèle ne connaît pas les vues concrètes ;
- **Stratégie** : la vue délègue la réaction aux actions à un contrôleur **interchangeable** (passer en lecture seule sans modifier la vue) ;
- **Composite** : une vue est composée de sous-vues (fenêtre, panneaux, boutons).

Variantes web : MVP, MVVM ; frameworks Spring MVC, Symfony, Angular.
