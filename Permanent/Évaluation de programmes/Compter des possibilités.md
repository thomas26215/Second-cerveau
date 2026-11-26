---
type: methode
matiere: Évaluation de programmes
theme: Outils mathématiques
cours: "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"
td: "5 à 8"
resume: "Identifier ce qu'on choisit, choisir la formule, enlever les doublons, vérifier sur un petit cas, conclure"
liens: ["[[Formules de dénombrement]]", "[[Compter les ensembles stables de taille 2]]", "[[Compter les tours du TSP]]", "[[Résoudre une petite instance par énumération]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Identifier ce qu'on choisit.** Un ordre ? Un sous-ensemble quelconque ? Un sous-ensemble de taille fixée $k$ ?
2. **Choisir la formule.** Un ordre donne $n!$, un sous-ensemble quelconque donne $2^n$, et $k$ éléments parmi $n$ donnent $C(n, k)$.
3. **Enlever les doublons.** Par exemple, pour le TSP, on fixe le départ et on divise par 2 pour le sens de parcours.
4. **Vérifier sur un petit cas** en listant tout à la main.
5. **Conclure** avec la valeur, ou avec l'ordre de grandeur en $O$.
