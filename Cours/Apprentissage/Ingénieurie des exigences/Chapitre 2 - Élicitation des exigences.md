---
type: cours
matiere: Ingénierie des exigences
chapitre: 2
titre: Élicitation des exigences
moc: "[[MOC Ingénierie des exigences]]"
examen: 2027-01-27
tags: [idex, cours]
---
 
Fil conducteur : avant d'écrire des exigences, il faut savoir **qui** interroger (parties prenantes), **comment** les faire parler (techniques d'élicitation), **quoi** distinguer (fonctionnel / non fonctionnel) et **comment l'écrire** (description). Exemple fil rouge : l'application TGVMAX de la SNCF, plus l'étude de cas « Crédit à la consommation » (YouBank) du cours.

**Légende :** 🎯 = à savoir par cœur pour le contrôle · 💡 = à comprendre, pas à réciter · les exemples TGVMAX sont repliés (clic pour ouvrir) : ils aident à comprendre mais ne sont pas dans le cours.

> [!summary] L'essentiel en 1 minute
> 1. **Éliciter** = collecter, expliciter, préciser les exigences. C'est la **1re étape** du développement des exigences.
> 2. **Partie prenante** = affectée par le résultat **ou** responsable du résultat. Côté client **et** côté fournisseur. Client ≠ utilisateur.
> 3. Le client s'exprime via le **contrat** et la **vision** (objectifs [[Objectif de haut niveau|de haut niveau]], rendus **SMART**).
> 4. **10 techniques** en 4 familles : **demander, réunir, s'immerger, réutiliser l'existant**. On les combine.
> 5. **Fonctionnelle** = ce que FAIT le système. **Non fonctionnelle** = COMMENT il le fait (ISO 25010).
> 6. Une exigence écrite contient toujours **acteur + action + objectif**.

## 1. Le développement des exigences 💡

![[Développement des exigences]]

## 2. Élicitation des exigences

![[Élicitation des exigences]]

## 3. Identification des parties prenantes

### 3.1 Définition 🎯

![[Partie prenante]]

### 3.2 Le client

![[Client]]

### 3.3 Source 1 : le contrat (ou accord)

![[Contrat client]]

### 3.4 Source 2 : la vision du projet

![[Vision du projet]]

![[SMART]]

### 3.5 Procédure d'identification et d'évaluation des parties prenantes 🎯

![[Identification des parties prenantes]]

### 3.6 Méthode du questionnaire : les 14 questions 💡

![[Questions pour identifier les parties prenantes]]

### 3.7 Les acteurs autour de l'ingénieur des exigences 💡

