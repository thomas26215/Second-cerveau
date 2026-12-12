---
type: methode
matiere: Algorithmes sur les graphes et combinatoire
theme: Programmation dynamique
chapitre: 3
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "4 étapes : sous-structure optimale, récurrence, calcul ascendant avec tableau, construction de la solution ; exemple du sac à dos en O(nP)"
liens: ["[[Programmation dynamique]]", "[[Mémoïsation]]", "[[Réussir l'examen d'AGC]]", "[[Problème du sac à dos]]"]
tags: [agc, methode, hors-cours, revision]
---
**Les 4 étapes**, qui sont aussi les questions de l'examen :

1. **Caractériser la structure d'une solution optimale** : montrer que le problème se décompose en sous-problèmes et que la solution optimale ne dépend que des solutions **optimales** de ces sous-problèmes. Rédiger : « la solution optimale pour $(i, \dots)$ s'obtient à partir de la meilleure solution pour … ; si une meilleure sous-solution existait, on obtiendrait une meilleure solution globale, ce qui est absurde ».
2. **Définir récursivement la valeur optimale** : une formule avec ses **cas de base**. Montrer ensuite sur un petit exemple que la récursion directe **recalcule** plusieurs fois la même valeur (dessiner l'arbre des appels), d'où une complexité exponentielle.
3. **Calculer la valeur optimale de façon ascendante** : choisir un tableau (une case par sous-problème), l'ordre de remplissage (chaque case ne dépend que de cases déjà remplies), écrire l'algorithme et donner sa complexité (nombre de cases × coût d'une case).
4. **Construire une solution optimale** : retrouver les choix faits, en remontant le tableau ou avec un tableau des prédécesseurs. Nécessaire seulement si l'on veut la solution elle-même (le chemin) et pas seulement sa valeur.

**Exemple : le sac à dos** (capacité $P$, objets de poids $p_i$ et de valeur $v_i$, chacun en un exemplaire).
- Structure : pour l'objet $i$, soit il est pris (il reste le sac de capacité $P - p_i$ avec les objets sans $i$), soit il ne l'est pas (capacité $P$, objets sans $i$).
- Récurrence, avec $V[i][c]$ la meilleure valeur avec les $i$ premiers objets et une capacité $c$ :

$$V[i][c] = \begin{cases} 0 & \text{si } i = 0 \\ V[i-1][c] & \text{si } p_i > c \\ \max\big(V[i-1][c],\ V[i-1][c - p_i] + v_i\big) & \text{sinon} \end{cases}$$

- Tableau de $(n + 1) \times (P + 1)$ cases remplies ligne par ligne : complexité $O(nP)$.
- Contenu du sac : partir de $V[n][P]$ ; si $V[i][c] \ne V[i-1][c]$, l'objet $i$ est pris et on continue en $V[i-1][c - p_i]$.
- Avec un sac de 10 kg et les objets (valeur, poids) $(3, 2)$, $(5, 3)$, $(8, 5)$, $(10, 6)$, l'optimum vaut 16 (objets 1, 2 et 3).
