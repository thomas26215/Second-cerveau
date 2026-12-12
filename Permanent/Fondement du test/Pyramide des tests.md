---
type: concept
matiere: Fondement du test
theme: Gestion des tests
chapitre: 5
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Modèle des couches de tests : en bas, beaucoup de petits tests isolés et rapides (unitaires) ; en haut, peu de tests de bout en bout lents ; guide l'automatisation et la répartition de l'effort"
liens: ["[[Quadrants de test]]", "[[Niveaux de test]]", "[[Bénéfices et risques de l'automatisation des tests]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
La **pyramide des tests** montre que les tests ont des **granularités** différentes ; elle guide l'**automatisation** et la **répartition de l'effort** de test.

- Plus on monte, plus la **granularité**, l'**isolation** et la **rapidité d'exécution** diminuent.
- **En bas** : des tests **petits, isolés, rapides**, qui vérifient une petite partie des fonctionnalités : il en faut **beaucoup** pour une couverture raisonnable.
- **En haut** : des tests **complexes, de haut niveau, de bout en bout**, plus **lents**, qui vérifient une grande partie des fonctionnalités : il en faut **peu**.

Le nombre et le nom des couches varient : le modèle d'origine (Cohn, 2009) a « tests unitaires », « tests de service », « tests d'interface utilisateur » ; un autre modèle courant a tests unitaires (composants), tests d'intégration (de composants), tests de bout en bout.
