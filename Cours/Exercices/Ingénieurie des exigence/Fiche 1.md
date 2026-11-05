---
type: exercice
matiere: Ingénierie des exigences
chapitre: 1
moc: "[[MOC Ingénierie des exigences]]"
tags: [idex, exercice]
---
# Exercice B
1. Les objectifs métiers définis lors de l'analyse métier servent de base à la rédaction des exigences. Par exemple, l'objectifs "réduire les délais de mise en production de 2 semaines à 2 jours" conduits à l'exigence "le déploiement  en production doit pouvoir être lancé autoamtiquement en 1 clic"
2. Les activités d'ingénieurie des exigences doivent être intégrées dans la plannification du projet. Par exemple, dans un projetde mise en place d'un outil de déploiement automatisén le chef de projet doit prévoir une à deux semaines d'ateliers avec les développeurs et de validation des exigences avant de commencer l'installation des outils
3. L'analyse des risques sur le produit permet d'identifier de nouvelles exigences. Par exemple, dans un outil de déploiement automatisé, le risque "le code défectueux part en production" conduit à l'exigence "le déploiement doit être bloqué si un test automatisé échoue"
4. La conception du système d'appuie sur les exigences validées pour faire les choix techniques. Par exemple, l'exigence "les tests doivent être lancés automatiquement à chaque push" conduit à concevoir un pipeline déclenché par un webhook du dépôt git
5. La documentation des exigences et leur gestion en configuration facilient l'analyse d'impact d'une demande de changement. Par exemple, si on demande de réduire le délai de retour en arrière de 10 minutes à 1 minute, le référentiel permet d'identifier rapidement la conception, les tests et les autres exigences concernés avant d'accepter le changement
6. La traçabilité bidirectionnelle entre exigences et tests permet de vérifier que chaque exigence est couverte par au moins un test et quelle exigence n'est pas respectée quand un test échoue
7. La gestion de version des exigences permet d'identifier le contenu de chaque release en terme d'exigences couverte. Par exemple pour un outil de déploiement automatisé, on peut indiquer que la v1.0 couvre l'exécution automatique des tests et que le retour arrière possible n'arrive qu'en v1.1, permettant de savoir présisément quelles fonctionnalités sont disponibles dans la version installée

# Exercice C
1. Exigence sur le processus de dév logiciel : "Le développement du logiciel sera réalisé suivant une approche agile de type SCRUM avec des sprint de 2 semaines"
2. Exigence du process métier : "Le logiciel doit s'intégrer dans la platerforme existante www.oui.sncf et s'intégrer avec l'ensemble des fo fonctionnalités déjà en place"
3. Exignence financière : "L'équipe de dév mise en place comprend trois dévs et un testeur pour une durée de 12 mois"*
4. Exigence Time to Market : "La première release est prévue en phase Beta au bout de 6 mois de dév"
5. Exigence fonctionnalle : "Le logiciel permet de télécharger les documents demandés"
6. Exigence non fonctionnelle : "L'authentification doit être réalisée en authentification forte"
7. Contrainte métier : "La fonctionnalité doit être accessible dans l'ensemble des langues supportées par le portail"
8. Contrainte technique : "L'ensemble de l'inteface doit être accessible sur PC, tablette et téléphone"