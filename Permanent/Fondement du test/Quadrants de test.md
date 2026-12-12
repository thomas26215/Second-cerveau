---
type: concept
matiere: Fondement du test
theme: Gestion des tests
chapitre: 5
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Modèle de Marick : Q1 technologie / soutien à l'équipe (composants, intégration de composants), Q2 métier / soutien (fonctionnels, user stories, prototypes), Q3 métier / critique du produit (exploratoire, utilisabilité, UAT), Q4 technologie / critique (smoke tests, non fonctionnels)"
liens: ["[[Pyramide des tests]]", "[[Niveaux de test]]", "[[Types de test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Les **quadrants de test** (Brian Marick) regroupent niveaux, types, activités, techniques et produits de test en développement **agile**. Ils aident le management à vérifier que tous les types et niveaux utiles sont présents, et à décrire les tests à toutes les parties prenantes.

Deux axes : les tests sont orientés **métier** ou **technologie** ; ils **soutiennent l'équipe** (guident le développement) ou **critiquent le produit** (mesurent son comportement face aux attentes).

| | Soutien à l'équipe | Critique du produit |
| --- | --- | --- |
| **Orientés métier** | **Q2** : tests **fonctionnels**, exemples, tests de **user stories**, prototypes d'expérience utilisateur, tests d'API, simulations ; vérifient les critères d'acceptation ; manuels ou automatisés | **Q3** : test **exploratoire**, test d'**utilisabilité**, **test d'acceptation utilisateur** ; orientés utilisateur, souvent **manuels** |
| **Orientés technologie** | **Q1** : tests de **composants** et d'**intégration de composants** ; **automatisés** et intégrés à l'intégration continue | **Q4** : **smoke tests** et tests **non fonctionnels** (sauf utilisabilité) : performance, charge, sécurité, **fiabilité** ; souvent automatisés |

**Moyen mnémotechnique** : en haut le métier, en bas la technologie ; à gauche on aide à construire, à droite on critique.
