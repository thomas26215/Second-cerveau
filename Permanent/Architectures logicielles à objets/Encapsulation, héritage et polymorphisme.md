---
type: concept
matiere: Architectures logicielles à objets
theme: Concepts objet
chapitre: 1
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Les trois principes de l'objet ; classe abstraite, interface, signature ; liaison dynamique : la méthode redéfinie est choisie à l'exécution selon la classe réelle"
liens: ["[[Principe de substitution de Liskov]]", "[[Représenter une classe en UML]]"]
tags: [alo, concept, definition, hors-cours, revision, piege-qcm]
---
**Les trois principes fondamentaux du paradigme objet**
- **Encapsulation** : rassembler les données et le code qui les utilise dans un objet, et séparer nettement la partie **publique** (l'interface, seule connue de l'utilisateur) de la partie **privée** (l'implémentation, masquée).
- **Héritage** : définir des arborescences de classes selon la généralisation / spécialisation. Se lit « la classe dérivée est une version spécialisée de sa classe de base ».
- **Polymorphisme** : une même signature de méthode a un comportement différent selon l'objet auquel elle s'applique (en général dans un même graphe d'héritage).

**Vocabulaire**
- **Classe abstraite** : certaines méthodes (abstraites) n'ont pas d'implémentation ; elle ne peut pas être instanciée et sert à être dérivée.
- **Classe concrète** : toutes ses méthodes sont implémentées ; elle peut être instanciée.
- **Interface** : liste des messages auxquels un objet sait répondre ; en Java, une sorte de classe sans attribut qui ne déclare que des méthodes abstraites.
- **Signature** : nom de la méthode et types de ses paramètres. En Java, le type de retour **n'en fait pas partie**.
- **Abstraction de données** : l'objet est une boîte noire qu'on manipule par messages.

**Liaison dynamique** : quand une méthode est redéfinie, la version exécutée est choisie **à l'exécution** d'après la **classe réelle** de l'objet. Le type déclaré sert seulement au compilateur, pour vérifier que l'appel existe. Avec `Forme f = new Cercle(); f.aire();`, c'est `Cercle.aire()` qui s'exécute.
