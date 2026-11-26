---
type: methode
matiere: Évaluation de programmes
theme: Récursivité
cours: "[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]"
td: 5
resume: "Écrire la récurrence, reconnaître la forme, résoudre (Master Theorem ou déroulage), vérifier, conclure"
liens: ["[[Master Theorem]]", "[[Récurrence de type diviser pour régner]]", "[[Récurrences classiques]]", "[[Pièges de la récursivité]]"]
tags: [evalprog, methode, hors-cours, revision]
---
1. **Écrire la récurrence.** On compte le nombre d'appels récursifs, la taille de chaque sous-problème et le coût du travail hors appels. On note aussi le cas de base.
2. **Reconnaître la forme.**
    - La taille est divisée ($n/2$, $n/b$) : on passe à l'étape 3A.
    - La taille diminue de 1 ou 2 ($n-1$, $n-2$) : on passe à l'étape 3B, car le [[Master Theorem]] ne s'applique pas.
3. **Résoudre.**
    - 3A, avec le Master Theorem : on repère $a$, $b$ et $f(n)$, on calcule $\log_b a$, puis on compare $f(n)$ à $n^{\log_b a}$ pour savoir dans quel cas on est.
    - 3B, en déroulant : on calcule $T(1)$, $T(2)$, $T(3)$, $T(4)$, on devine la formule, puis on vérifie qu'elle respecte la récurrence.
4. **Vérifier sur une petite valeur.** On compare avec un calcul à la main (par exemple $n = 4$).
5. **Conclure.** On donne la complexité en $O$ ou en $\Theta$.
