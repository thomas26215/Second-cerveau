---
type: concept
matiere: Évaluation de programmes
theme: NP-complétude
chapitre: 5
cours: "[[Chapitre 5 - P vs NP]]"
resume: "SAT est NP-complet : tout calcul se traduit en une formule en FNC"
liens: ["[[Problème SAT]]", "[[Problème NP-complet]]", "[[Machine non déterministe]]", "[[Forme normale conjonctive]]"]
tags: [evalprog, concept, theoreme, histoire]
---
> [!important] À retenir
> **Théorème de Cook-Levin :** Le problème [[Problème SAT|SAT]] est [[Problème NP-complet|$\mathcal{NP}$-complet]].

C'est un résultat historique. Il a été prouvé indépendamment par Stephen Cook (1971) et Leonid Levin (1973). Il montre que SAT est “le plus difficile” des problèmes de $\mathcal{NP}$.

**Que dit la preuve ?** Pour **tout** problème $L \in \mathcal{NP}$ et **tout** mot $\omega$, on peut construire (en temps polynomial) une formule en FNC qui est satisfaisable si et seulement si $\omega \in L$.

> [!important] À retenir
> **Esquisse de la preuve de Cook-Levin :**
> Soit $L \in \mathcal{NP}$. Par définition, il existe une machine de Turing non déterministe $M$ qui décide $L$ en temps $p(n)$ (polynomial). On construit une formule booléenne $\varphi$ qui *encode le calcul* de $M$ sur $\omega$ :
> 1. **Variables.** On introduit des variables booléennes pour encoder, à chaque instant $t \in \{0, \ldots, p(n)\}$ :
>     - l'état de la machine : $\text{etat}_{t,q}$ (“la machine est dans l'état $q$ au temps $t$”),
>     - la position de la tête : $\text{tete}_{t,i}$ (“la tête est sur la case $i$ au temps $t$”),
>     - le contenu du ruban : $\text{ruban}_{t,i,a}$ (“la case $i$ contient le symbole $a$ au temps $t$”).
> 2. **Clauses.** On ajoute des clauses qui garantissent :
>     - la configuration initiale est correcte ($\omega$ sur le ruban, état $q_0$, tête en position 0),
>     - chaque transition respecte la fonction $\delta$,
>     - la machine est dans exactement un état, la tête est en exactement une position, chaque case contient exactement un symbole,
>     - au temps final, la machine est dans un état acceptant.
> 3. **Résultat.** $\varphi$ est satisfaisable $\Leftrightarrow$ il existe un calcul acceptant de $M$ sur $\omega$ $\Leftrightarrow$ $\omega \in L$.
>
> Le nombre de variables et de clauses est **polynomial** en $n$ (car $p(n)$ est polynomial et le nombre d'états et de symboles est constant). La construction est donc polynomiale.

Cela signifie que SAT est un “problème universel” pour $\mathcal{NP}$ : tout problème de $\mathcal{NP}$ peut être “traduit” en SAT.

> [!info] Un peu d'histoire
> Stephen Cook a prouvé ce théorème en 1971. Au début, la communauté n'a pas immédiatement saisi la portée du résultat. C'est Richard Karp qui, un an plus tard, a montré que 21 problèmes classiques étaient $\mathcal{NP}$-complets en les réduisant les uns aux autres (et ultimement à SAT). C'est à ce moment-là que le monde de l'informatique théorique a compris l'importance de la NP-complétude.
