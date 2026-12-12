---
type: exemple
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation gloutonne
chapitre: 4
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Choisir le plus d'activités compatibles : le critère « finit le plus tôt » est optimal (preuve par échange puis par l'absurde) ; durée ou date de début ne le sont pas ; O(n) après un tri en O(n log n)"
liens: ["[[Prouver qu'un algorithme glouton est optimal ou non]]", "[[Programmation gloutonne]]"]
tags: [agc, exemple, hors-cours, revision]
---
**Problème** : $n$ activités $a_i$ avec une date de début $d_i$ et une date de fin $f_i$, une seule ressource. $a_i$ et $a_j$ sont **compatibles** si $f_i \le d_j$ ou $f_j \le d_i$. On veut le **plus grand** ensemble d'activités compatibles.

**Le choix du critère compte**
- Par **durée croissante** : pas optimal (5 activités au lieu de 6 sur un contre-exemple).
- Par **date de début** : pas optimal non plus.
- Par **date de fin croissante** (celle qui finit le plus tôt d'abord) : **optimal**.

**Algorithme** (activités triées par date de fin croissante)

```
Fonction activiteChoixGlouton(s, f)       // s : débuts, f : fins, triées par fin
début
  n ← s.size()
  A.add(0)                                // la première activité est toujours prise
  i ← 0                                   // dernière activité choisie
  pour m de 1 à n − 1 faire
    si f[i] ≤ s[m] alors                  // a_m commence après la fin de a_i
      A.add(m)
      i ← m
  retourner A
```

Complexité $O(n)$, plus le tri en $O(n \log n)$.

**Preuve d'optimalité**
1. **Choix glouton** : soit $X$ une solution optimale. Si elle ne contient pas $a_1$ (qui finit le plus tôt), on remplace sa première activité par $a_1$ : $a_1$ finit avant, donc rien n'est perturbé et $X$ garde le même nombre d'activités. Il existe donc une solution optimale qui contient $a_1$.
2. **Sous-structure optimale, par l'absurde** : $X_1 = X - a_1$ est optimale pour les activités qui commencent après $f_1$. Sinon, une meilleure solution $X_2$ donnerait $X_3 = X_2 + a_1$ avec $|X_3| > |X|$, ce qui contredit l'optimalité de $X$.
3. On répète l'argument de proche en proche : la solution gloutonne est optimale.
