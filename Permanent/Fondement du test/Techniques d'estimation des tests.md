---
type: methode
matiere: Fondement du test
theme: Gestion des tests
chapitre: 5
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Ratios et extrapolation (métriques), Wideband Delphi et planning poker (experts), estimation à trois points E = (a + 4m + b) / 6 et écart-type (b − a) / 6"
liens: ["[[Plan de test]]", "[[Contribution du testeur à la planification agile]]"]
tags: [fdt, methode, hors-cours, revision, formule, piege-qcm]
---
L'**estimation** prédit l'effort de test ; elle repose sur des hypothèses et comporte une erreur. Mieux vaut estimer de **petites tâches**.

**Techniques basées sur des métriques**
- **Ratios** : des chiffres de projets précédents de l'organisation donnent des ratios « standard ». Si le test a coûté en moyenne 10 % du développement, un développement estimé à 800 000 € donne un test estimé à **80 000 €**. Autre forme : un ratio développement / test de 3:2.
- **Extrapolation** : on mesure le plus tôt possible dans le projet en cours, puis on extrapole (modèle mathématique). Très adaptée aux cycles itératifs : l'effort de la prochaine itération = moyenne des trois dernières.

**Techniques basées sur des experts**
- **Wideband Delphi** : chaque expert estime **seul** ; si les écarts dépassent les bornes convenues, ils en discutent, puis chacun réestime seul ; on recommence jusqu'au **consensus**. Le **planning poker** en est une variante agile (cartes numérotées).
- **Estimation à trois points** : optimiste $a$, la plus probable $m$, pessimiste $b$.

$$E = \frac{a + 4m + b}{6} \qquad SD = \frac{b - a}{6}$$

**Exemples**
- $a = 6$, $m = 9$, $b = 18$ personnes-heures : $E = (6 + 36 + 18) / 6 = 10$, $SD = (18 - 6) / 6 = 2$ ; estimation : $10 \pm 2$, entre 8 et 12.
- $a = 2$, $m = 11$, $b = 14$ : $E = (2 + 44 + 14) / 6 = 10$.

**Piège** : le poids 4 va sur la valeur **la plus probable**, pas sur l'optimiste.
