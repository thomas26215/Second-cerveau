---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation gloutonne
chapitre: 4
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Trier les sommets par degré décroissant, donner à chacun la première couleur non utilisée par ses voisins ; rapide mais pas optimal (problème NP-complet)"
liens: ["[[Programmation gloutonne]]", "[[Coloration de graphe]]", "[[Caractérisation des graphes]]"]
tags: [agc, methode, hors-cours, revision, piege-qcm]
---
**Colorier un graphe** : donner une couleur à chaque sommet de sorte que deux voisins n'aient jamais la même. On cherche le **nombre minimal** de couleurs.

**Stratégie gloutonne**
1. Classer les sommets par **degré décroissant**.
2. Fixer un ordre des couleurs (bleu, orange, vert…).
3. Pour chaque sommet dans l'ordre, prendre la **première couleur** de la liste qu'aucun de ses voisins déjà coloriés n'utilise.

**Ce n'est pas optimal** : sur certains graphes, cet algorithme utilise 3 couleurs alors que 2 suffisent (le graphe est biparti). Le problème de la coloration minimale est **NP-complet**, donc aucun glouton polynomial ne le résout exactement (sauf si P = NP).

C'est une **heuristique** : vite calculée, avec en général un nombre de couleurs peu élevé, mais sans garantie d'optimalité. Application : les emplois du temps (deux examens qui partagent des étudiants ne peuvent pas avoir le même créneau).
