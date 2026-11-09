---
type: methode
matiere: Évaluation de programmes
theme: Classes de complexité
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Chercher une configuration au milieu, récursivement, en réutilisant l'espace"
liens: ["[[Théorème de Savitch]]", "[[Configuration d'une machine de Turing]]"]
tags: [evalprog, methode, formule]
---
Comment simuler de façon déterministe un calcul non déterministe avec si peu d'espace supplémentaire ? L'idée clé : au lieu d'explorer les chemins de calcul un par un (ce qui prendrait de l'espace exponentiel pour tout mémoriser), on **bisecte** le calcul.

On se pose la question : “Peut-on passer de la [[Configuration d'une machine de Turing|configuration]] $C_1$ à la configuration $C_2$ en au plus $t$ étapes ?” On note cette propriété Reach$(C_1, C_2, t)$.

> [!important] À retenir
> **Récursion de bissection :**
>
> $$\text{Reach}(C_1, C_2, t) \iff \exists C_m : \text{Reach}(C_1, C_m, \lceil t/2 \rceil) \land \text{Reach}(C_m, C_2, \lfloor t/2 \rfloor)$$
>
> On cherche une configuration intermédiaire $C_m$ au milieu du chemin de calcul. Si elle existe, on résout récursivement les deux moitiés.

**Analyse de l'espace :**

- La récursion a une profondeur $\log_2(t)$ niveaux.
- À chaque niveau, on mémorise trois configurations ($C_1$, $C_m$, $C_2$), soit $O(s(n))$ espace par niveau.
- Espace total : $O(s(n) \cdot \log t)$.

Le nombre maximal de configurations distinctes d'une machine utilisant $s(n)$ espace est $2^{O(s(n))}$, donc $t \le 2^{O(s(n))}$ et $\log t = O(s(n))$. L'espace total est $O(s(n)^2)$. C'est bien la borne du [[Théorème de Savitch|théorème]].

> [!note] Pause café
> Imaginez un GPS non déterministe qui “essaie” toutes les routes simultanément. Une approche naïve mémoriserait *tous* les chemins possibles ; un espace exponentiel. Savitch dit : mémorisez seulement le point de départ, la destination, et la longueur maximale du trajet. Puis cherchez un point intermédiaire, récursivement. Chaque sous-problème est de moitié plus petit. L'espace utilisé est **quadratique** en la taille du problème, jamais exponentiel.
> L'astuce est qu'on peut *réutiliser l'espace* d'un appel récursif à l'autre (effacer et réécrire), alors que le temps, une fois consommé, est perdu.
