---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Comportement
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Changer le comportement d'un objet quand son état interne change : une classe par état, le contexte délègue à l'état actif et les états provoquent les transitions"
liens: ["[[Confusions fréquentes entre design patterns]]", "[[Pattern Stratégie]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : comportement.

**Intention** : modifier le comportement d'un objet **quand son état interne change**, sans multiplier les `if (etat == ...)` dans chaque méthode.

**Participants**
- `Contexte` : possède une référence vers l'**état courant** ; ses méthodes (`requete()`) **délèguent** à l'état.
- `Etat` : interface qui déclare les actions (`demarrer()`, `arreter()`…).
- `EtatConcretA`, `EtatConcretB` : une classe par état ; elles reçoivent une référence vers le contexte pour accéder à ses attributs et **changer d'état** (transitions).

**Quand l'utiliser** : le comportement dépend fortement de l'état ; les conditionnelles sur l'état rendent le code trop complexe ; ajouter un état ne doit pas obliger à modifier toutes les méthodes.

**Indices dans un énoncé** : ouvert / fermé, actif / archivé, en lecture / en pause / arrêté, un cycle de vie, un bouton qui n'a pas le même effet selon la situation.

**Exemple** : un moteur `EtatMoteurArrete` / `EtatMoteurEnMarche` ; un lecteur vidéo dont le bouton principal dépend de l'état.
