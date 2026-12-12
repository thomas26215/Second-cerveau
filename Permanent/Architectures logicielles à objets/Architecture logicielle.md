---
type: concept
matiere: Architectures logicielles à objets
theme: Architecture
chapitre: 6
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Organisation globale d'un système (composants, responsabilités, communication) ; choix les plus coûteux à changer ; guidés par les exigences de qualité"
liens: ["[[Architecture en couches]]", "[[Client-serveur et pair à pair]]", "[[Modèle MVC]]", "[[Injection de dépendances]]"]
tags: [alo, concept, definition, hors-cours, revision]
---
Les design patterns sont des **micro-architectures** : quelques classes pour un problème local. L'**architecture logicielle** est l'échelle au-dessus : l'**organisation globale** d'un système, ses grands composants, leurs responsabilités et leur façon de communiquer.

Ce sont les choix **les plus coûteux à remettre en cause**. Ils sont guidés par les **exigences de qualité** autant que par les fonctionnalités :
- **maintenabilité** : facilité à corriger et faire évoluer ;
- **évolutivité** (scalabilité) : supporter une charge croissante ;
- **disponibilité et tolérance aux pannes** : continuer malgré une défaillance ;
- **sécurité** : protection des données, contrôle des accès ;
- **testabilité et déployabilité**.

On y retrouve les principes de conception : séparation des responsabilités, faible couplage, forte cohésion, dépendance envers des abstractions.
