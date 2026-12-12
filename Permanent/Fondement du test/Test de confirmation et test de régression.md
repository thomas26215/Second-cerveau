---
type: concept
matiere: Fondement du test
theme: Cycle de vie
chapitre: 2
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Confirmation : vérifier qu'un défaut corrigé l'est bien (on rejoue les tests échoués) ; régression : vérifier qu'un changement n'a rien cassé ailleurs (on rejoue les tests réussis), bon candidat à l'automatisation"
liens: ["[[Test et débogage]]", "[[Test de maintenance]]", "[[Bénéfices et risques de l'automatisation des tests]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Deux tests **liés aux changements**, nécessaires à **tous les niveaux** dès qu'un défaut est corrigé ou qu'un changement est fait.

- **Test de confirmation** : confirme qu'un **défaut d'origine a bien été corrigé**. On **réexécute les tests qui avaient échoué** à cause du défaut (et on peut en ajouter pour couvrir les modifications du correctif). Faute de temps, on peut se limiter aux étapes qui reproduisaient la défaillance.
- **Test de régression** : confirme qu'un **changement** (y compris un correctif déjà confirmé, ou une modification de l'environnement) n'a **pas eu d'effet négatif** sur les parties **inchangées**. Une **analyse d'impact** en amont optimise son étendue. Les suites de régression sont rejouées souvent et **grossissent** à chaque itération : ce sont de bons candidats à l'**automatisation**, à démarrer tôt, et elles font partie de l'intégration continue.

**Calculer dans une suite d'exécutions** : dans l'exécution suivante, un test qui avait **échoué** et qu'on rejoue après correction est un test de **confirmation** ; un test qui avait **réussi** et qu'on rejoue est un test de **régression**.

**Pièges** : le test de confirmation concerne le **code modifié**, le test de régression le **code inchangé** ; le test de régression ne vérifie pas que l'environnement opérationnel est resté inchangé ; ce n'est pas l'inverse (on crée des tests de confirmation quand on corrige, des tests de régression quand on modifie).
