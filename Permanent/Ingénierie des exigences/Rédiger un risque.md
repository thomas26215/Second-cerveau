---
type: methode
matiere: Ingénierie des exigences
theme: Risques
chapitre: 1
cours: "[[Devoir 1 - Prélèvement à la source]]"
resume: Cause → événement → conséquence, puis niveau et justification
liens: ["[[Risque projet et risque produit]]", "[[Criticité]]", "[[ISO 25010]]", "[[Facteurs nuisant au processus d'ingénierie des exigences]]"]
tags: [idex, methode, hors-cours]
---
# Rédiger un risque

1. **Libellé** : un nom court qui dit ce qui peut arriver (« Retard de… », « Fuite de… », « Erreur de… »).
2. **Description**, en une phrase au **conditionnel** :
   > [Qui ou quoi] pourrait [événement], car [cause], ce qui entraînerait [conséquence].
3. **Probabilité, impact, niveau** selon une échelle définie à l'avance.
4. **Justification** sous le tableau :
   > La probabilité est jugée [niveau] car [argument + source]. L'impact est jugé [niveau] car [qui en souffre et comment].

**Trouver la cause :** de qui ou de quoi dépend le succès ? qu'est-ce qui est nouveau ou compliqué ? que signalent les sources ?
**Trouver la conséquence :** qui en souffre (chaque partie prenante) ? qu'est-ce que ça coûte (argent, temps, image) ?

**Erreurs fréquentes :** raconter un fait passé au lieu d'un risque ; placer la cause en conséquence ; oublier la conséquence.

## Risque projet ou risque produit ?

> [!warning] Hors cours
> La distinction n'est pas définie dans le chapitre 1 (gestion de projet / IREB) : à confirmer avec l'étude de cas YouBank.

| | Risque **projet** | Risque **produit** |
| --- | --- | --- |
| Quand ? | **Avant / pendant** la mise en place | **Une fois le système en service** |
| Menace | Le **déroulement** : délais, budget, organisation | La **qualité** du système livré |
| Exemples | Retard, acteurs pas prêts, dépassement de budget | Mauvais calcul, fuite de données, panne, erreur d'utilisation |

**Question-test :** le risque existe-t-il encore une fois le système livré et en service ? Non → projet ; oui → produit. On regarde l'**événement**, pas la conséquence.

**Évaluation (même logique que la [[Criticité]]) :**
$$\text{Niveau} = \text{Probabilité} \times \text{Impact}$$
Exemple d'échelle : faible = 1, moyen = 2, fort = 3 ; produit 1 = faible, 2 à 4 = moyen, 6 à 9 = fort.

**Où trouver des risques :** projet → [[Facteurs nuisant au processus d'ingénierie des exigences]] ; produit → les caractéristiques de [[ISO 25010]].
