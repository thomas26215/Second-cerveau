---
type: concept
matiere: Évaluation de programmes
theme: Langages formels
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Quatre niveaux imbriqués de langages, chacun avec son reconnaisseur"
liens: ["[[Langage régulier]]", "[[Langage algébrique]]", "[[Langage contextuel]]", "[[Langages reconnus par les machines de Turing]]", "[[Langage formel]]"]
tags: [evalprog, concept, definition]
---
Les machines de Turing ne sont pas les seuls modèles de calcul. Les informaticiens et linguistes ont identifié une **hiérarchie** de classes de langages, chacune associée à un type d'automate de puissance croissante. Cette classification est due à **Noam Chomsky** (1956), initialement développée pour modéliser la grammaire des langues naturelles, puis adoptée par l'informatique théorique.

> [!info] Un peu d'histoire
> Noam Chomsky est surtout connu comme linguiste et intellectuel politique. Mais ses travaux sur les grammaires formelles ont profondément influencé la conception des compilateurs. Chaque fois que votre compilateur vérifie que votre code est syntaxiquement correct, il utilise la théorie des grammaires hors-contexte de Chomsky.
> Le terme *parsing* (analyse syntaxique) vient directement de cette théorie.

> [!important] À retenir
> La **hiérarchie de Chomsky** classe les langages formels en quatre niveaux imbriqués :
>
> | Classe | Grammaire | Reconnaisseur |
> | --- | --- | --- |
> | [[Langage régulier|Langages réguliers]] | Régulière (Type 3) | Automate fini (AF) |
> | [[Langage algébrique|Langages algébriques]] | Hors-contexte (Type 2) | Automate à pile (AP) |
> | [[Langage contextuel|Langages contextuels]] | Contextuelle (Type 1) | Automate linéairement borné |
> | [[Langage récursivement énumérable|Langages récursivement énumérables]] | Sans restriction (Type 0) | [[Machine de Turing]] |
>
> Les inclusions sont **strictes** :
>
> $$\text{Réguliers} \subsetneq \text{Algébriques} \subsetneq \text{Contextuels} \subsetneq \text{RE}$$
