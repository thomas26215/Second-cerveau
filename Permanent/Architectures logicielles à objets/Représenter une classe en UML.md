---
type: concept
matiere: Architectures logicielles à objets
theme: UML
chapitre: 2
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Rectangle à 3 compartiments (nom, attributs, opérations) ; visibilités + # ~ − ; statique souligné ; abstrait en italique ou {abstract} ; stéréotypes <<interface>>"
liens: ["[[Relations entre classes en UML]]", "[[Construire un diagramme de classes à partir d'un énoncé]]"]
tags: [alo, concept, hors-cours, revision]
---
UML (Unified Modeling Language) est un **langage** de modélisation graphique normalisé par l'OMG ; ce n'est **pas une méthode** (il ne dit pas dans quel ordre travailler). UML 2 compte 14 diagrammes : **structurels** (classes, objets, paquetages, composants, déploiement…) et **comportementaux** (cas d'utilisation, activités, états-transitions, séquence…).

Une **classe** se dessine comme un rectangle à trois compartiments : **nom**, **attributs**, **opérations**. Seul le nom est obligatoire.
- Attribut : `visibilité nom : type [multiplicité] = valeurParDéfaut`
- Opération : `visibilité nom(paramètre : type, ...) : typeDeRetour`

| Symbole | Visibilité | Java | Accessible depuis |
| --- | --- | --- | --- |
| `+` | publique | `public` | toutes les classes |
| `#` | protégée | `protected` | la classe et ses sous-classes (et le paquetage en Java) |
| `~` | paquetage | (aucun mot-clé) | les classes du même paquetage |
| `−` | privée | `private` | la classe elle-même |

- Les éléments **statiques** sont **soulignés**.
- Les éléments **abstraits** sont en *italique*, ou suivis de `{abstract}` à la main.
- Une **interface** porte le stéréotype `<<interface>>` ; ses opérations sont implicitement abstraites. On rencontre aussi `<<abstract>>` et `<<enumeration>>`.
