---
type: methode
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Les 14 patrons du cours en une phrase et les formulations d'énoncé qui les annoncent"
liens: ["[[Confusions fréquentes entre design patterns]]", "[[Des code smells vers les patterns]]", "[[Réussir l'examen d'ALO]]"]
tags: [alo, methode, design-pattern, hors-cours, revision, piege-qcm]
---
| Famille | Patron | Intention en une phrase |
| --- | --- | --- |
| Création | Singleton | Garantir qu'une classe n'a qu'une seule instance, accessible globalement |
| Création | Builder | Construire un objet complexe étape par étape |
| Création | Fabrique | Laisser les sous-classes décider de la classe concrète à instancier |
| Création | Fabrique abstraite | Créer des familles d'objets liés sans connaître leurs classes concrètes |
| Structure | Composite | Traiter uniformément un objet simple et un assemblage d'objets (arborescence) |
| Structure | Décorateur | Ajouter dynamiquement des responsabilités à un objet, par empilement |
| Structure | Adaptateur | Convertir une interface existante en l'interface attendue par le client |
| Structure | Façade | Offrir une interface simple à un sous-système complexe |
| Comportement | Stratégie | Rendre interchangeables les algorithmes d'une même famille |
| Comportement | État | Changer le comportement d'un objet quand son état interne change |
| Comportement | Observateur | Notifier automatiquement des objets dépendants lors d'un changement |
| Comportement | Visiteur | Ajouter des opérations à une structure d'objets sans modifier ses classes |
| Comportement | Commande | Encapsuler une requête dans un objet (historique, annulation, file) |
| Comportement | Patron de méthode | Fixer le squelette d'un algorithme et déléguer certaines étapes aux sous-classes |

**Du problème au patron**

| L'énoncé mentionne… | Pattern |
| --- | --- |
| des éléments qui contiennent des éléments du même type, une hiérarchie, un groupe qui se comporte comme un élément | Composite |
| des options ou ajouts cumulables (garnitures, bordures, chiffrement + compression) | Décorateur |
| un comportement qui change selon l'état ou le cycle de vie (ouvert / fermé, actif / archivé) | État |
| plusieurs façons interchangeables de faire un même traitement, un mode de calcul | Stratégie |
| des objets à prévenir automatiquement, un suivi en temps réel | Observateur |
| une création avec beaucoup de paramètres optionnels, une construction progressive | Builder |
| un choix global entre familles cohérentes (thème, plateforme, fournisseur) | Fabrique abstraite |
| la classe à instancier dépend du contexte ou d'une sous-classe | Fabrique |
| une bibliothèque externe ou un système existant incompatible | Adaptateur |
| un point d'entrée unique et simple vers plusieurs services | Façade |
| des actions à annuler, rejouer, planifier ou associer à des boutons | Commande |
| des traitements différents sur une structure d'objets stable (rapports, exports) | Visiteur |
| un même déroulement avec des étapes qui varient selon le cas | Patron de méthode |
| une ressource unique partagée (configuration, journal) | Singleton |

**Entraînement corrigé** : groupes de formes → Composite ; itinéraire le plus rapide / court / sans péage → Stratégie ; lecteur vidéo lecture / pause / arrêt → État ; bibliothèque en degrés-minutes-secondes → Adaptateur ; cellules dépendantes d'un tableur → Observateur ; univers médiéval ou futuriste → Fabrique abstraite ; café + lait + caramel + chantilly → Décorateur ; annuler les vingt dernières retouches → Commande.
