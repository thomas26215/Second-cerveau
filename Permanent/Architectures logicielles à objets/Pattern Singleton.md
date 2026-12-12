---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Création
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Garantir qu'une classe n'a qu'une seule instance, accessible globalement : constructeur privé, attribut statique, méthode statique getInstance()"
liens: ["[[Choisir le bon design pattern]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : création.

**Intention** : s'assurer qu'**une seule instance** d'une classe peut être créée et fournir un **point d'accès global** à cette instance.

**Mise en œuvre**
- un **constructeur privé** (`new MaClasse()` ne compile pas hors de la classe) ;
- un **attribut statique** qui contient l'instance ;
- une **méthode statique** `getInstance()` qui crée l'instance au premier appel et la renvoie ensuite.

```java
class Singleton {
    private static Singleton instance = null;
    private Singleton() { }
    public static Singleton getInstance() {
        if (instance == null) instance = new Singleton();
        return instance;
    }
}
```

**Piège** : cette version n'est **pas sûre en multithread** (deux threads peuvent créer deux instances). Solutions : `getInstance()` `synchronized`, instance créée au chargement (`private static final Singleton INSTANCE = new Singleton();`), ou énumération à un seul élément.

**Indices dans un énoncé** : une ressource unique partagée par toute l'application (configuration, journal, générateur d'identifiants uniques).
