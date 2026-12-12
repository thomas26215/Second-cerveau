---
type: concept
matiere: Architectures logicielles à objets
theme: Architecture
chapitre: 6
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Présentation, métier, accès aux données ; chaque couche ne dépend que de celle du dessous ; la couche métier définit l'interface du repository (inversion des dépendances) ; pas de règle métier dans le contrôleur"
liens: ["[[Architecture logicielle]]", "[[Principe d'inversion des dépendances]]", "[[Injection de dépendances]]", "[[Pattern Façade]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
Le système est organisé en **niveaux superposés** ; chaque couche a une responsabilité précise et **ne dépend que de la couche immédiatement en dessous**.
- **Présentation** : interface utilisateur (pages web, écrans, API REST). Elle affiche et transmet les actions, **sans règle métier**.
- **Métier** (domaine, services) : les **règles de gestion**, le cœur du système.
- **Accès aux données** (persistance) : base de données, fichiers, services externes.

**Point clé** : la couche métier ne dépend pas d'une base concrète mais d'une interface (`ClientRepository`) **qu'elle définit elle-même** et que la couche données implémente (`ClientRepositorySql`). C'est l'**inversion des dépendances** : on peut tester le service avec un faux repository en mémoire.

| Avantages | Inconvénients |
| --- | --- |
| Séparation claire des responsabilités | Couches « passe-plat » qui ne font que transmettre |
| Une couche se remplace sans toucher aux autres | Une évolution fonctionnelle traverse souvent toutes les couches |
| Chaque couche se teste et se développe séparément | Si la présentation accède directement aux données, le couplage revient |

**Erreur fréquente** : une règle métier dans la présentation (un calcul de remise ou un âge minimum dans un contrôleur) ou dans les données (procédure stockée). Elle sera dupliquée dès qu'une deuxième interface (application mobile) apparaîtra.

**Corriger un contrôleur qui fait tout** (règle d'âge + connexion JDBC + INSERT) : un `ServiceInscription` (métier, constante `AGE_MINIMUM`), une interface `UtilisateurRepository` définie côté métier, une classe `UtilisateurRepositorySql` qui l'implémente (et ferme sa connexion), et un contrôleur qui ne fait qu'appeler le service, tous reliés par **injection par constructeur**.
