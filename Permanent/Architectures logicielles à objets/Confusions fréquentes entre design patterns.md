---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Stratégie ou État, Décorateur ou Composite, Adaptateur / Façade / Décorateur, Fabrique / Fabrique abstraite / Builder, Stratégie ou Patron de méthode"
liens: ["[[Choisir le bon design pattern]]", "[[Pattern Stratégie]]", "[[Pattern État]]", "[[Pattern Adaptateur]]", "[[Pattern Façade]]"]
tags: [alo, concept, design-pattern, hors-cours, revision, piege-qcm]
---
**Stratégie ou État ?** Même diagramme de classes (un contexte délègue à un objet derrière une interface) ; l'intention diffère.

| | Stratégie | État |
| --- | --- | --- |
| Ce qui varie | un algorithme | le comportement global selon la situation de l'objet |
| Qui fait le changement | le **client** choisit la stratégie de l'extérieur | l'**objet** change d'état lui-même, souvent depuis les états |
| Connaissance mutuelle | les stratégies s'ignorent | un état connaît souvent les états suivants (transitions) |
| Question à se poser | « Comment faire ce calcul ? » | « Où en est l'objet dans son cycle de vie ? » |

**Décorateur ou Composite ?** Tous deux implémentent l'interface commune et contiennent un composant. Le **Décorateur** contient **un seul** composant et lui **ajoute** un comportement ; le **Composite** en contient **plusieurs** et **agrège** leurs résultats (arborescence).

**Adaptateur, Façade ou Décorateur ?** Les trois enveloppent d'autres objets.
- **Adaptateur** : **change l'interface** d'un objet sans changer son comportement ; en général un seul objet.
- **Façade** : offre une **nouvelle interface simplifiée** à **plusieurs** classes d'un sous-système, pour réduire le couplage et masquer l'ordre des appels.
- **Décorateur** : **conserve l'interface** et **enrichit** le comportement ; il permet l'empilement.

**Fabrique, Fabrique abstraite ou Builder ?** La **Fabrique** crée **un** produit dont la classe est choisie par une sous-classe. La **Fabrique abstraite** crée une **famille** de produits cohérents. Le **Builder** construit un objet complexe **étape par étape**, quand le problème est le nombre de paramètres ou l'ordre de construction, pas le choix de la classe.

**Stratégie ou Patron de méthode ?** **Stratégie** remplace **tout l'algorithme** par **composition** et peut changer **à l'exécution**. **Patron de méthode** ne fait varier que **certaines étapes** par **héritage** ; le choix est fixé à la création de l'objet.
