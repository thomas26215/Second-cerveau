---
type: methode
matiere: Fondement du test
theme: Gestion des tests
chapitre: 5
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Par les risques, par la couverture (dont couverture additionnelle), par les exigences ; les dépendances passent avant les priorités, et la disponibilité des ressources compte"
liens: ["[[Techniques d'estimation des tests]]", "[[Analyse et contrôle des risques produit]]"]
tags: [fdt, methode, hors-cours, revision, piege-qcm]
---
**Stratégies de priorisation des cas de test**
- **basée sur les risques** : l'ordre suit l'analyse des risques ; les tests qui couvrent les **risques les plus importants** passent en premier ;
- **basée sur la couverture** : les tests qui atteignent la **plus forte couverture** (des instructions, par exemple) passent en premier. Variante **couverture additionnelle** : d'abord le test qui couvre le plus, puis à chaque fois celui qui **ajoute** le plus de couverture ;
- **basée sur les exigences** : l'ordre suit les **priorités des exigences**, fixées par les parties prenantes et tracées jusqu'aux tests.

**Contraintes**
- l'ordre par priorité ne marche que **sans dépendances** : si un test prioritaire dépend d'un test moins prioritaire, celui-ci passe **avant** ;
- il faut tenir compte de la **disponibilité des ressources** (outils, environnements, personnes disponibles sur une période).

**Méthode pour un exercice d'ordonnancement**
1. repérer les tests qui doivent passer en premier à cause des **dépendances** (créer un compte avant de se connecter, rechercher avant d'ajouter au panier) ;
2. parmi les tests exécutables, prendre le **plus prioritaire** ;
3. à chaque étape, recalculer les tests devenus exécutables ;
4. un test de faible priorité dont dépend un test prioritaire est **avancé** juste avant lui.
