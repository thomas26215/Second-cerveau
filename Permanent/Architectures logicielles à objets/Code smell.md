---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Symptôme d'un problème de conception, pas un bug ; s'accumule en dette technique ; catalogue : code dupliqué, méthode longue, God class, switch sur un type, feature envy, nombres magiques…"
liens: ["[[Refactoring]]", "[[Des code smells vers les patterns]]", "[[Principes SOLID]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
Un **code smell** (« mauvaise odeur ») est un **symptôme visible** dans le code qui suggère un problème de conception plus profond (Beck et Fowler, *Refactoring*, 1999).
- Ce **n'est pas un bug** : le programme compile et fonctionne.
- Ce n'est **pas forcément une erreur** : au développeur de juger s'il faut agir.
- Accumulés, les smells forment la **dette technique** : chaque évolution coûte de plus en plus cher.

| Code smell | Symptôme | Correction habituelle |
| --- | --- | --- |
| Code dupliqué | le même fragment à plusieurs endroits | Extraire méthode, remonter la méthode |
| Méthode trop longue | plusieurs choses, découpée par des commentaires | Extraire méthode |
| Grande classe (God class) | trop d'attributs et de méthodes ; viole le SRP | Extraire classe |
| Longue liste de paramètres | 5 ou 6 paramètres, souvent les mêmes ensemble | Introduire un objet paramètre |
| Switch sur un type | if/else ou switch sur un type, répétés ; viole l'OCP | Remplacer le conditionnel par du polymorphisme |
| Envie de fonctionnalité (Feature envy) | une méthode utilise surtout les données d'une autre classe | Déplacer la méthode vers cette classe |
| Obsession des types primitifs | String, int, double pour des concepts métier | Remplacer la valeur primitive par un objet |
| Classe de données (Data class) | seulement attributs, getters, setters | Déplacer le comportement dans la classe |
| Chaîne de messages | `a.getB().getC().getD().faire()` | Masquer la délégation (loi de Déméter) |
| Modification divergente / chirurgie à coups de fusil | une classe change pour beaucoup de raisons / un changement touche beaucoup de classes | Extraire classe, déplacer méthode et attribut |
| Héritage refusé (Refused bequest) | méthodes héritées inutilisées ou redéfinies pour ne rien faire ; viole le LSP | Remplacer l'héritage par une délégation |
| Nombres magiques | valeurs littérales sans nom (0.2, 86400) | Remplacer par une constante nommée |
| Code mort | jamais utilisé | Supprimer |
| Généralisation spéculative | abstractions créées « au cas où » (YAGNI) | Supprimer, simplifier |
| Commentaires excessifs | ils expliquent un code obscur | Renommer, extraire méthode |

Les noms anglais sont à connaître : les outils (SonarQube, PMD, IntelliJ) les utilisent.
