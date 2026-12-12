---
type: concept
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "User story : carte, conversation, confirmation (3C), écrite à trois perspectives, INVEST ; critères d'acceptation : conditions d'acceptation, conditions de test, formats orientés scénario (Given/When/Then) ou orientés règles"
liens: ["[[Développement piloté par les tests d'acceptation]]", "[[User story]]", "[[Critères d'acceptation]]", "[[INVEST]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Une **user story** représente une fonctionnalité qui a de la **valeur** pour un utilisateur ou un acheteur. Ses trois aspects critiques, les **3C** :
- **Carte** : le support qui décrit la story (fiche, entrée d'un tableau électronique) ;
- **Conversation** : explique l'usage du logiciel (documentée ou orale) ;
- **Confirmation** : les **critères d'acceptation**.

Format courant : « En tant que [rôle], je veux [objectif], afin de [valeur métier] », suivi des critères d'acceptation. L'**écriture collaborative** (brainstorming, cartes mentales) donne une vision partagée selon trois **perspectives** : **métier, développement et test**. Une bonne story est **INVEST** : Indépendante, Négociable, de Valeur, Estimable, Petite (*Small*), Testable. Si une partie prenante ne sait pas tester une story, elle est peut-être floue ou sans valeur pour elle.

**Critères d'acceptation** : les conditions que l'implémentation doit remplir pour être **acceptée** par les parties prenantes ; ce sont des **conditions de test**. Ils servent à : définir la **portée** de la story, obtenir un **consensus**, décrire les scénarios **positifs et négatifs**, servir de **base au test d'acceptation**, permettre une planification et une **estimation** précises.

**Formats**
- **orienté scénario** : le format **Given / When / Then** du BDD ;
- **orienté règles** : liste de vérification à puces, tableau d'entrées et de sorties ;
- un format maison est possible s'il est bien défini et non ambigu.

**Pièges** : la façon standard de documenter les critères d'acceptation est de les **écrire avec la story** (l'aspect « carte ») ; ils ne vont ni dans une rétrospective, ni dans un plan de test, ni se limiter à l'oral ; « orienté produit » et « orienté processus » ne sont pas des formats. Un test qui sort du périmètre de la story (une autre fonctionnalité, un autre rôle) ne couvre pas ses critères.
