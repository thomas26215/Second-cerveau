---
type: exemple
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "Certificat : un ordre de visite ou un sous-ensemble d'objets, vérifié en O(n)"
liens: ["[[Montrer qu'un problème est dans NP]]", "[[Problème du voyageur de commerce]]", "[[Problème du sac à dos]]"]
tags: [evalprog, exemple, hors-cours, revision]
---
| Étape | TSP décisionnel (tour de coût $\leq k$ ?) | Sac à dos décisionnel (valeur $\geq V$ et poids $\leq W$ ?) |
| --- | --- | --- |
| 1. Certificat | un ordre de visite des $n$ villes | un sous-ensemble d'objets |
| 2. Taille | $O(n)$ | $O(n)$ |
| 3. Vérification | chaque ville apparaît une fois, puis on additionne les distances et on compare à $k$ | on additionne les poids ($\leq W$ ?) et les valeurs ($\geq V$ ?) |
| 4. Complexité | $O(n)$ | $O(n)$ |
| 5. Conclusion | dans NP | dans NP |
