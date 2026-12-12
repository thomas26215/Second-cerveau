---
type: concept
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Anticiper les erreurs, défauts et défaillances à partir de l'expérience (comportement passé, erreurs typiques des développeurs, défaillances d'applications semblables) ; attaques de fautes avec une liste"
liens: ["[[Test exploratoire]]", "[[Test basé sur des checklists]]", "[[Familles de techniques de test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
L'**estimation d'erreurs** anticipe la survenue d'erreurs, de défauts et de défaillances à partir des **connaissances du testeur** :
- comment l'application a fonctionné **dans le passé** ;
- les types d'**erreurs que les développeurs font** souvent et les défauts qui en découlent ;
- les types de **défaillances survenues dans des applications semblables**.

Ces erreurs, défauts et défaillances peuvent concerner : les **entrées** (entrée correcte refusée, paramètre faux ou manquant), les **sorties** (format ou résultat faux), la **logique** (cas oubliés, mauvais opérateur), les **calculs** (mauvais opérande), les **interfaces** (paramètres incompatibles), les **données** (mauvaise initialisation, mauvais type).

**Attaques de fautes** : une mise en œuvre méthodique de l'estimation d'erreurs. Le testeur crée ou récupère une **liste** d'erreurs, de défauts et de défaillances possibles, puis conçoit des tests qui les révèlent ou provoquent les défaillances. Les listes viennent de l'expérience, des données de défauts et de défaillances, ou des connaissances communes sur les causes d'échec des logiciels.

**Pièges** : ce n'est pas une technique réservée aux anciens développeurs, ni une technique d'utilisabilité, ni une duplication du développement.
