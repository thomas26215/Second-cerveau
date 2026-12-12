---
type: methode
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Éléments de couverture : les instructions exécutables ; 100 % : chaque instruction exécutée au moins une fois, mais pas toutes les branches ni les défauts dépendant des données"
liens: ["[[Test et couverture des branches]]", "[[Valeur du test boîte blanche]]"]
tags: [fdt, methode, hors-cours, revision, piege-qcm]
---
**Test des instructions** : les éléments de couverture sont les **instructions exécutables**. On conçoit des cas de test jusqu'à une couverture acceptable.

$$\text{couverture des instructions} = \frac{\text{instructions exécutées}}{\text{instructions exécutables}}$$

**Avec 100 %** : chaque instruction exécutable a été exécutée **au moins une fois** ; une instruction défectueuse aura été exécutée et a pu provoquer une défaillance.

**Limites**
- on ne détecte pas forcément les défauts **dépendant des données** (une division par zéro qui n'échoue que si le dénominateur vaut 0) ;
- 100 % des instructions ne garantit **pas** 100 % des branches : `if (x == 0) y = 1;` est couvert à 100 % par le seul test x = 0, sans jamais passer par la branche « faux ».

**Pièges**
- la couverture dépend de **ce qui** est testé, pas du nombre de tests : pour `if (x==0) y=1`, x = 0 seul donne 100 %, mais x = 1 et x = 2 ensemble ne donnent que 50 % ;
- 100 % des instructions ne signifie ni que tous les chemins ont été exécutés (une boucle peut en créer une infinité) ni que le test est exhaustif ;
- une couverture ne dépasse jamais 100 % : si T1 couvre 60 % et T2 45 %, au moins 5 % des instructions ont été exécutées par les deux.
