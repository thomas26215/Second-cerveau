---
type: exemple
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "L'héritage seul se dégrade (méthodes redéfinies pour ne rien faire, code dupliqué, explosion combinatoire) ; on extrait ce qui varie dans des hiérarchies d'interfaces et on compose (mare aux canards)"
liens: ["[[Principes des patrons GoF]]", "[[Pattern Stratégie]]", "[[Pattern Décorateur]]"]
tags: [alo, exemple, hors-cours, revision]
---
Composer un objet à partir d'autres objets permet d'ajouter, modifier ou retirer des comportements **sans toucher à la hiérarchie**, et même **pendant l'exécution**.

**Signaux d'alerte de l'héritage**
- Une sous-classe créée **pour une seule méthode** qui diffère (Moineau et Autruche ne diffèrent que par leur déplacement) : extraire le déplacement dans sa propre hiérarchie.
- **Explosion combinatoire** : plusieurs critères qui se croisent (reproduction × alimentation, fenêtre avec menu × bordure × ascenseur) imposent une classe par combinaison. En composition, chaque critère évolue seul.

**La mare aux canards**
1. Une hiérarchie `Canard` (nage, cancane, `affiche()` abstraite). On ajoute `vole()` dans la classe mère.
2. Le canard en plastique doit redéfinir `cancane()` (il couine) et `vole()` pour ne rien faire ; le leurre redéfinit encore `cancane()`.
3. Problèmes : chaque espèce oblige à vérifier les méthodes héritées, des méthodes vides annulent un comportement (**violation de Liskov**), du code est dupliqué, et un canard blessé ne peut pas cesser de voler à l'exécution.

**Solution** : on extrait ce qui varie dans deux interfaces, `ComportementVol` (`VolerAvecAiles`, `PasVoler`) et `ComportementCancan` (`Cancaner`, `Couiner`, `Muet`). `Canard` **possède** un comportement de chaque type, lui **délègue** le travail (`vole() { comportementVol.vole(); }`) et offre des mutateurs pour en changer. Ajouter un vol propulsé par fusée = une nouvelle classe, sans modifier `Canard` (OCP). C'est le pattern **Stratégie**.
