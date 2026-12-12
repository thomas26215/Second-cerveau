---
type: concept
matiere: Architectures logicielles à objets
theme: Architecture
chapitre: 6
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Client-serveur : rôles asymétriques, centralisation (cohérence, sécurité) mais point unique de défaillance ; pair à pair : tous clients et serveurs, robuste et scalable mais cohérence et sécurité difficiles ; 2 tiers / 3 tiers"
liens: ["[[Architecture logicielle]]", "[[Monolithe et microservices]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
**Client-serveur** : rôles **asymétriques**. Le serveur fournit un service et attend les requêtes ; les clients envoient des requêtes et **ne communiquent pas entre eux**. Exemple : le Web (navigateur et serveur HTTP), une banque, un site de réservation.

| Avantages | Inconvénients |
| --- | --- |
| Centralisation : cohérence, sauvegarde, sécurité | **Point unique de défaillance** |
| Maintenance simple : une mise à jour du serveur profite à tous | Goulot d'étranglement quand les clients sont nombreux |
| Clients légers | Coût d'infrastructure et d'administration |

- **Deux tiers** : le client dialogue directement avec le serveur de données et **contient la logique métier**.
- **Trois tiers** : un **serveur d'application** porte la logique métier entre le client (présentation seulement) et la base. C'est une architecture en couches répartie sur plusieurs machines.

**Pair à pair** (P2P) : tous les nœuds (**pairs**) sont **à la fois clients et serveurs**, sans point central. Exemples : BitTorrent, blockchain, certaines visioconférences.

| Avantages | Inconvénients |
| --- | --- |
| Pas de point unique de défaillance | Sécurité et confiance difficiles (un pair peut être malveillant) |
| Passage à l'échelle naturel : chaque pair apporte des ressources | Cohérence des données difficile (copies, mises à jour concurrentes) |
| Coût réparti entre les participants | Disponibilité dépendante des pairs connectés ; administration difficile |

**Choisir** : réservation ferroviaire ou dossiers patients → client-serveur (données cohérentes, sensibles, centralisées) ; partage de gros fichiers sans budget, messagerie entre téléphones sans Internet → pair à pair. Toujours justifier par **un avantage** et **un inconvénient à surveiller**.
