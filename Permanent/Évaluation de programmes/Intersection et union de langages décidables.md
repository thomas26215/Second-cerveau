---
type: concept
matiere: Évaluation de programmes
theme: Décidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "Elles sont décidables : on combine les deux machines"
liens: ["[[Langage décidable]]", "[[Complémentaire d'un langage décidable]]"]
tags: [evalprog, concept, methode]
---
- **Intersection** : on fait tourner $M_1$ sur le mot. Si $M_1$ accepte, on fait tourner $M_2$. Le mot est accepté seulement si les *deux* machines acceptent.
- **Union** : on fait tourner $M_1$ et $M_2$ “en parallèle” (sur deux copies du mot). Le mot est accepté si *au moins une* machine accepte.

> [!question] Quiz rapide
> Si $L_1$ et $L_2$ sont décidables, lesquels de ces langages sont décidables ?
> - a) $\overline{L_1}$ (le complémentaire)
> - b) $L_1 \cap L_2$ (l'intersection)
> - c) $L_1 \cup L_2$ (l'union)
> - d) Tous les précédents

> [!success]- Réponse
> **d)** Tous ! Les langages décidables sont fermés par complémentation, intersection et union.
