---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Examen
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Objets interdits, algorithme sans commentaires, glouton déclaré optimal sans preuve, Dijkstra avec poids négatifs, oubli de la constante de l'objectif, mauvaise variable entrante"
liens: ["[[Réussir l'examen d'AGC]]", "[[Objets algorithmiques autorisés en AGC]]", "[[Méthode du simplexe]]", "[[Prouver qu'un algorithme glouton est optimal ou non]]"]
tags: [agc, concept, hors-cours, revision, piege-qcm]
---
- **Utiliser un objet non autorisé** (ensemble, file de priorité, tri tout fait, dictionnaire) : seuls Liste, File et Pile sont permis.
- **Écrire un algorithme sans l'expliquer ni le commenter** : « Donner l'algorithme » demande les deux.
- **Confondre « Proposer une solution » et « Donner l'algorithme »** : la première attend des phrases, pas de code.
- **Déclarer un glouton optimal parce qu'il marche sur un exemple** : un exemple ne prouve rien ; un contre-exemple suffit pour le réfuter.
- **Oublier les cas de base** d'une récurrence de programmation dynamique, ou l'ordre de remplissage du tableau.
- **Récurrence sans montrer le recalcul** : la question « montrer que l'application directe recalcule la même case » attend un petit arbre d'appels.
- **Dijkstra avec des poids négatifs** : il faut Bellman-Ford.
- **Simplexe** : faire entrer une variable qui n'a pas le plus grand coefficient positif, prendre une contrainte qui ne limite pas (coefficient positif), oublier de substituer dans **toutes** les équations, perdre la **constante** de l'objectif après une réduction.
- **Méthode graphique** : se tromper de demi-plan (tester l'origine), oublier les contraintes de positivité, ne pas calculer $z$ aux sommets pour vérifier.
- **Confondre** chemin (orienté) et chaîne (non orienté), connexe et fortement connexe, eulérien (arêtes) et hamiltonien (sommets).
- **Liste indexée à partir de 1** : les indices des listes commencent à 0.
