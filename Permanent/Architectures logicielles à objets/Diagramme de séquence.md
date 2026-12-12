---
type: concept
matiere: Architectures logicielles à objets
theme: UML
chapitre: 2
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Lignes de vie, barres d'activation, messages synchrones (pointe pleine), asynchrones (pointe ouverte), retours (pointillés) ; fragments alt, opt, loop, par, ref"
liens: ["[[Représenter une classe en UML]]"]
tags: [alo, concept, hors-cours, revision]
---
Le **diagramme de séquence** montre comment des objets **collaborent dans le temps** pour réaliser un scénario : quels messages, dans quel ordre, par qui. Le diagramme de classes montre la structure ; celui-ci montre le fonctionnement.

- **Ligne de vie** : un rectangle `nom : Classe` prolongé d'une ligne verticale en pointillés ; le temps s'écoule **de haut en bas**.
- **Barre d'activation** : rectangle étroit sur la ligne de vie, pendant que l'objet exécute une opération.
- **Message synchrone** : flèche pleine à **pointe pleine** ; l'émetteur attend (appel de méthode).
- **Message de retour** : flèche en **pointillés**, facultative.
- **Message asynchrone** : flèche à **pointe ouverte** ; l'émetteur n'attend pas.
- **Création** : message `new` ou `<<create>>` vers le rectangle du nouvel objet, placé plus bas.
- **Destruction** : une croix termine la ligne de vie.

| Fragment | Signification | Java |
| --- | --- | --- |
| `alt` | alternative, une seule zone exécutée | `if / else` |
| `opt` | zone exécutée si la condition est vraie | `if` sans `else` |
| `loop` | zone répétée | `for`, `while` |
| `par` | zones en parallèle | threads |
| `ref` | renvoie à un autre diagramme | sous-scénario |

**Cohérence avec le diagramme de classes** : chaque message reçu correspond à une opération de la classe du récepteur, et un objet ne peut envoyer un message qu'à un objet qu'il connaît (association, paramètre ou variable locale).
