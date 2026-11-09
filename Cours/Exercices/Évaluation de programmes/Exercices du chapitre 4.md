---
type: exercice
matiere: Évaluation de programmes
chapitre: 4
cours: "[[Chapitre 4 - Classes de complexité]]"
resume: "Comptage d'opérations, BFS dans un labyrinthe, comparaison d'algorithmes"
liens: ["[[Règles de comptage]]", "[[Opération fondamentale]]", "[[Notation grand-O]]"]
tags: [evalprog, exercice]
---
### Exercice 1 Comptage d'opérations.

Pour chacun des algorithmes suivants, déterminez la complexité en fonction de $n$ (nombre d'éléments) pour l'opération fondamentale indiquée.

- a) Recherche séquentielle d'un élément dans un tableau non trié de $n$ éléments. Opération : comparaison.
- b) Calcul de $n!$ par multiplications successives. Opération : multiplication.
- c) Vérification qu'un tableau de $n$ éléments ne contient pas de doublons (par double boucle). Opération : comparaison.

### Exercice 2 BFS dans un labyrinthe.

On considère le BFS (parcours en largeur) dans un labyrinthe $n \times n$ :

```
BFS(G, S, F):
    file = [S]
    marque[S] = vrai
    tant que file non vide:
        u = retirer(file)
        si u == F: retourner "trouvé"
        pour v adjacent à u:
            si non marque[v]:
                marque[v] = vrai
                ajouter(file, v)
    retourner "pas de chemin"
```

- a) Identifiez les opérations fondamentales.
- b) Montrez que la complexité est $O(|V| + |E|)$ où $|V|$ est le nombre de cases libres et $|E|$ le nombre d'arêtes.
- c) Pour un labyrinthe $n \times n$, quel est l'ordre de grandeur de $|V|$ et $|E|$ dans le pire cas ?
- d) Comparez avec un algorithme qui testerait tous les chemins possibles (exploration exhaustive).

### Exercice 3 Comparaison.

On dispose de deux algorithmes pour résoudre le même problème :

- Algorithme A : $f(n) = 100n^2$ opérations.
- Algorithme B : $g(n) = 2n^3$ opérations.

Questions :

- a) Pour quelles valeurs de $n$ l'algorithme A est-il plus rapide que B ?
- b) Donnez les complexités asymptotiques de A et B.
- c) Un troisième algorithme C fait $2^n$ opérations. À partir de quelle valeur de $n$ devient-il plus lent que A ?
