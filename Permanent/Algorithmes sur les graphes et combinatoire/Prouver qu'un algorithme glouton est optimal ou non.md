---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation gloutonne
chapitre: 4
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Non optimal : un seul contre-exemple suffit ; optimal : choix glouton (échange) + sous-structure optimale (absurde), ou preuve directe, par l'absurde, par récurrence"
liens: ["[[Programmation gloutonne]]", "[[Problème du choix d'activités]]", "[[Prouver par contraposée ou par l'absurde]]"]
tags: [agc, methode, hors-cours, revision, piege-qcm]
---
**Pour montrer qu'un glouton n'est PAS optimal** : il suffit d'**un contre-exemple**, une instance où il donne moins bien que l'optimum. Donner l'instance, le résultat du glouton et une meilleure solution. Exemple : un glouton qui cherche les lettres de « taa », une par une, dans « aaatt » trouve le « t » tout à la fin ; plus aucun « a » ne peut suivre et il rend « t », alors que « aa » est une sous-séquence commune plus longue.

**Pour montrer qu'il EST optimal** : il faut le prouver pour **toutes** les instances. Une instance réussie ne prouve rien.

**Étapes de conception d'un glouton optimal**
1. Ramener le problème à un choix qui ne laisse **qu'un seul sous-problème** à résoudre.
2. **Propriété du choix glouton** : prouver qu'il existe toujours une solution optimale qui fait le choix glouton. Technique de l'**échange** : prendre une solution optimale quelconque ; si elle ne contient pas le choix glouton, remplacer un de ses éléments par lui sans la dégrader.
3. **Sous-structure optimale** : prouver qu'après le choix glouton, une solution optimale du sous-problème plus ce choix donne une solution optimale du problème. Souvent **par l'absurde** : si le sous-problème avait une meilleure solution, on construirait une solution du problème meilleure que l'optimum.
4. Écrire l'algorithme (souvent après un **tri** des données).

**Les trois types de preuve**
- **Directe** : une suite de déductions à partir de propriétés vraies.
- **Par l'absurde** : supposer le contraire et arriver à une contradiction. Sac de l'exploratrice (objets de même volume, on veut le sac le plus léger) : si une solution optimale contenait un objet plus lourd qu'un objet laissé de côté, l'échanger allégerait le sac, ce qui est absurde.
- **Par récurrence** : vrai pour la dimension 1, et si c'est vrai pour $n$, c'est vrai pour $n + 1$.
