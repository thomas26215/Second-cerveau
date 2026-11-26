---
type: moc
matiere: Évaluation de programmes
tags: [moc, evalprog]
aliases: [MOC Calculabilité, MOC Complexité, Calculabilité et complexité]
---
# MOC Évaluation de programmes

Cours : [[Avant-propos - Évaluation de programmes]] · [[Chapitre 1 - Introduction à l'évaluation de programmes]] · [[Chapitre 2 - Les machines de Turing]] · [[Chapitre 3 - Décidabilité et indécidabilité]] · [[Chapitre 4 - Classes de complexité]] · [[Chapitre 5 - P vs NP]]
Exercices et quiz : [[Quiz du chapitre 1]] · [[Quiz du chapitre 2]] · [[Quiz du chapitre 3]] · [[Exercices du chapitre 3]] · [[Exercices du chapitre 4]] · [[Quiz du chapitre 4]] · [[Quiz final]] · [[Exercices du chapitre 5]]
Fiches TD : [[Fiche 1 - Récursivité et Master Theorem (TD 5).pdf|Fiche 1 (TD 5)]] · [[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6).pdf|Fiche 2 (TD 6)]] · [[Fiche 3 - P, NP et NP-complétude (TD 7).pdf|Fiche 3 (TD 7)]] · [[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8).pdf|Fiche 4 (TD 8)]] · [[Fiche 5 - Maths complémentaires, dénombrement, logique, ensembles, graphes (TD 5 à 8).pdf|Fiche 5 (TD 5 à 8)]]

