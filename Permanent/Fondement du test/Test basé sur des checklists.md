---
type: concept
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Couvrir les conditions de test d'une checklist (questions vérifiables séparément) ; pas d'éléments vérifiables automatiquement, de critères d'entrée ou de sortie, ni d'éléments trop généraux ; à mettre à jour"
liens: ["[[Estimation d'erreurs]]", "[[Test exploratoire]]", "[[Familles de techniques de test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Dans le **test basé sur des checklists**, le testeur conçoit, implémente et exécute des tests pour couvrir les **conditions de test** d'une checklist. Les checklists viennent de l'**expérience**, de ce qui compte pour l'utilisateur, ou de la compréhension des causes d'échec des logiciels.

**Une bonne checklist**
- contient des éléments souvent formulés en **questions**, chacun **vérifiable séparément et directement** ;
- peut porter sur des exigences, des propriétés d'interface, des caractéristiques de qualité (fonctionnel et non fonctionnel, par exemple les 10 heuristiques d'utilisabilité) ;
- ne contient **pas** d'éléments **vérifiables automatiquement**, d'éléments qui relèvent des **critères d'entrée ou de sortie**, ni d'éléments **trop généraux**.

**Évolution** : certains éléments perdent leur efficacité (les développeurs apprennent à éviter ces erreurs) ; il faut en ajouter pour les défauts graves récents et **mettre à jour** la checklist d'après l'analyse des défauts, sans la laisser trop s'allonger.

**En l'absence de cas de test détaillés**, elle donne des lignes directrices et une certaine **cohérence**. Une checklist de haut niveau entraîne de la variabilité : **plus de couverture**, mais **moins de répétabilité**.

**Exemple d'élément valable** : une condition vérifiable par un humain (« les messages d'erreur indiquent-ils comment corriger la saisie ? »). Mauvais éléments : une erreur typique trop générale, un critère de sortie, l'objectif même du test.
