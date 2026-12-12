---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Comportement
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Fixer le squelette d'un algorithme dans la classe mère (méthode final) et laisser les sous-classes redéfinir certaines étapes ; héritage, choix fixé à la création"
liens: ["[[Confusions fréquentes entre design patterns]]", "[[Pattern Stratégie]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : comportement (Template Method).

**Intention** : définir le **squelette d'un algorithme** dans une méthode de la classe mère et **déléguer certaines étapes** aux sous-classes, qui les redéfinissent sans changer la structure.

**Participants**
- `ClasseAbstraite` : la **méthode patron** `patron()`, en général **`final`**, appelle les étapes dans un ordre fixé ; les étapes variables sont **abstraites** ; des **crochets** (hooks) ont un comportement par défaut, souvent vide, que les sous-classes peuvent redéfinir.
- `ClasseConcrete` : implémente les étapes abstraites et éventuellement les crochets.

**Quand l'utiliser** : plusieurs classes font le même algorithme avec des variations sur certaines étapes ; factoriser le code commun ; dans les frameworks (la méthode `service()` de `HttpServlet` appelle `doGet()` ou `doPost()` redéfinies par l'application).

**Smell associé** : des méthodes presque identiques dans plusieurs sous-classes.

**À retenir** : repose sur l'**héritage** (Stratégie sur la composition) ; plus simple, mais le comportement est fixé à la compilation par le choix de la sous-classe.
