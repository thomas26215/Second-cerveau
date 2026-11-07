---
type: methode
matiere: Ingénierie des exigences
theme: Concept d'exigence
chapitre: 1
cours: "[[Chapitre 1 - Introduction à l'ingénieurie des exigences]]"
resume: Haut, moyen, bas niveau, du global au détaillé
liens: ["[[Niveaux d'exigences et raffinement]]", "[[Hiérarchie des exigences agiles]]", "[[Vision du projet]]", "[[Description des exigences]]"]
tags: [idex, methode, hors-cours]
---
# Niveau d'abstraction

Le **niveau d'abstraction** dit à quel point un objectif ou une exigence est **global** ou **détaillé**. Il suit la pyramide des [[Niveaux d'exigences et raffinement]] : peu d'éléments globaux en haut, beaucoup d'éléments détaillés en bas.

| Niveau | Question | Ce qu'on y lit | Ce qu'on n'y lit pas |
| --- | --- | --- | --- |
| **Haut niveau** (métier) | **Pourquoi ?** Quel résultat pour l'organisation ? | Un objectif, un gain, un problème à résoudre | Ni technique, ni interface, ni performance |
| **Moyen niveau** (produit) | **Quoi ?** Que doit faire le système ? | Une fonction, vue par l'utilisateur | Comment elle est construite |
| **Bas niveau** (solution) | **Comment ?** Comment chaque partie fonctionne-t-elle ? | Des règles précises, des contrôles, des détails techniques | Le but global |

**Exemple (application de covoiturage entre étudiants) :**
- haut : « Réduire le nombre de voitures avec une seule personne sur le parking de l'école » ;
- moyen : « L'application permet à un étudiant de publier un trajet » ;
- bas : « Le formulaire refuse un trajet sans heure de départ ».

Passer d'un niveau au niveau en dessous, c'est le **raffinement**.

**Un niveau est relatif.** « De haut niveau » veut dire « plus global que ce qui le détaille ». Une epic, par exemple, est de haut niveau par rapport aux user stories qui la détaillent, sans être une exigence métier ([[Hiérarchie des exigences agiles]]).

**Où on rencontre ces mots :**
- **objectif de haut niveau** = objectif métier, fixé par la [[Vision du projet]] ;
- **exigences de haut niveau** : liste globale, par priorité, du [[Contrat client]], qu'on détaille pendant l'[[Élicitation des exigences]] ;
- on choisit le niveau d'abstraction selon ce qu'on veut décrire ([[Description des exigences]]).

**Test rapide :**
- un résultat pour l'organisation, sans technique → **haut** ;
- ce que fait le système, du point de vue de l'utilisateur → **moyen** ;
- un contrôle, une règle ou un détail technique → **bas**.

> [!warning] Piège de QCM
> La vision = **objectifs de haut niveau**, pas le choix d'une technologie.
