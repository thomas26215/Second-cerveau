---
type: methode
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Une branche est un transfert de contrôle entre deux nœuds du graphe de flot de contrôle, conditionnel ou inconditionnel ; 100 % des branches implique 100 % des instructions, pas l'inverse"
liens: ["[[Test et couverture des instructions]]", "[[Valeur du test boîte blanche]]"]
tags: [fdt, methode, hors-cours, revision, piege-qcm]
---
Une **branche** est un **transfert de contrôle entre deux nœuds** du **graphe de flot de contrôle**. Il peut être **inconditionnel** (code en séquence) ou **conditionnel** (résultat d'une décision : vrai ou faux d'un `if`, cas d'un `switch`, sortie ou poursuite d'une boucle).

**Test des branches** : les éléments de couverture sont les branches.

$$\text{couverture des branches} = \frac{\text{branches exercées}}{\text{branches totales}}$$

On compte **toutes** les branches, **conditionnelles et inconditionnelles**.

- **Avec 100 %** : toutes les branches, conditionnelles et inconditionnelles, ont été exercées.
- **Limite** : on ne détecte pas les défauts qui exigent un **chemin précis**.
- **Hiérarchie** : la couverture des branches **englobe** celle des instructions. Tout ensemble de tests qui atteint 100 % des branches atteint 100 % des instructions ; **l'inverse est faux**.

**Pièges** : X et Y ne comptent pas seulement les résultats de décision (les branches conditionnelles) ; une couverture complète des instructions n'implique pas une couverture complète des branches.
