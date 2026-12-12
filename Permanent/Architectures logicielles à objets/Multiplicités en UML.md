---
type: concept
matiere: Architectures logicielles à objets
theme: UML
chapitre: 2
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "1, 0..1, *, 1..*, n..m ; se lit du côté opposé : le nombre écrit près de B dit combien de B pour un A"
liens: ["[[Relations entre classes en UML]]", "[[Construire un diagramme de classes à partir d'un énoncé]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
La **multiplicité** placée à un bout d'une association indique **combien d'instances de la classe de ce bout** peuvent être liées à **une** instance de la classe de l'autre bout.

| Multiplicité | Signification |
| --- | --- |
| `1` | exactement un |
| `0..1` | zéro ou un (optionnel) |
| `*` ou `0..*` | zéro ou plusieurs |
| `1..*` | au moins un |
| `n..m` | entre n et m (par exemple `2..4`) |
| `n` | exactement n |

**Piège** : la multiplicité se lit **du côté opposé** à la classe de départ. « Une société emploie une ou plusieurs personnes » : le `1..*` s'écrit **à côté de Personne**.

**Méthode** : pour chaque bout, se demander « pour un A, combien de B ? », puis relire chaque association à voix haute dans les deux sens.
