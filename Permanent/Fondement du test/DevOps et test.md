---
type: concept
matiere: Fondement du test
theme: Cycle de vie
chapitre: 2
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Synergie développement et exploitation ; retour rapide, intégration continue avec tests de composants, environnements stables, régression automatisée ; il faut un pipeline, des outils et des ressources, et le test manuel reste utile"
liens: ["[[Approche shift left]]", "[[Test de confirmation et test de régression]]", "[[Outils de test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
**DevOps** crée une **synergie** entre le développement (test compris) et l'exploitation, avec une culture d'autonomie des équipes, de retour rapide, de chaînes d'outils intégrées et de pratiques comme l'**intégration et la livraison continues** (CI/CD).

**Bénéfices pour le test**
- **retour rapide** sur la qualité du code et sur l'impact des changements ;
- l'intégration continue favorise le **shift left** : les développeurs soumettent du code de qualité **accompagné de tests de composants** et d'analyse statique, qui doivent passer pour entrer dans le build ;
- des processus automatisés (CI/CD) qui facilitent des **environnements de test stables** ;
- une meilleure visibilité des caractéristiques **non fonctionnelles** (performance, fiabilité) ;
- l'automatisation dans le **pipeline de livraison** réduit le test manuel répétitif ;
- le **risque de régression** est réduit grâce à l'ampleur des tests de régression automatisés.

**Risques et défis**
- le **pipeline de livraison** doit être défini et mis en place ;
- les **outils CI/CD** doivent être introduits et maintenus ;
- l'**automatisation** demande des ressources et peut être difficile à établir et à maintenir.

**Piège** : DevOps ne supprime pas le **test manuel**, en particulier du point de vue de l'utilisateur.
