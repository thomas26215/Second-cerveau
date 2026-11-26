---
type: fiche
matiere: Évaluation de programmes
titre: "Décidabilité : diagonalisation, réductions et Rice"
td: 6
moc: "[[MOC Évaluation de programmes]]"
resume: "Prouver par diagonalisation (Ld), propager par réductions, régler les questions sur ce que fait une machine avec Rice"
liens: ["[[Classes R, RE et co-RE]]", "[[Langage diagonal]]", "[[Réduction]]", "[[Problème de l'acceptation]]", "[[Problème de l'arrêt]]", "[[Théorème de Rice]]"]
tags: [evalprog, fiche, revision]
---
> [!summary] L'essentiel
> Certains problèmes n'ont aucun algorithme qui les résout toujours. On le prouve par diagonalisation (pour $L_d$), puis on propage avec des réductions. Le théorème de Rice règle d'un coup toutes les questions sur ce que fait une machine.

## Définitions

![[Vocabulaire de la décidabilité]]

## Résultats à connaître

### La hiérarchie R / RE / co-RE

![[Relations entre R, RE et co-RE]]

### Le classement des langages du TD

![[Classement des langages usuels en R, RE et co-RE]]

### Les réductions ≤m

![[Conséquences d'une réduction many-one]]

### Le théorème de Rice

![[Théorème de Rice en bref]]

## Méthodes

Il y a quatre types de questions dans ce TD. Chacun a sa méthode en 5 étapes.

### Méthode A — Montrer qu'un langage n'est pas RE (diagonalisation)

![[Montrer qu'un langage n'est pas RE]]

### Méthode B — Montrer que B est indécidable (réduction)

![[Montrer qu'un problème est indécidable par réduction]]

### Méthode C — Appliquer le théorème de Rice

![[Appliquer le théorème de Rice]]

### Méthode D — Classer un langage dans R, RE ou co-RE

![[Classer un langage dans R, RE ou co-RE]]

## Exemples du TD

### Méthode A : Ld n'est pas RE

![[Le langage diagonal n'est pas RE]]

### Méthode B : L_HALT est indécidable (par Lacc ≤m L_HALT)

![[Réduction de l'acceptation à l'arrêt]]

### Méthode C : trois exemples avec Rice

![[Exemples d'application du théorème de Rice]]

### Méthode D : classer le complémentaire de L_HALT

![[Classe du complémentaire de l'arrêt]]

## Pièges classiques

![[Pièges de la décidabilité]]

> [!warning] Attention, le TD se contredit sur $L_d$
> L'encadré de l'exercice 4 et le début du corrigé disent que $L_d$ n'est « ni RE ni co-RE ». La fin du même corrigé dit que $L_d$ est dans co-RE mais pas RE. C'est cette deuxième version qui est juste : le complémentaire de $L_d$ est RE, donc $L_d$ est co-RE. Vérifie avec ton prof quelle réponse il attend.
