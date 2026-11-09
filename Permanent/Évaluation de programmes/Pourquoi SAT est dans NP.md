---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Le certificat est une affectation, vérifiée en O(n) ; usages industriels des solveurs"
liens: ["[[Problème SAT]]", "[[Vérificateur et certificat]]", "[[Classe NP]]", "[[Stratégies face à la NP-complétude]]"]
tags: [evalprog, concept, methode]
---
- **Certificat** : une affectation des variables ($p = V$, $q = F$, etc.).
- **Vérification** : on évalue chaque clause. Si toutes sont vraies, l'affectation satisfait la formule. Temps de vérification : $O(n)$ où $n$ est la taille de la formule.

Facile à vérifier, potentiellement difficile à trouver. C'est le cœur de [[Classe NP|$\mathcal{NP}$]].

> [!note] Pause café
> **SAT dans la vraie vie.** Les solveurs SAT modernes ne sont pas que des curiosités théoriques. Ils sont utilisés quotidiennement dans l'industrie :
> - **Vérification de processeurs** : Intel et AMD utilisent des solveurs SAT pour détecter des bugs matériels *avant* la fabrication des puces. Un bug non détecté peut coûter des milliards (cf. le bug Pentium FDIV en 1994).
> - **Planification aérienne** : affecter des équipages, des avions et des créneaux horaires à des milliers de vols sous contraintes se traduit naturellement en un problème SAT.
> - **Bioinformatique** : déterminer la structure 3D de protéines sous contraintes physiques peut être encodé comme une instance SAT.
>
> Le fait que SAT soit $\mathcal{NP}$-complet ne signifie pas qu'il est inutilisable : les solveurs actuels résolvent couramment des instances à **des millions de variables**.
