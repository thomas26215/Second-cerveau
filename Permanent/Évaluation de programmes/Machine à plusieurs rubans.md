---
type: concept
matiere: Évaluation de programmes
theme: Modèles de calcul
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "k rubans et k têtes : simulable sur un ruban, au plus quadratiquement plus lent"
liens: ["[[Machine de Turing]]", "[[Machine non déterministe]]", "[[Machine de Turing universelle]]"]
tags: [evalprog, concept]
---
On peut définir des machines avec $k$ rubans et $k$ têtes de lecture. La fonction de transition lit alors $k$ symboles simultanément et déplace chaque tête indépendamment.

**Résultat** : toute machine à plusieurs rubans peut être simulée par une [[Machine de Turing|machine]] à un seul ruban. Elle sera plus lente (au plus quadratiquement), mais elle pourra faire exactement la même chose.
