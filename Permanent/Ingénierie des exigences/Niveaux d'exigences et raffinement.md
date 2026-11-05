---
type: concept
matiere: Ingénierie des exigences
theme: Concept d'exigence
chapitre: 1
cours: "[[Chapitre 1 - Introduction à l'ingénieurie des exigences]]"
resume: Métier → produit → solution (Figure 5)
liens: ["[[Hiérarchie des exigences agiles]]", "[[SMART]]", "[[INVEST]]"]
tags: [idex, concept]
---
On part d'un besoin général qu'on découpe en exigences de plus en plus précises : c'est le raffinement. Une exigence métier donne plusieurs exigences produit, qui donnent chacune plusieurs exigences solution (pyramide : peu en haut, beaucoup en bas).

|   |   |   |
|---|---|---|
|Niveau|Question|Exemple TGVMAX|
|**Métier**|Quel est le besoin de l'entreprise ?|Permettre aux 16-27 ans de voyager en illimité avec un abonnement|
|**Produit / système**|Que doit faire le système ?|Le site permet de souscrire un abonnement en ligne|
|**Solution / composant**|Comment chaque partie fonctionne-t-elle en détail ?|Le formulaire refuse la souscription si l'âge dépasse 27 ans|

**Pourquoi c'est important :** le client comprend le haut de la pyramide, le développeur a besoin du bas. Chaque exigence détaillée doit se rattacher à une exigence du niveau au-dessus, sinon elle ne répond à aucun besoin (c'est la « sur-qualité »).

**Formulation du cours (Figure 5) :**
- **Exigence métier** : expression de besoin ou de problème.
- **Exigence produit / système** : raffinement des exigences métier pour étudier les différentes solutions.
- **Exigence solution / composant** : spécifications détaillées pour créer la solution ou chacun de ses composants.
