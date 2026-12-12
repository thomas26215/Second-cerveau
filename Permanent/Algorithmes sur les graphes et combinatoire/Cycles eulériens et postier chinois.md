---
type: concept
matiere: Algorithmes sur les graphes et combinatoire
theme: Cycles
chapitre: 5
cours: "[[Fiche de révision - Algorithmes sur les graphes et combinatoire]]"
resume: "Cycle eulérien : chaque arête une fois ; existe ssi connexe et tous les degrés pairs ; parcours eulérien ssi au plus 2 sommets de degré impair ; Hierholzer, Fleury ; postier chinois"
liens: ["[[Distance, diamètre et degré]]", "[[Cycles hamiltoniens et approximation du voyageur de commerce]]", "[[Chemin, chaîne, cycle et circuit]]"]
tags: [agc, concept, hors-cours, revision, piege-qcm]
---
- **Cycle eulérien** : cycle qui passe **une et une seule fois par chaque arête** (il peut repasser par un même sommet). Un graphe qui en a un est **eulérien**.
- **Théorème d'Euler** : un graphe admet un cycle eulérien **si et seulement s'il est connexe et que tous ses sommets sont de degré pair**.
- **Parcours eulérien** (pas forcément fermé) : existe si et seulement si le graphe est connexe et a **au plus deux** sommets de degré impair. Il commence et finit sur ces deux sommets.
- **Algorithme de Hierholzer** : partir d'un sommet et suivre des arêtes non marquées jusqu'à revenir au départ (c'est forcé, les degrés étant pairs), puis greffer de nouveaux cycles depuis les sommets qui ont encore des arêtes libres. Complexité **linéaire** en nombre d'arêtes.
- **Algorithme de Fleury** : choisir en priorité une arête dont la suppression ne déconnecte pas le graphe (pas un « pont »).
- **Postier chinois** : parcourir toutes les arêtes d'un graphe **non eulérien** au moindre coût, en repassant par certaines. On apparie au mieux les sommets de degré impair et on double les chemins qui les relient : le graphe devient eulérien.
- Les ponts de Königsberg n'ont pas de solution : ce graphe a des sommets de degré impair.

La recherche d'un cycle eulérien est **polynomiale**, alors que celle d'un cycle hamiltonien de longueur minimale est **NP-complète**.
