---
type: concept
matiere: Ingénierie des exigences
theme: Qualité des exigences
chapitre: 1
cours: "[[Chapitre 1 - Introduction à l'ingénieurie des exigences]]"
resume: Qualité d'une exigence ou user story
liens: ["[[SMART]]", "[[User story]]", "[[Qualité d'un ensemble d'exigences]]"]
tags: [idex, concept, piege-qcm]
---
|   |   |   |   |
|---|---|---|---|
|Lettre|Critère|Signification|Violation (TGVMAX)|
|**I**|Indépendante|Réalisable sans attendre une autre|Deux exigences qui se supposent l'une l'autre|
|**N**|Négociable|Les détails se discutent avec le client|Imposer une technologie sans raison|
|**V**|Valuable|Apporte de la valeur au client|« Migrer vers PostgreSQL » sans bénéfice visible|
|**E**|Estimable|L'équipe peut évaluer le travail|« Améliorer l'expérience utilisateur »|
|**S**|Small enough|Réalisable en peu de temps|« Créer tout le système d'abonnement »|
|**T**|Testable|Vérifiable objectivement|« Le site doit être agréable »|

**Précisions du cours :**
- **I** : chaque exigence est **unique et non redondante**. Pour les user stories : elles peuvent être implémentées **dans n'importe quel ordre** ; si deux stories sont très dépendantes, on les combine ou on les place dans des sprints identiques ou consécutifs.
- **N** : une story n'est **pas un contrat** ; elle peut être réécrite ou rejetée tant qu'elle est dans le backlog.
- **V** : piège typique, découper par **couche technique** (une base de données seule n'apporte rien sans la présentation).
- **E** : une estimation impossible vient souvent d'un **manque d'information** ; une story non estimable n'est jamais planifiée.
- **S** : au plus **quelques semaines/homme** de travail (parfois quelques jours/homme) ; les grandes stories doivent être découpées.
- **T** : une story n'est « finie » que **testée avec succès** ; écrire les tests tôt aide (TDD).
