---
type: concept
matiere: Architectures logicielles à objets
theme: UML
chapitre: 2
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Deux relations tout/partie, losange côté tout ; agrégation (vide) : parties indépendantes et partageables ; composition (plein) : parties détruites avec le tout, un seul tout"
liens: ["[[Relations entre classes en UML]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
Deux formes d'association qui expriment une relation **tout / partie** (« est composé de », « contient »). Le losange est **toujours du côté du tout**.

| Critère | Agrégation | Composition |
| --- | --- | --- |
| Symbole | **losange vide** côté tout | **losange plein** côté tout |
| Cycle de vie des parties | indépendant du tout | lié au tout : détruites avec lui |
| Partage d'une partie | possible entre plusieurs touts | impossible : un seul tout |
| Multiplicité côté tout | quelconque | `1` (ou `0..1`) |
| Création des parties | à l'extérieur du tout | en général par le tout |
| Exemple | une équipe et ses joueurs | une maison et ses pièces |

En Java, la différence se voit surtout dans **qui crée les parties** : l'équipe reçoit des joueurs créés ailleurs (`recruter(Joueur j)`) ; la maison crée elle-même ses pièces (`ajouterPiece(nom, surface)` fait le `new`) et ne les expose pas.

**Question test** : « si je supprime le tout, les parties ont-elles encore un sens ? » Si l'hésitation persiste, une simple **association** vaut mieux qu'une agrégation mal justifiée.
