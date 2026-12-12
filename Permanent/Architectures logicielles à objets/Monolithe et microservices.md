---
type: concept
matiere: Architectures logicielles à objets
theme: Architecture
chapitre: 6
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Monolithe : déployé d'un bloc ; microservices : petits services indépendants par domaine, chacun sa base, déploiement séparé mais complexité des systèmes distribués"
liens: ["[[Client-serveur et pair à pair]]", "[[Architecture en couches]]"]
tags: [alo, concept, hors-cours, revision]
---
- **Monolithe** : application déployée **d'un seul bloc**, même si elle est organisée en couches.
- **Microservices** : l'application est découpée en **petits services indépendants**, chacun responsable d'un domaine métier (catalogue, commandes, paiement), avec **sa propre base de données**, communiquant par le réseau (API REST, messages).

**Atouts des microservices** : déployer et faire évoluer chaque service indépendamment ; dimensionner séparément les services les plus sollicités.

**Prix à payer** : la complexité des systèmes distribués (latence réseau, pannes partielles, cohérence des données, supervision).

Pour une application de taille modeste, un **monolithe bien structuré en couches** reste souvent le choix le plus raisonnable.
