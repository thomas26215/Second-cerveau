---
type: exercice
matiere: Évaluation de programmes
chapitre: 2
cours: "[[Chapitre 2 - Les machines de Turing]]"
resume: "Vrai ou faux sur les machines de Turing"
liens: ["[[Machine de Turing]]", "[[Fonction de transition]]", "[[Machine non déterministe]]", "[[Langage décidable]]", "[[Thèse de Church-Turing]]"]
tags: [evalprog, exercice, quiz]
---
> [!question] Quiz rapide
> Vrai ou faux ?
> - a) Une machine de Turing a une mémoire finie.
> - b) Si $\delta(q, a)$ n'est pas définie, la machine s'arrête.
> - c) Une machine de Turing non déterministe est plus puissante qu'une machine déterministe (elle reconnaît plus de langages).
> - d) Le langage reconnu par une machine de Turing est toujours décidable.
> - e) La thèse de Church-Turing affirme que Python est le meilleur langage de programmation.

> [!success]- Réponse
> - a) **Faux.** Le ruban est infini. C'est l'ensemble des *états* qui est fini.
> - b) **Vrai.** La machine ne sait pas quoi faire, elle s'arrête.
> - c) **Faux.** Elles reconnaissent les *mêmes* langages. La machine non déterministe peut juste être plus rapide (ou pas, c'est justement la question P vs NP !).
> - d) **Faux.** Un langage reconnu n'est pas forcément décidable. La machine pourrait boucler sur certains mots non reconnus. Pour être décidable, il faut que la machine s'arrête sur *tous* les mots.
> - e) **Faux.** La thèse dit que tout ce qui est calculable peut l'être par une machine de Turing, quel que soit le langage.
