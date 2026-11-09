---
type: concept
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "NSpace(s(n)) ⊆ DSpace(s(n)²), donc PSPACE = NPSPACE"
liens: ["[[Technique de bissection]]", "[[Classes DTime, DSpace, NTime et NSpace]]", "[[Hiérarchie des classes de complexité]]", "[[Machine non déterministe]]"]
tags: [evalprog, concept, theoreme, formule]
---
On a vu que simuler une [[Machine non déterministe|machine non déterministe]] par une machine déterministe peut nécessiter un temps **exponentiel**. Qu'en est-il de l'**espace** ? La réponse, due à **Walter Savitch** (1970), est bien plus optimiste : le non-déterminisme ne coûte que le *carré* de l'espace.

> [!important] À retenir
> **Théorème de Savitch (1970) :** Pour toute fonction $s(n) \ge \log n$ :
>
> $$\text{NSpace}(s(n)) \subseteq \text{DSpace}(s(n)^2)$$
>
> En particulier :
>
> $$\text{PSPACE} = \text{NPSPACE}$$
>
> **L'espace non déterministe polynomial est égal à l'espace déterministe polynomial.** Contrairement au temps, le non-déterminisme n'apporte aucun gain exponentiel en espace.
