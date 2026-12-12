---
type: methode
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Diviser les données en partitions traitées de la même façon (valides et invalides, non vides, sans chevauchement) ; une valeur par partition ; couverture = partitions couvertes / partitions identifiées ; each choice pour plusieurs ensembles"
liens: ["[[Analyse des valeurs limites]]", "[[Familles de techniques de test]]"]
tags: [fdt, methode, hors-cours, revision, piege-qcm]
---
Le **partitionnement en classes d'équivalence** divise les données en **partitions** dont tous les éléments sont censés être **traités de la même façon** par l'objet de test. Si une valeur d'une partition révèle un défaut, toute autre valeur de la partition devrait le révéler : **une valeur par partition suffit**.

- Les partitions s'identifient pour toute donnée : entrées, **sorties**, configuration, valeurs internes, temporelles, paramètres d'interface. Elles peuvent être continues ou discrètes, ordonnées ou non, finies ou infinies.
- Elles ne doivent **pas se chevaucher** et ne doivent **pas être vides**.
- **Partition valide** : valeurs que l'objet doit traiter (ou dont la spécification définit le traitement). **Partition invalide** : valeurs à ignorer ou rejeter (ou dont le traitement n'est pas défini).

**Couverture** : les éléments de couverture sont les partitions (valides **et** invalides).

$$\text{couverture} = \frac{\text{partitions couvertes par au moins un cas de test}}{\text{partitions identifiées}}$$

**Plusieurs ensembles de partitions** (plusieurs paramètres) : la couverture **each choice** demande que chaque partition de chaque ensemble soit couverte au moins une fois, **sans** exiger les combinaisons.

**Exemple** : une carte de lavage donne 0 % de remise de 1 à 9 lavages, 10 % de 10 à 29… → choisir une valeur dans chaque tranche. Formulaire avec étage (rez-de-chaussée, premier, deuxième ou plus) et jardin (aucun, petit, grand), où un jardin n'existe qu'au rez-de-chaussée : il faut **4** cas pour couvrir toutes les partitions (RDC + petit, RDC + grand, premier + sans, deuxième + sans).

**Piège** : compter les partitions **effectivement couvertes**, pas le nombre de valeurs testées (deux valeurs dans la même partition n'en couvrent qu'une).
