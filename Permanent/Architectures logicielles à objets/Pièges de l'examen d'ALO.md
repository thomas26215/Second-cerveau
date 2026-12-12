---
type: concept
matiere: Architectures logicielles à objets
theme: Examen
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Pattern non nommé, QCM au hasard, losange du mauvais côté, attribut qui double une association, Décorateur pour des tarifs exclusifs, annuler() oublié, refactoring qui change le comportement"
liens: ["[[Réussir l'examen d'ALO]]", "[[Confusions fréquentes entre design patterns]]", "[[Construire un diagramme de classes à partir d'un énoncé]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
- **Pattern non nommé sur le schéma** : zéro point, même s'il est bien construit.
- **Répondre au hasard au QCM** : −0,25 par réponse fausse ou incomplète ; s'abstenir vaut 0.
- **UML** : losange du côté de la partie, triangle d'héritage vers la fille, trait plein vers une interface, multiplicités inversées, attribut qui double une association, héritage utilisé pour un rôle.
- **Présence, note, date d'inscription** : c'est une **classe d'association**, pas un attribut de l'une des deux classes.
- **Refactoring** : corriger sans avoir relevé le problème (la correction ne porte que sur les problèmes relevés) ; **changer le comportement** sans le signaler (envoyer sur tous les canaux au lieu du seul demandé) ; oublier les nombres magiques et les types primitifs.
- **Conception** : Décorateur pour des tarifs **exclusifs** (c'est Stratégie ; Décorateur seulement si les réductions s'empilent et qu'on le justifie) ; `annuler()` oublié dans l'interface Commande ; historique de chaînes au lieu d'objets commande.
- **Confondre** Stratégie et État, Adaptateur et Façade, Décorateur et Composite, Fabrique et Fabrique abstraite.
- **Architecture** : règle métier dans le contrôleur ; « client-serveur » sans dire que les clients ne communiquent pas entre eux ; injection recommandée sans justification (objet complet dès la création, dépendances `final`).
- **Liaison dynamique** : la méthode exécutée dépend de la **classe réelle** de l'objet, pas du type déclaré.