![[Acteurs autour de l'ingénieur des exigences]]

### 3.8 Mindmap des parties prenantes (étude de cas YouBank, « Offre de crédit »)

![[Carte des parties prenantes YouBank]]

## 4. Techniques d'élicitation des exigences

![[Techniques d'élicitation]]

### 4.1 Demander

![[Techniques d'élicitation - demander]]

### 4.2 Réunir

![[Techniques d'élicitation - réunir]]

### 4.3 S'immerger

![[Techniques d'élicitation - s'immerger]]

### 4.4 S'appuyer sur l'existant

![[Techniques d'élicitation - s'appuyer sur l'existant]]

### 4.5 Quelle technique pour quelle situation ? 🎯

![[Choisir une technique d'élicitation]]

## 5. Exigences fonctionnelles et non fonctionnelles 🎯

![[Exigence fonctionnelle et non fonctionnelle]]

### Norme ISO/IEC 25010 🎯

![[ISO 25010]]

## 6. Description des exigences

![[Description des exigences]]

### 6.1 Les 4 approches 🎯

![[Approches de description des exigences]]

### 6.2 Gabarits de phrases (modèles textuels)

![[Gabarits de phrases d'exigence]]

### 6.3 Modèles graphiques

![[Modèles graphiques]]

## 7. Synthèse et révision

- L'élicitation est la **première étape** du développement des exigences : collecter, expliciter, préciser.
- L'étape clé est l'**identification des parties prenantes** : en oublier une, c'est risquer des exigences **incomplètes** et des **demandes de modification tardives**.
- Le but : trouver toutes les fonctions, caractéristiques, limitations et attentes, mais aussi **exclure ce que le client ne veut pas**, et orienter les exigences vers la **vision** du projet.

> [!warning] Pièges de QCM fréquents
> - Les parties prenantes s'identifient côté **client ET fournisseur** (pas « d'abord » l'un des deux). Partie prenante n'est **pas** synonyme de client.
> - La vision = **objectifs [[Objectif de haut niveau|de haut niveau]]**, pas le choix d'une technologie.
> - Une exigence fonctionnelle dit **ce que le système fait**, pas « de quelles fonctions il est composé » ni « comment il fonctionne ».
> - « Détailler les exigences de haut niveau » est une activité de l'**élicitation** ; la traçabilité relève de la **gestion** des exigences.

### Questions de révision (clique pour voir la réponse)

> [!question]- 1. Quelles sont les quatre étapes du développement des exigences, et pourquoi ne sont-elles pas linéaires ?
> Élicitation, analyse, spécification, vérification et validation. Les exigences changent souvent et se raffinent par itérations.

> [!question]- 2. Que signifie « éliciter » ? Quelles sont les entrées et les sorties de l'élicitation ?
> Collecter, expliciter, préciser. Entrées : besoin métier, définition initiale du périmètre, parties prenantes. Sorties : exigences métier, limitations, hypothèses.

> [!question]- 3. Qu'est-ce qu'une partie prenante ? Donnez un exemple où le client n'est pas l'utilisateur.
> Personne, groupe ou organisation affectée par le résultat ou responsable du résultat. Exemple : l'acheteur d'une entreprise commande un logiciel utilisé par d'autres salariés.

> [!question]- 4. Quelles sont les deux sources d'expression des besoins du client ? Que doit contenir le contrat ?
> Le contrat et la vision. Contrat : description de la solution, exigences priorisées, critères d'acceptation, livrables, calendrier, autres besoins et attentes, prix.

> [!question]- 5. Que signifie SMART ? À quoi s'applique-t-il, par opposition à INVEST ?
> Spécifique, Mesurable, Atteignable, Réaliste, Temporellement défini. SMART s'applique aux objectifs métier issus de la vision ; INVEST aux exigences et user stories.

> [!question]- 6. Citez les 7 étapes de la procédure d'identification des parties prenantes.
> Identifier, classifier, déterminer les relations, identifier les conflits potentiels, analyser les conflits et trouver le gagnant-gagnant, identifier celles qui réduisent les risques pour les impliquer, identifier leurs points de vue.

> [!question]- 7. Quelle technique choisir pour des connaissances implicites ? Pour résoudre un conflit ? En Agile ?
> Apprentissage (ou observation). Brainstorming. Représentant client sur site.

> [!question]- 8. Quel est l'inconvénient principal des cas d'utilisation ? Et de la réutilisation ?
> Cas d'utilisation : inadaptés aux exigences surtout non fonctionnelles. Réutilisation : coût élevé du premier projet, gestion du changement coûteuse si exigences trop détaillées.

> [!question]- 9. Quelle différence entre exigence fonctionnelle et non fonctionnelle ? Citez les 7 caractéristiques non fonctionnelles d'ISO/IEC 25010.
> Fonctionnelle = ce que fait le système ; non fonctionnelle = comment il fonctionne. Efficience des performances, compatibilité, facilité d'utilisation, fiabilité, sécurité, maintenabilité, portabilité.

> [!question]- 10. Quelles sont les 3 informations obligatoires d'un gabarit d'exigence ? Écrivez une exigence au format cas d'utilisation et au format user story.
> Acteur, action, objectif. Voir les exemples TGVMAX de la section 6.2.

> [!question]- 11. Citez les 4 familles de techniques d'élicitation et leur point faible commun.
> Demander (motivation), réunir (équipes dispersées), s'immerger (coût, danger), s'appuyer sur l'existant (l'existant doit être adapté et à jour).

> [!question]- 12. Quelles sont les 4 approches de description des exigences ?
> Langage naturel, modèles textuels, modèles graphiques, représentations complémentaires (dessins, maquettes, prototypes).
