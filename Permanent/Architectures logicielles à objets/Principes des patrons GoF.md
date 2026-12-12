---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "23 patrons GoF en 3 familles (création, structure, comportement) ; 4 principes : réduire l'accessibilité, encapsuler ce qui varie, programmer pour une interface, préférer la composition"
liens: ["[[Privilégier la composition à l'héritage]]", "[[Design pattern et anti-pattern]]", "[[Choisir le bon design pattern]]"]
tags: [alo, concept, hors-cours, revision]
---
Les **23 patrons** du « Gang of Four » (Gamma, Helm, Johnson, Vlissides, 1994) sont classés en trois familles :
- **Création** : Singleton, Prototype, Fabrique, Fabrique abstraite, Monteur (Builder).
- **Structure** : Pont, Façade, Adaptateur, Composite, Proxy, Poids-mouche, Décorateur.
- **Comportement** : Chaîne de responsabilité, Commande, Interpréteur, Itérateur, Médiateur, Mémento, Observateur, État, Stratégie, Patron de méthode, Visiteur.

**Les quatre principes communs**
1. **Réduire l'accessibilité des membres** : attributs privés, peu d'accesseurs et de mutateurs. Un objet est un **fournisseur de services** (`compte.retirer(montant)`), pas un fournisseur de données (`compte.setSolde(compte.getSolde() - montant)`).
2. **Encapsuler ce qui varie** : isoler ce qui change souvent dans ses propres classes.
3. **Programmer pour une interface, non pour une implémentation** : `List<String> noms = new ArrayList<>();` permet de passer à `LinkedList` sans rien changer d'autre.
4. **Privilégier la composition à l'héritage**.
