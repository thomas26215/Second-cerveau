---
type: concept
matiere: Fondement du test
theme: Fondamentaux
chapitre: 1
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Le test déclenche des défaillances ou trouve directement des défauts ; le débogage reproduit, diagnostique (cause racine) et corrige ; puis test de confirmation et de régression"
liens: ["[[Objectifs du test]]", "[[Test de confirmation et test de régression]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
- Le **test** peut **déclencher des défaillances** causées par des défauts (test dynamique) ou **trouver directement des défauts** dans l'objet de test (test statique).
- Le **débogage** est l'activité de développement qui **trouve, analyse et corrige** les causes des défaillances.

**Débogage après un test dynamique**
1. **reproduction** de la défaillance ;
2. **diagnostic** : trouver la cause racine ;
3. **correction** de la cause.

Ensuite viennent un **test de confirmation** (le correctif a-t-il résolu le problème ?), de préférence par la personne qui a fait le test initial, puis un **test de régression** (le correctif n'a-t-il rien cassé ailleurs ?).

Quand le test statique trouve un défaut, le débogage consiste simplement à le **supprimer** : il n'y a ni reproduction ni diagnostic, car le test statique trouve directement le défaut sans provoquer de défaillance.