## Problèmes et algorithmes
| Note | En une ligne |
| --- | --- |
| [[Problème informatique]] | Des données et une question portant sur ces données |
| [[Instance d'un problème]] | Une valeur concrète pour chaque donnée du problème |
| [[Problème de décision]] | Réponse toujours oui ou non ; l'optimisation peut s'y ramener |
| [[Algorithme]] | Méthode sans ambiguïté et mécanique pour trouver la réponse à un problème |
| [[Programme]] | Traduction d'un algorithme dans un langage de programmation |

## Décidabilité
| Note | En une ligne |
| --- | --- |
| [[Problème de pavage de Wang]] | Paver le plan avec un ensemble de tuiles : problème indécidable (Berger, 1966) |
| [[Inexistence d'un algorithme]] | Pas de méthode universelle pour toutes les instances, même si certaines se résolvent |
| [[Problème décidable et indécidable]] | Un algorithme existe et répond toujours juste, ou aucun n'existe |
| [[Calculabilité]] | Domaine qui étudie les problèmes décidables et indécidables |
| [[Problème décidable par machine de Turing]] | Une machine s'arrête sur toutes les instances en donnant la bonne réponse |
| [[Complémentaire d'un langage décidable]] | Il est décidable : on inverse la réponse de la machine |
| [[Intersection et union de langages décidables]] | Elles sont décidables : on combine les deux machines |
| [[Langage semi-décidable]] | La machine dit oui de manière fiable mais peut boucler sur les autres mots |
| [[Classes R, RE et co-RE]] | R = RE ∩ co-RE, avec la classe des problèmes classiques |
| [[Décidable, semi-décidable, indécidable]] | Tableau comparatif des trois situations |

## Complexité
| Note | En une ligne |
| --- | --- |
| [[Puzzle des singes]] | Essayer toutes les combinaisons de 25 cartes prendrait 490 millions d'années |
| [[Problème traitable et non traitable]] | Résolu en un temps raisonnable, ou non ; que faire sinon |
| [[Complexité d'un algorithme]] | Mesure de l'efficacité : temps d'exécution et place mémoire |
| [[Algorithmique]] | Étude des méthodes pour améliorer la complexité d'un algorithme |
| [[Carte de l'informatique théorique]] | Indécidables, NP-complets et traitables, avec exemples et complexité |
| [[Frontière entre P et NP]] | NP ne veut pas dire Non Polynomial : résoudre ou vérifier efficacement |

## Langages formels
| Note | En une ligne |
| --- | --- |
| [[Alphabet]] | Ensemble fini de symboles |
| [[Mot sur un alphabet]] | Suite finie de symboles ; mot vide et notation a puissance n |
| [[Langage formel]] | Ensemble de mots ; Σ* est l'ensemble de tous les mots |
| [[Hiérarchie de Chomsky]] | Quatre niveaux imbriqués de langages, chacun avec son reconnaisseur |
| [[Langage régulier]] | Type 3 : expressions régulières et automates finis, sans mémoire auxiliaire |
| [[Langage algébrique]] | Type 2 : automates à pile, syntaxe des langages de programmation |
| [[Langage contextuel]] | Type 1 : automates linéairement bornés |
| [[Langages reconnus par les machines de Turing]] | Sommet de la hiérarchie : RE, dont les décidables R |

## Machine de Turing
| Note | En une ligne |
| --- | --- |
| [[Composants d'une machine de Turing]] | Ruban, tête de lecture et écriture, états, table de transitions |
| [[Machine de Turing]] | Septuplet (Q, q0, F, Γ, B, Σ, δ) |
| [[Fonction de transition]] | δ(q, a) = (q', b, D) ; partielle, elle arrête la machine là où elle n'est pas définie |
| [[Machine des mots de longueur paire]] | Machine sur {1} avec les états q0, qi, qp, qf |
| [[Configuration d'une machine de Turing]] | État, contenu du ruban et position de la tête, notés αqβ |
| [[Étape de calcul]] | Passer d'une configuration à une autre en appliquant δ |
| [[Calcul sur la machine des mots de longueur paire]] | Calculs sur 111 et 1111 : la machine reconnaît les longueurs paires |
| [[Langage reconnu]] | L(M) : les mots acceptés ; un calcul accepte, rejette ou boucle |
| [[Langage décidable]] | Reconnu par une machine qui s'arrête sur tous les mots |
| [[Fonction décidable]] | La machine accepte si f(ω) est définie et laisse f(ω) sur le ruban |
| [[Machine qui ajoute 1 à un nombre binaire]] | Aller au bout du nombre, puis revenir en propageant la retenue |

## Modèles de calcul
| Note | En une ligne |
| --- | --- |
| [[Machine à plusieurs rubans]] | k rubans et k têtes : simulable sur un ruban, au plus quadratiquement plus lent |
| [[Machine non déterministe]] | Plusieurs transitions possibles ; simulation déterministe en O(b^t) |
| [[Thèse de Church-Turing]] | Tout ce qui est calculable au sens intuitif l'est par une machine de Turing |
| [[Énumérateur]] | Machine qui imprime une liste de mots, un par un, sur un ruban de sortie |
| [[Langage récursivement énumérable]] | Un énumérateur produit exactement ses mots ; synonyme de semi-décidable |
| [[Un programme est une donnée]] | Toute machine se code comme un mot binaire et peut servir d'entrée à une autre |
| [[Machine de Turing universelle]] | U(⟨M⟩, ω) simule M(ω), avec trois rubans |
| [[Importance de la machine universelle]] | Logiciels, interpréteurs, architecture de Von Neumann, limites du calcul |

## Indécidabilité
| Note | En une ligne |
| --- | --- |
| [[Indécidabilité et machine de Turing]] | Prouver qu'aucune machine ne décide un problème suffit pour tout langage et tout ordinateur |
| [[Problème indécidable]] | Toute machine échoue sur au moins une instance : elle boucle ou se trompe |
| [[Codage des machines de Turing]] | Toute machine M se code en un mot ⟨M⟩ sur {0,1} |
| [[Langage diagonal]] | Ld contient ωi si et seulement si Mi n'accepte pas ωi ; il est indécidable |
| [[Preuve de l'indécidabilité du langage diagonal]] | Par l'absurde : la case diagonale devrait être à la fois elle-même et son inverse |
| [[Réduction]] | A ≤ B : si on résout B, on résout A, donc B est au moins aussi difficile |
| [[Problème de l'acceptation]] | M accepte-t-elle ω ? Indécidable, par réduction depuis Ld |
| [[Problème de l'arrêt]] | M s'arrête-t-elle sur ω ? Indécidable, par réduction depuis l'acceptation |
| [[Conjecture de Collatz]] | La suite atteint-elle toujours 1 ? Une version généralisée est indécidable |
| [[Preuve directe de l'indécidabilité de l'arrêt]] | La machine D appliquée à son propre code rend toute réponse de M_HALT fausse |
| [[Théorème de Rice]] | Toute propriété non triviale du langage reconnu par une machine est indécidable |

## Mesurer la complexité
| Note | En une ligne |
| --- | --- |
| [[Complexité en temps et en espace]] | Ressources consommées en fonction de la taille de l'entrée |
| [[Opération fondamentale]] | Opération dont le nombre est proportionnel au temps d'exécution total |
| [[Notation grand-O]] | f = O(g) : à partir d'un certain rang, f(n) ≤ c·g(n) |
| [[Notation Oméga]] | f = Ω(g) : à partir d'un certain rang, f(n) ≥ c·g(n) |
| [[Pourquoi les constantes ne comptent pas]] | La constante ne change pas la nature de la croissance |
| [[Règles de comptage]] | Séquence, boucle simple, boucles imbriquées, boucle logarithmique |
| [[Notation Thêta]] | f = Θ(g) : f est encadrée, même comportement asymptotique que g |
| [[Comparaison des tris par insertion et fusion]] | Le tri fusion est environ 770 fois plus rapide dans le pire cas pour n = 10 000 |
| [[Complexité d'une machine de Turing]] | Ct(n) et Ce(n) dans le pire cas, avec Ce(n) ≤ Ct(n) + n |
| [[Complexité d'une machine non déterministe]] | Le chemin acceptant le plus court ou le moins gourmand |

## Classes de complexité
| Note | En une ligne |
| --- | --- |
| [[Classes DTime, DSpace, NTime et NSpace]] | Problèmes résolubles en O(f(n)), en temps ou espace, déterministe ou non |
| [[Relation entre déterministe et non déterministe]] | DTime(f) ⊆ NTime(f) ⊆ union des DTime(c^f) |
| [[Classe P]] | Problèmes résolubles en temps polynomial par une machine déterministe |
| [[Classe NP]] | Problèmes résolubles en temps polynomial par une machine non déterministe |
| [[Vérificateur et certificat]] | x ∈ L si un certificat court est accepté par un vérificateur polynomial |
| [[co-NP]] | Langages dont le complémentaire est dans NP |
| [[Sudoku et NP]] | Vérifier une grille est polynomial, la trouver par force brute est exponentiel |
| [[Thèse de l'invariance]] | La classe P ne dépend pas du modèle de calcul choisi |
| [[Hiérarchie des vitesses]] | Temps de calcul de n à n! selon la taille de l'entrée |
| [[Théorème de hiérarchie temporelle]] | Plus de temps permet de résoudre strictement plus de problèmes ; P ≠ EXPTIME |
| [[Théorème de Savitch]] | NSpace(s(n)) ⊆ DSpace(s(n)²), donc PSPACE = NPSPACE |
| [[Technique de bissection]] | Chercher une configuration au milieu, récursivement, en réutilisant l'espace |
| [[Hiérarchie des classes de complexité]] | P ⊆ NP ⊆ PSPACE = NPSPACE ⊆ EXPTIME |
| [[Problème QBF]] | Formule booléenne quantifiée : le SAT de PSPACE |
| [[La grande image de la complexité]] | Tous les problèmes, décidables, NP, P et la question ouverte |

## P vs NP
| Note | En une ligne |
| --- | --- |
| [[P vs NP]] | Tout ce qui se vérifie vite se trouve-t-il aussi vite ? |
| [[Enjeux de P vs NP]] | Cryptographie, optimisation, intelligence artificielle, mathématiques |
| [[Classes au-delà de NP]] | co-NP, PSPACE, EXPTIME et BQP parmi plus de 460 classes |
| [[Théorème de Ladner]] | Si P ≠ NP, il existe des problèmes de NP ni dans P, ni NP-complets |
| [[Hiérarchie polynomiale]] | Tour infinie de classes qui généralise NP et co-NP, avec des quantificateurs |
| [[État de la question P vs NP]] | Ce qu'on sait, ce qu'on ignore, les preuves ratées et la cryptographie post-quantique |

## NP-complétude
| Note | En une ligne |
| --- | --- |
| [[Réduction polynomiale]] | f calculable en temps polynomial avec x ∈ L1 si et seulement si f(x) ∈ L2 |
| [[Problème NP-complet]] | Dans NP, et tout problème de NP s'y réduit polynomialement |
| [[Problème NP-difficile]] | Tout NP s'y réduit, sans qu'il soit forcément dans NP |
| [[Calcul propositionnel]] | Négation, conjonction, disjonction et tables de vérité |
| [[Forme normale conjonctive]] | Conjonction de clauses, chaque clause étant une disjonction de littéraux |
| [[Problème SAT]] | Une expression en FNC est-elle satisfaisable ? |
| [[Théorème de Cook-Levin]] | SAT est NP-complet : tout calcul se traduit en une formule en FNC |
| [[3-SAT]] | SAT avec exactement 3 littéraux par clause ; NP-complet |
| [[Pourquoi SAT est dans NP]] | Le certificat est une affectation, vérifiée en O(n) ; usages industriels des solveurs |
| [[Prouver qu'un problème est NP-complet]] | Montrer L dans NP, puis réduire un problème déjà NP-complet vers L |
| [[Stratégies face à la NP-complétude]] | Approximation, heuristiques, solveurs SAT, instances restreintes |

## Problèmes NP-complets
| Note | En une ligne |
| --- | --- |
| [[Problème du voyageur de commerce]] | Existe-t-il un tour de toutes les villes de longueur au plus B ? |
| [[Problème du sac à dos]] | Valeur totale au moins V et poids total au plus W |
| [[Coloration de graphe]] | Colorier avec k couleurs sans que deux sommets adjacents soient identiques |
| [[Problème de la clique]] | k sommets tous connectés deux à deux |
| [[Problème de l'ensemble indépendant]] | k sommets sans arête entre eux ; NP-complet par réduction depuis la clique |

## Toutes les notes (Évaluation de programmes)
```base
filters:
  and:
    - 'matiere == "Évaluation de programmes"'
views:
  - type: table
    name: Notes
    order:
      - file.name
      - type
      - theme
      - chapitre
      - resume
```
