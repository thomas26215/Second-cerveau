---
type: cours
matiere: Ingénierie des exigences
chapitre: 1
titre: Introduction à l'ingénierie des exigences
moc: "[[MOC Ingénierie des exigences]]"
examen: 2027-01-27
tags: [idex, cours]
---
Fil conducteur : du besoin à la solution, puis comment bien écrire, prioriser et gérer les exigences. Exemple unique : l'application TGVMAX de la SNCF.

## 1. Fondamentaux

![[Besoin, problème, produit d'activité et solution]]

### Le risque de la non-qualité (Figure 1)

![[Risque de la non-qualité]]

### Concept d'exigence

![[Exigence]]

## 2. Classification des exigences par type

![[Types d'exigences]]

### Exigences internes et externes (Figure 4)

![[Exigence interne et externe]]

## 3. Niveaux d'exigences et raffinement

![[Niveaux d'exigences et raffinement]]

## 4. Attributs des exigences

![[Attributs d'une exigence]]

### Priorité : la méthode MoSCoW

![[MoSCoW]]

### Criticité (approche par le risque, plutôt cycle en V)

![[Criticité]]

### Valeur métier (plutôt Agile)

![[Valeur métier]]

### Statut

![[Statut d'une exigence]]

## 5. Qualité des exigences

![[Qualité des exigences]]

### INVEST : une exigence prise seule

![[INVEST]]

### Ensemble d'exigences

![[Qualité d'un ensemble d'exigences]]

### Vérification et validation

![[Vérification et validation]]

## 5 bis. Standards et normes 💡

![[Normes et standards de l'ingénierie des exigences]]

## 5 ter. Contexte : analyse métier et processus connexes

L'ingénierie des exigences **n'est pas isolée** : elle est liée à d'autres disciplines tout au long du développement.

### Analyse métier

![[Analyse métier]]

### Processus connexes (Figure 10)

![[Processus connexes à l'ingénierie des exigences]]

## 6. Processus d'ingénierie des exigences

![[Ingénierie des exigences]]

### Ce qui fait varier le processus selon les organisations

![[Facteurs de variation du processus d'ingénierie des exigences]]

### Tableau entrées / activités / sorties (processus générique)

![[Processus générique d'ingénierie des exigences]]

### Facteurs qui nuisent au processus 🎯

![[Facteurs nuisant au processus d'ingénierie des exigences]]

### Développement des exigences

![[Étapes du développement des exigences]]

### Gestion des exigences

![[Gestion des exigences]]

### Les deux rôles

![[Rôles en ingénierie des exigences]]

## 7. Cycle en V, Agile et user stories

### Cycle en V vs Agile (Scrum)

![[Cycle en V et Agile]]

![[Cycle en V]]

![[Scrum]]

### User story et critères d'acceptation

![[User story]]

![[Critères d'acceptation]]

### Hiérarchie agile (équivalent du raffinement)

![[Hiérarchie des exigences agiles]]

### Bonnes pratiques

![[Bonnes pratiques des user stories]]

### L'ingénierie des exigences en Agile (section 4.3 du cours)

![[Ingénierie des exigences en Agile]]

### Facteurs de réussite et de risque d'un projet Agile 🎯

![[Facteurs de réussite et de risque en Agile]]

### Exercice corrigé : YouBank

> En tant que commerçant partenaire de YouBank, je peux m'assurer que mes clients vont bien rembourser le crédit à la consommation qu'ils vont contracter afin de ne pas causer préjudice à la banque.

|   |   |   |
|---|---|---|
|Critère|Respecté ?|Pourquoi|
|**I**|Discutable|Dépend de tout le système d'évaluation du crédit|
|**N**|Oui|Peut se discuter|
|**V**|Mal placée|La valeur va à la banque, pas au commerçant|
|**E**|Non|« S'assurer du remboursement » est trop vague pour être chiffré|
|**S**|Non|Scoring, vérification des revenus, historique bancaire : énorme|
|**T**|Non|Impossible de tester à l'avance qu'un client remboursera|

Le fond du problème : la story est irréaliste, car le commerçant ne peut pas garantir un remboursement ; c'est le rôle de la banque d'évaluer le risque.

**Version réaliste :** en tant que commerçant partenaire, je veux obtenir une réponse de pré-acceptation de YouBank pendant que mon client est en magasin, afin de savoir immédiatement si je peux lui proposer le crédit.

Critères d'acceptation : réponse en moins de 2 minutes ; réponse parmi « accepté », « refusé », « étude complémentaire nécessaire » ; le commerçant ne voit pas les données financières détaillées du client.

## 7 bis. Les risques : ce que dit le cours (utile pour le Devoir 1)x&

![[Risque projet et risque produit]]

## 8. SMART et révision

### SMART (à vérifier avec ton PDF)

![[SMART - questions à se poser]]

### Questions de révision

1. Quelle est la chaîne entre besoin, problème, produit d'activité et solution ?
2. Citez les quatre familles d'exigences et un exemple de chacune.
3. Que signifient le « S » d'INVEST et le « S » de MoSCoW ?
4. Comment calcule-t-on la criticité et la valeur métier ?
5. Quelle différence entre vérification et validation ?
6. Quels sont les quatre critères d'un ensemble d'exigences ?
7. Quelles sont les trois parties d'une user story, et pourquoi lui ajouter des critères d'acceptation ?
8. Dans quel cycle écrit-on toutes les exigences au début ?
9. Quelle est la différence entre une exigence interne et une exigence externe ?
10. Quels sont les 3 attributs courants d'une exigence selon le cours ?
11. Quelle norme remplace IEEE 830, 1233 et 1362 ? Quelle différence entre ISO 12207 et ISO 15288 ?
12. Qu'est-ce que l'analyse métier ? Donnez l'objectif métier de YouBank.
13. Citez 4 processus connexes à l'ingénierie des exigences et leur lien.
14. Quels sont les 3 facteurs qui font varier le processus d'IE d'une organisation à l'autre ?
15. Citez 2 facteurs internes et 2 facteurs externes qui nuisent au processus d'IE.
16. Quelles sont les définitions exactes du gestionnaire et du développeur d'exigences ?
17. Citez 3 rôles des testeurs dans la revue des user stories.
18. Citez 2 facteurs de réussite et 2 facteurs de risque d'un projet Agile.