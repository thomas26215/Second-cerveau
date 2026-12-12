---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation gloutonne
chapitre: 4
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Choix glouton : le meilleur choix local, sans revenir en arrière ; polynomial ; optimal seulement si on le prouve, sinon heuristique"
liens: ["[[Prouver qu'un algorithme glouton est optimal ou non]]", "[[Arbre couvrant de poids minimal]]", "[[Coloration gloutonne d'un graphe]]", "[[Problème du choix d'activités]]", "[[Glouton ou dynamique]]"]
tags: [agc, concept, hors-cours, revision, piege-qcm]
---
Un algorithme est **glouton** s'il construit la solution **choix après choix**, en prenant à chaque fois ce qui optimise l'objectif **dans la situation courante** (choix glouton), sans revenir sur ses choix. Exemple : pour un plus court chemin, prendre l'arête de plus faible poids.

- **Avantage** : des algorithmes simples et **polynomiaux**.
- **Limite** : un choix localement optimal ne donne **pas forcément** une solution globalement optimale. **Seule une preuve** montre qu'un glouton est optimal ([[Prouver qu'un algorithme glouton est optimal ou non]]).
- Quand il n'est pas optimal, le glouton reste utile comme **heuristique** : une solution sous-optimale, mais de meilleure qualité qu'une solution quelconque et vite trouvée (coloration de graphe, voyageur de commerce).
- **Justifier qu'une stratégie est gloutonne** : montrer qu'à chaque étape elle prend le meilleur choix **local** (la lettre suivante, l'activité qui finit le plus tôt, l'arête la plus légère) sans explorer les combinaisons.

| Problème | Glouton optimal ? |
| --- | --- |
| Arbre couvrant de poids minimal (Kruskal, Prim, Borůvka) | oui |
| Choix d'activités par date de fin croissante | oui |
| Choix d'activités par durée ou par date de début | non |
| Coloration minimale d'un graphe | non (problème NP-complet) |
| Plus grande sous-séquence commune | non |
