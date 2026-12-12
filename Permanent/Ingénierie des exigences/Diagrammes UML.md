---
type: concept
matiere: Ingénierie des exigences
theme: Modélisation
chapitre: 3
cours: "[[Chapitre 3 - Développement des exigences]]"
resume: "Standard de l'OMG le plus utilisé pour modéliser une solution logicielle ; diagrammes de comportement (activités, cas d'utilisation, états-transitions, temps, séquence, communication, global d'interactions) et de structure (classes, objets, packages, composants, déploiement, structure composite, profils)"
liens: ["[[Modèles d'analyse]]", "[[SysML]]", "[[Modèles graphiques]]"]
tags: [idex, concept, piege-qcm]
---
**UML** (*Unified Modeling Language*), de l'**OMG**, est le standard le plus utilisé pour modéliser une solution logicielle : une **notation unifiée pour l'analyse et la conception**. Ses diagrammes se divisent en diagrammes de **comportement** (caractéristiques comportementales du système) et de **structure** (éléments structurels d'un système ou d'une fonction). Les diagrammes d'**interactions**, parfois présentés à part, sont rangés ici dans les diagrammes de comportement.

**Diagrammes de comportement**

| Diagramme | Application |
| --- | --- |
| **Activités** | modélise les comportements et leur enchaînement dans un flux global ; **processus métier** ; décrit le **flux de travail** |
| **Cas d'utilisation** | capture les cas d'utilisation et les relations entre **acteurs** et système ; décrit les **exigences fonctionnelles**, les interactions aux frontières du système et sa réponse ; deux niveaux : abstrait (cas d'utilisation métier) et système |
| **États-transitions** | montre comment un élément passe d'un **état** à l'autre selon des déclencheurs et des **gardes** (distributeur de boissons) |
| **Temps** | comportement d'objets sur une **échelle de temps** ; objets qui changent d'état et interagissent dans le temps |
| **Séquence** | comportement en **étapes séquentielles dans le temps** ; flux de travail, passage de messages, coopération des éléments |
| **Communication** | interactions entre éléments à l'exécution, relations entre objets ; comportement dynamique d'un cas d'utilisation |
| **Global d'interactions** | coopération entre d'autres diagrammes d'interactions pour un flux de contrôle |

**Diagrammes de structure**

| Diagramme | Application |
| --- | --- |
| **Classes** | structure logique : classes, objets, attributs, comportements ; modélisation des **données** |
| **Objets** | **instances** de classes et leurs relations à un instant donné |
| **Packages** | organisation des éléments en packages et leurs **dépendances** ; peut organiser les exigences par type ou niveau d'abstraction |
| **Composants** | parties logicielles du système, leur organisation et dépendances |
| **Déploiement** | aspect **physique** : architecture d'exécution, distribution des composants |
| **Structure composite** | collaboration interne des classes, interfaces et composants pour une fonctionnalité |
| **Profils** | adapter le méta-modèle UML à une plateforme (J2EE, .NET) ou un domaine (temps réel, processus métier) |
