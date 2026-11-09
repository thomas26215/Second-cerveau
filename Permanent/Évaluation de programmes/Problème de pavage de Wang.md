---
type: exemple
matiere: Évaluation de programmes
theme: Décidabilité
chapitre: 1
cours: "[[Chapitre 1 - Introduction à l'évaluation de programmes]]"
resume: "Paver le plan avec un ensemble de tuiles : problème indécidable (Berger, 1966)"
liens: ["[[Problème décidable et indécidable]]", "[[Inexistence d'un algorithme]]", "[[Instance d'un problème]]"]
tags: [evalprog, exemple, histoire]
---
Imaginez un jeu de tuiles carrées. Chaque côté d'une tuile est d'une certaine couleur. Les règles sont simples : vous devez recouvrir tout le plan infini avec ces tuiles, sans les faire pivoter, en les plaçant côte à côte de sorte que les couleurs des côtés qui se touchent soient identiques.

![[Pavage - instance avec solution.png]]

*Figure : Une instance du problème de pavage pour laquelle une solution existe.*

![[Pavage - instance sans solution.png]]

*Figure : Une instance du problème de pavage pour laquelle aucune solution n'existe.*

![[Pavage - solution de la première instance.png]]

*Figure : Solution pour la première instance.*

La question que l'on se pose est la suivante : pour un ensemble donné de tuiles, est-il possible de paver le plan ?

Au début des années 1960, le logicien Hao Wang étudie ce problème. Il observe que tous les exemples qu'il connaît de pavages réussis ont une propriété particulière : ils sont périodiques. Cela signifie qu'à partir d'un certain point, le motif de tuiles se répète identiquement à l'infini, comme un papier peint. Wang formule alors une conjecture, connue sous le nom de conjecture de Wang :

*Si un ensemble fini de tuiles permet de paver le plan, alors il en existe forcément un pavage périodique.*

Si cette conjecture était vraie, le problème de savoir si un ensemble pave le plan deviendrait potentiellement plus simple. Il suffirait de chercher un motif de base qui se répète.

En 1966, Robert Berger, un doctorant de Wang, démontre que la conjecture de son directeur de thèse est fausse. Pour cela, il construit un ensemble colossal de 20 426 tuiles qui possède une propriété extraordinaire :

Il pave le plan : on peut disposer ces tuiles à l'infini en respectant toutes les règles.

Mais il le fait uniquement de manière apériodique : le motif obtenu ne se répète jamais. Il n'y a pas de "motif de base" qui se répète. Le pavage est là, il est infini, mais il est unique et sans cesse changeant.

Mais Berger ne s'arrête pas là. Il va utiliser cette propriété d'apériodicité pour établir un résultat bien plus profond et fondamental. Il montre que le problème du pavage de Wang est [[Problème décidable et indécidable|indécidable]]. Autrement dit, il n'existe et il n'existera aucun algorithme universel capable de répondre correctement à la question "cet ensemble de tuiles pave-t-il le plan ?" pour tous les ensembles de tuiles possibles.
