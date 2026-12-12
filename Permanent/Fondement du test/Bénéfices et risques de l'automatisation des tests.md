---
type: concept
matiere: Fondement du test
theme: Outils
chapitre: 6
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Bénéfices : moins de travail répétitif, moins d'erreurs humaines, évaluation objective (couverture), information plus accessible, exécution plus rapide, plus de temps pour concevoir ; risques : attentes irréalistes, mauvaises estimations, dépendance au fournisseur, trop de confiance dans l'outil"
liens: ["[[Outils de test]]", "[[Test de confirmation et test de régression]]", "[[Pyramide des tests]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
**Bénéfices potentiels**
- **gain de temps** sur le travail manuel répétitif (régression, ressaisie des mêmes données, comparaison résultat attendu / réel, vérification des normes de codage) ;
- **moins d'erreurs humaines** grâce à la cohérence et la répétabilité (mêmes tests, même ordre, même fréquence) ;
- **évaluation plus objective** (couverture) et des **mesures trop compliquées** pour un humain (couverture boîte blanche d'un code non trivial) ;
- **accès plus facile à l'information** pour le management et les rapports (statistiques, graphiques, taux de défauts) ;
- **exécution plus rapide** : détection plus tôt, retour plus rapide, mise sur le marché plus rapide ;
- **plus de temps** pour concevoir des tests nouveaux et plus efficaces.

**Risques potentiels**
- **attentes irréalistes** (fonctionnalités, facilité d'usage) ;
- **estimations inexactes** du temps, du coût et de l'effort pour introduire l'outil, **maintenir les scripts** et changer le processus manuel ;
- utiliser l'outil quand le **test manuel** convient mieux ;
- **trop s'appuyer** sur l'outil, en oubliant l'**esprit critique** humain ;
- **dépendance au fournisseur** (faillite, retrait, revente, mauvais support) ;
- logiciel **open source abandonné** ou qui demande des mises à jour fréquentes ;
- outil **incompatible** avec la plateforme de développement ;
- outil qui ne respecte pas les exigences **réglementaires** ou de **sûreté**.

**Pièges** : réduire le test manuel est un **bénéfice**, pas un risque ; un outil ne **partage pas la responsabilité** du test avec son fournisseur ; aucun outil ne génère des cas de test complets à partir du seul code (le code ne dit pas quels sont les résultats attendus).
