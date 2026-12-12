---
type: concept
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Force : toute l'implémentation est prise en compte, même si la spécification est floue ; mesure objective de la couverture ; utilisable en revue ; faiblesse : ne trouve pas les exigences non implémentées"
liens: ["[[Test et couverture des instructions]]", "[[Test et couverture des branches]]", "[[Familles de techniques de test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
**Force** : **toute l'implémentation** est prise en compte, ce qui aide à trouver des défauts même quand la spécification est **vague, obsolète ou incomplète**.

**Faiblesse** : si le logiciel **n'implémente pas** une exigence, le test boîte blanche ne trouve pas ce **défaut d'omission**, car il ne repose que sur la structure, pas sur la spécification.

**Autres atouts**
- utilisable en **test statique** (exécution à blanc du code, revue de code pas encore exécutable, de pseudo-code ou de logique modélisable par un graphe de flot de contrôle) ;
- le seul test boîte noire ne mesure **pas** la couverture réelle du code ; les mesures boîte blanche donnent une **mesure objective** de la couverture et l'information nécessaire pour **ajouter des tests** qui l'augmentent, d'où plus de confiance dans le code.

**Piège** : « le test boîte blanche ne peut pas identifier une implémentation manquante » est **vrai** ; c'est sa faiblesse.
