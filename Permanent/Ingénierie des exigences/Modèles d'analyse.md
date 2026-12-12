---
type: concept
matiere: Ingénierie des exigences
theme: Modélisation
chapitre: 3
cours: "[[Chapitre 3 - Développement des exigences]]"
resume: "Trois modèles : d'exigences (domaine du problème, BPMN, tôt), de solution (structures fonctionnelles, spécification technique, base du développement et du test), conceptuel (entités et relations) ; vues et diagrammes par méthode d'analyse"
liens: ["[[Modélisation des exigences et de la solution]]", "[[Diagrammes UML]]", "[[SysML]]", "[[Notation BPMN]]"]
tags: [idex, concept, piege-qcm]
---
🎯 La description de la solution se fait à l'aide de **trois principaux modèles d'analyse**, développés avec des méthodes d'analyse adaptées :

| Modèle | Rôle |
| --- | --- |
| **Modèle d'exigences** | décrit le **domaine du problème** ; souvent une spécification **non formelle** avec des notations de modélisation métier (**BPMN**) ; conçu **tôt** ; sert à l'analyse des exigences, à l'**estimation de charge**, et de base au modèle de solution |
| **Modèle de solution** | comprend les **structures fonctionnelles** (algorithmes, procédures, workflows) ; **plus détaillé** que le modèle d'exigences, il inclut la **spécification technique** des exigences ; base du modèle de conception, du **développement et du test** ; décrit le domaine de la solution sous plusieurs points de vue et fixe la forme d'implémentation des exigences fonctionnelles et non fonctionnelles |
| **Modèle conceptuel** (modèle de domaine) | représente les **concepts** (entités) et leurs **relations** |

**Perspectives** (vues) applicables au problème ou à la solution : **vue utilisateur** (cas d'utilisation), **vue logique** (à partir des exigences fonctionnelles), **vue processus**, **vue d'implémentation**, **vue installation**. Pour une vue globale, on combine plusieurs perspectives.

| Méthode d'analyse | Modèle d'analyse (diagramme) |
| --- | --- |
| Analyse de contexte | diagramme de contexte ; diagramme de déploiement (UML) |
| Analyse logique | décomposition fonctionnelle ; diagramme des exigences (SysML) |
| Analyse de décision | diagramme état / transition (UML) |
| Analyse de données | diagramme entité-relation (ERM) ; diagramme de classes (UML) |
| Analyse de cas d'utilisation | diagramme de cas d'utilisation (UML) |
| Analyse de flux de processus | diagramme de processus métier (BPMN) ; diagramme d'activités (UML) ; diagramme de communication (UML) |

Notations principales : **UML**, **SysML**, **BPMN**, complétées par le **maquettage / prototypage** des interfaces utilisateurs.
