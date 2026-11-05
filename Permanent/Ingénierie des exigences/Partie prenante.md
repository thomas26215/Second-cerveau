---
type: concept
matiere: Ingénierie des exigences
theme: Parties prenantes
chapitre: 2
cours: "[[Chapitre 2 - Élicitation des exigences]]"
resume: Définition, 7 profils, client ≠ utilisateur
liens: ["[[Client]]", "[[Identification des parties prenantes]]", "[[Rôles en ingénierie des exigences]]"]
tags: [idex, concept]
---
Une **partie prenante** est une personne, un groupe ou une organisation **affectée** par le résultat d'une action, ou **responsable** de ce résultat. Dans un projet : ceux qui sont activement impliqués, ou qui peuvent être affectés ou influencés, directement ou indirectement.

**Les 7 profils typiques**, regroupés pour les retenir :

| Groupe                                  | Profils                                                                                       |
| --------------------------------------- | --------------------------------------------------------------------------------------------- |
| **Ceux qui commandent et utilisent**    | Clients, utilisateurs finaux                                                                  |
| **Ceux de l'organisation**              | Managers, personnes impliquées dans les processus organisationnels (tout niveau hiérarchique) |
| **Ceux qui construisent**               | Ingénieurs (développement et maintenance du système)                                          |
| **Ceux de l'extérieur et les sachants** | Organismes externes (réglementation), experts métier                                          |

> [!example]- Exemple TGVMAX pour chaque profil
> - **Clients :** la SNCF (direction commerciale) qui commande l'application
> - **Utilisateurs finaux :** les jeunes abonnés de 16 à 27 ans
> - **Managers :** le chef de projet, la direction marketing
> - **Processus organisationnels :** agents en gare, service client, service anti-fraude
> - **Ingénieurs :** développeurs, testeurs, équipe d'exploitation
> - **Organismes externes :** CNIL (données personnelles), autorité des transports
> - **Experts métier :** spécialistes de la tarification ferroviaire

**Repère : client ≠ utilisateur.** Le client paie et commande, l'utilisateur se sert du logiciel. Un acheteur d'une organisation commande un logiciel qu'il n'utilisera jamais.

**Pourquoi c'est important :** les parties prenantes fournissent les exigences **et les limites**. Elles ont souvent des **conflits d'intérêts**, donc des exigences contradictoires : c'est au développeur d'exigences de les résoudre (marketing = activation immédiate, anti-fraude = vérifier les papiers).
