---
type: methode
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Tester les bornes des partitions ordonnées ; BVA à 2 valeurs : la borne et son voisin de la partition adjacente ; à 3 valeurs : la borne et ses deux voisins (plus rigoureuse) ; couverture = valeurs couvertes / valeurs identifiées"
liens: ["[[Partitions d'équivalence]]", "[[Familles de techniques de test]]"]
tags: [fdt, methode, hors-cours, revision, piege-qcm]
---
L'**analyse des valeurs limites** (BVA) teste les **bornes** des partitions d'équivalence. Elle ne s'applique qu'aux partitions **ordonnées**. Les valeurs minimale et maximale d'une partition sont ses **valeurs limites**. Les développeurs se trompent plus souvent aux bornes : on trouve des bornes **déplacées** (au-dessus ou en dessous) ou **oubliées**.

- **BVA à 2 valeurs** : pour chaque valeur limite, **deux** éléments de couverture : la **valeur limite** et son **plus proche voisin dans la partition adjacente**.
- **BVA à 3 valeurs** : pour chaque valeur limite, **trois** éléments : la valeur limite et **ses deux voisins**. Plus rigoureuse : si `x ≤ 10` est codé `x = 10`, les tests à 2 valeurs (10 et 11) passent, mais 9 révèle le défaut.

$$\text{couverture} = \frac{\text{valeurs limites (et voisins) testées}}{\text{valeurs limites (et voisins) identifiées}}$$

**Exemple à 2 valeurs** : longueur de mot de passe valide de 6 à 12 caractères. Partitions : {0..5}, {6..12}, {13..}. Valeurs limites : 0, 5, 6, 12, 13 (5 et 6, 12 et 13 sont voisins mutuels). À 3 valeurs, il faut aussi 1, 4, 7, 11, 14.

**Exemple de calcul** : notes finales en tranches 0-50, 51-60, 61-70, 71-80, 81-90, 91-100 → **12** valeurs limites (0, 50, 51, 60, 61, 70, 71, 80, 81, 90, 91, 100). Des tests sur 91, 50, 81, 60, 70, 51 couvrent 6/12 = **50 %**.

**Piège** : à 2 valeurs, deux bornes adjacentes (50 et 51) sont chacune la voisine de l'autre : on ne compte pas de valeurs supplémentaires.
