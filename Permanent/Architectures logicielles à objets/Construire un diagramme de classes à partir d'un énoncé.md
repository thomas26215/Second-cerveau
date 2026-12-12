---
type: methode
matiere: Architectures logicielles à objets
theme: UML
chapitre: 2
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Noms → classes ou attributs, verbes → associations, « est un » → héritage, « est composé de » → agrégation/composition, puis multiplicités ; et les erreurs fréquentes"
liens: ["[[Relations entre classes en UML]]", "[[Multiplicités en UML]]", "[[Agrégation ou composition]]", "[[Classe d'association]]"]
tags: [alo, methode, hors-cours, revision, piege-qcm]
---
**Démarche**
1. Repérer les **noms** : un nom qui a lui-même des propriétés ou un comportement est une **classe** ; un nom qui se résume à une valeur simple (nom, date, prix) est un **attribut**.
2. Repérer les **verbes** qui relient deux noms : ce sont des **associations** (« emprunte », « appartient à »).
3. Traduire les expressions clés : « est un », « est une sorte de » → **héritage** ; « est composé de », « contient », « possède » → **agrégation ou composition** ; « peut être », « se comporte comme » → **interface**.
4. Fixer les **multiplicités** : pour un A, combien de B ?
5. **Relire** le diagramme en phrases et vérifier chacune contre l'énoncé.

**Exemple** : « Une médiathèque possède des documents. Les documents sont des livres ou des DVD. Chaque document existe en un ou plusieurs exemplaires. Un adhérent peut emprunter au plus cinq exemplaires. »
- `Livre` et `DVD` héritent de `Document`, **abstraite** (aucun document n'est ni l'un ni l'autre).
- Médiathèque ◇— Document : agrégation.
- Document ◆— Exemplaire (`1..*`) : composition, un exemplaire n'a pas de sens sans son document.
- Adhérent — Exemplaire : association « emprunte », `0..5` côté Exemplaire, `0..1` côté Adhérent.

**Erreurs fréquentes**
- Losange du côté de la partie (il est toujours **côté tout**).
- Flèche d'héritage inversée (le triangle pointe vers la classe **mère**).
- Héritage et réalisation confondus (trait plein vers une classe, **pointillé** vers une interface).
- Attribut qui **double une association** (si Personne est reliée à Société, pas d'attribut `employeur : Societe`).
- Attributs hérités répétés dans les sous-classes.
- Multiplicités du mauvais côté.
- **Héritage pour un rôle** : un étudiant qui devient enseignant ne peut pas changer de classe ; un rôle se modélise par une association.
