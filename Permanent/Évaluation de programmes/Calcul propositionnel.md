---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "Négation, conjonction, disjonction et tables de vérité"
liens: ["[[Forme normale conjonctive]]", "[[Problème SAT]]"]
tags: [evalprog, concept, definition]
---
Le calcul propositionnel manipule des **variables booléennes** (vrai ou faux) avec les opérations :

- **Négation** : $\neg p$ (“pas $p$”)
- **Conjonction** : $p \land q$ (“$p$ et $q$”)
- **Disjonction** : $p \lor q$ (“$p$ ou $q$”)

Tables de vérité :

| $p$ | $\neg p$ |
| --- | --- |
| vrai | faux |
| faux | vrai |

| $p$ | $q$ | $p \land q$ |
| --- | --- | --- |
| $V$ | $V$ | $V$ |
| $V$ | $F$ | $F$ |
| $F$ | $V$ | $F$ |
| $F$ | $F$ | $F$ |

| $p$ | $q$ | $p \lor q$ |
| --- | --- | --- |
| $V$ | $V$ | $V$ |
| $V$ | $F$ | $V$ |
| $F$ | $V$ | $V$ |
| $F$ | $F$ | $F$ |
