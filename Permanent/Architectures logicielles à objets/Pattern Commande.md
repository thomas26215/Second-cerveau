---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Comportement
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Encapsuler une requête dans un objet avec executer() et annuler() : historique, annulation, file d'attente, boutons configurables"
liens: ["[[Choisir le bon design pattern]]", "[[Pattern Composite]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : comportement (Command).

**Intention** : **encapsuler une requête dans un objet**. On peut alors paramétrer des objets avec des requêtes, les mettre en **file d'attente**, les garder dans un **historique** et les **annuler**. L'objet qui déclenche (bouton, menu, raccourci) est séparé de celui qui sait exécuter.

**Participants**
- `Commande` : interface avec `executer()` et souvent `annuler()`.
- `CommandeConcrete` : lie un récepteur à une action ; `executer()` appelle le récepteur et mémorise ce qu'il faut pour annuler.
- `Recepteur` : l'objet qui sait faire le traitement.
- `Invocateur` : déclenche la commande sans connaître son contenu ; peut garder l'**historique**.
- `Client` : crée les commandes concrètes et les associe à leurs récepteurs.

**Quand l'utiliser** : annuler / rétablir (undo / redo) ; associer des actions à des boutons, menus, raccourcis, télécommande ; mettre en file, planifier, exécuter à distance ; journaliser pour rejouer.

**À retenir** : ajouter une action = ajouter une classe de commande (OCP). Une **macro** ou une **opération groupée** est une commande composée d'autres commandes (**Commande + Composite**).

**Erreurs fréquentes** : oublier `annuler()` dans l'interface ; un historique qui stocke des chaînes de caractères au lieu d'objets commande.
