---
type: concept
matiere: Évaluation de programmes
theme: Outils mathématiques
cours: "[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]"
td: "5 à 8"
resume: "Ou inclusif, implication à prémisse fausse, contraposée contre réciproque, C(n, k) contre n^k, 2^n avec ∅, valeur contre taille"
liens: ["[[Tables de vérité de et, ou, implique]]", "[[Règles de logique usuelles]]", "[[Formules de dénombrement]]", "[[Taille d'un nombre en bits]]", "[[Complexité pseudo-polynomiale]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
- **Le « ou » logique est inclusif.** $x \vee y$ est vrai aussi quand $x$ et $y$ sont vrais tous les deux.
- **$A \Rightarrow B$ n'est faux que si $A$ est vrai et $B$ faux.** Si $A$ est faux, l'implication est vraie.
- **Contraposée et réciproque, ce n'est pas pareil.** La contraposée de $A \Rightarrow B$ est $\neg B \Rightarrow \neg A$ (équivalente). La réciproque $B \Rightarrow A$ n'est pas équivalente.
- **$C(n, k)$ n'est pas $n^k$.** $C(n, k)$ compte des choix sans ordre et sans répétition.
- **$2^n$ compte aussi l'ensemble vide** (et l'ensemble entier).
- **La valeur d'un nombre n'est pas sa taille.** $W = 1\,000\,000$ s'écrit avec seulement environ 20 bits. C'est la clé du piège [[Complexité pseudo-polynomiale|pseudo-polynomial]].
