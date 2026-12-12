---
type: concept
matiere: Fondement du test
theme: Gestion des tests
chapitre: 5
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Flux de chaque anomalie de la découverte à la clôture ; un rapport de défaut sert à résoudre, à suivre la qualité et à améliorer les processus ; contenu : identifiant, titre, objet et environnement, étapes de reproduction, résultats attendus et réels, sévérité, priorité, statut"
liens: ["[[Erreur, défaut, défaillance et cause racine]]", "[[Activités et testware du processus de test]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Une anomalie rapportée peut se révéler un vrai défaut ou autre chose (**faux positif**, demande de changement). Le processus de **gestion des défauts** comprend au minimum un **flux** pour chaque anomalie, de la **découverte à la clôture** (enregistrer, analyser et classer, décider de corriger ou de laisser, clore), et des règles de **classification**. Les défauts trouvés en test statique se traitent de la même façon.

**Objectifs d'un rapport de défaut**
- donner aux responsables **assez d'information pour résoudre** le problème ;
- permettre de **suivre la qualité** du produit d'activités ;
- donner des idées d'**amélioration** des processus de développement et de test.

**Contenu typique** (test dynamique)
- **identifiant unique** ;
- **titre** résumant l'anomalie ;
- date, organisation émettrice, auteur et son rôle ;
- identification de l'**objet de test** (application et version) et de l'**environnement de test** ;
- **contexte** : cas de test exécuté, activité, phase du cycle de vie, technique, données utilisées ;
- **description** permettant la **reproduction** : étapes, journaux, captures, enregistrements ;
- **résultats attendus et résultats réels** ;
- **sévérité** (impact sur les parties prenantes) ;
- **priorité** de correction ;
- **statut** : ouvert, différé, doublon, en attente de correction, en attente de test de confirmation, réouvert, fermé, rejeté ;
- **références** (cas de test, exigence).

Modèles de rapport : norme ISO/IEC/IEEE 29119-3 (qui parle de rapports d'incident).

**Bon réflexe dans un QCM** : un rapport rejeté parce que « non reproductible » manque souvent de l'**environnement** et de la **version** de l'application. Une description utile au développeur donne une **hypothèse de cause** (« le tri ignore les doublons »), pas seulement « les tests 3 à 5 échouent ».
