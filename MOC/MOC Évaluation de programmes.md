---
type: moc
matiere: Évaluation de programmes
tags: [moc, evalprog]
aliases: [MOC Calculabilité, MOC Complexité, Calculabilité et complexité]
---
# MOC Évaluation de programmes

Cours : [[Avant-propos - Évaluation de programmes]] · [[Chapitre 1 - Introduction à l'évaluation de programmes]] · [[Chapitre 2 - Les machines de Turing]] · [[Chapitre 3 - Décidabilité et indécidabilité]] · [[Chapitre 4 - Classes de complexité]] · [[Chapitre 5 - P vs NP]]
Exercices et quiz : [[Quiz du chapitre 1]] · [[Quiz du chapitre 2]] · [[Quiz du chapitre 3]] · [[Exercices du chapitre 3]] · [[Exercices du chapitre 4]] · [[Quiz du chapitre 4]] · [[Quiz final]] · [[Exercices du chapitre 5]]
Révision : [[Fiche de révision - Évaluation de programmes]] · [[Pièges de l'examen d'Évaluation de programmes]]
Fiches TD : [[Fiche 6 - Algorithmes et complexité (TD 4)|Fiche 6 (TD 4)]] · [[Fiche 1 - Récursivité et Master Theorem (TD 5)|Fiche 1 (TD 5)]] · [[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)|Fiche 2 (TD 6)]] · [[Fiche 3 - P, NP et NP-complétude (TD 7)|Fiche 3 (TD 7)]] · [[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)|Fiche 4 (TD 8)]] · [[Fiche 5 - Maths complémentaires (TD 5 à 8)|Fiche 5 (TD 5 à 8)]]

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

## Fiche 6 : Algorithmes et complexité (TD 4)
[[Fiche 6 - Algorithmes et complexité (TD 4)]]

| Note | En une ligne |
| --- | --- |
| [[Vocabulaire des ordres de grandeur]] | Complexité, opération élémentaire, notation O, constante cachée, superpolynomial, pire cas |
| [[Hiérarchie des complexités]] | 1 < log n < n < n log n < n² < n³ < 2ⁿ < n! < nⁿ, avec les valeurs pour n = 20 et la formule de Stirling |
| [[Règles de calcul sur les puissances et les logs]] | (a^b)^c, a^b × a^c, 2^10 ≈ 10^3, log comme nombre de divisions, log(aⁿ) = n log a, nombre de chiffres, valeurs de log₂ |
| [[Règles de calcul sur la notation O]] | Les constantes disparaissent, on garde le terme dominant ; la base d'une exponentielle compte, celle d'un log non |
| [[Gain d'un processeur plus rapide]] | Avec un processeur 100 fois plus rapide : taille ×100 en O(n), ×10 en O(n²), seulement +6,64 en O(2ⁿ) |
| [[Sommes usuelles]] | 1 + 2 + … + n = n(n+1)/2, somme des carrés n(n+1)(2n+1)/6, triple boucle n(n+1)(n+2)/6 |
| [[Pire cas et cas favorables]] | Un pire cas exponentiel n'empêche pas certaines entrées d'être rapides : simplexe, tri rapide, backtracking |
| [[Comparer deux ordres de grandeur]] | Écrire dans la même base, approcher avec 2^10 ≈ 10^3, comparer les exposants ou le rapport, conclure |
| [[Prouver ou réfuter f = O(g)]] | Écrire la définition, diviser par g, regarder si f/g reste borné : une constante C prouve, une limite infinie réfute |
| [[Calculer le gain d'un processeur plus rapide]] | Écrire f(M') = 100 · f(M), remplacer f, isoler M', interpréter le gain |
| [[Compter les opérations de boucles imbriquées]] | Écrire une somme par boucle, calculer de l'intérieur vers l'extérieur, utiliser les sommes usuelles, garder le terme dominant |
| [[Choisir entre plusieurs algorithmes]] | Calculer les coûts pour la taille donnée, chercher les points de croisement, choisir par plage de n |
| [[Comparer 10¹⁰⁰ et 100¹⁰]] | 100¹⁰ = (10²)¹⁰ = 10²⁰, bien plus petit que 10¹⁰⁰ (un googol) |
| [[n⁵ contre 2ⁿ pour n = 50]] | 50⁵ ≈ 3 × 10⁸ et 2⁵⁰ ≈ 10¹⁵ : n⁵ est négligeable devant 2ⁿ dès n = 50 |
| [[3ⁿ n'est pas un O(2ⁿ)]] | Le rapport 3ⁿ/2ⁿ = (3/2)ⁿ tend vers l'infini : aucune constante C ne le borne |
| [[log 3ⁿ est un O(log 2ⁿ)]] | log 3ⁿ = n log 3 et log 2ⁿ = n log 2 : le rapport vaut la constante log 3 / log 2 ≈ 1,585 |
| [[n³ n'est pas un O(n²)]] | Par l'absurde : n³ ≤ C × n² donnerait n ≤ C pour tout n assez grand, faux pour n = C + 1 |
| [[Choisir entre 2n², 10n et 40 log₂ n]] | 10n gagne pour n = 10, 40 log₂ n pour n = 1000 ; croisements en n = 5 et n = 16 |
| [[Compter les décompositions en pièces de 1, 2 et 5]] | Compter les (i, j, k) avec i + 2j + 5k = n : trois boucles en O(n³), deux en O(n²), une en O(n) |
| [[Triple boucle imbriquée]] | pour i de 1 à n, j de 1 à i, k de 1 à j : n(n+1)(n+2)/6 opérations, donc O(n³) |
| [[Pièges des ordres de grandeur]] | Base de l'exponentielle, base du log, constantes sur les petits n, O borne supérieure, pire cas, log₂ contre log₁₀ |

## Fiche 1 : Récursivité et Master Theorem (TD 5)
[[Fiche 1 - Récursivité et Master Theorem (TD 5)]]

| Note | En une ligne |
| --- | --- |
| [[Vocabulaire de la récursivité]] | Fonction récursive, cas de base, récurrence, diviser pour régner, mémoïsation, version itérative, Θ |
| [[Récurrence de type diviser pour régner]] | T(n) = a·T(n/b) + f(n) : a appels, sous-problèmes de taille n/b, f(n) de travail hors appels |
| [[Master Theorem]] | On compare f(n) à n^(log_b a) : plus petit donne n^(log_b a), même ordre donne n^(log_b a) × log n |
| [[Récurrences classiques]] | Les six récurrences à reconnaître : n, log n, Θ(n), n log n, 2^n − 1, φ^n |
| [[Complexité de la puissance, de Hanoï et de Fibonacci]] | puissance1 O(n), puissance2 O(log n), puissance3 Θ(n) ; Hanoï 2^n − 1 ; Fibonacci naïf Θ(φ^n), itératif O(n) |
| [[Analyser un algorithme récursif]] | Écrire la récurrence, reconnaître la forme, résoudre (Master Theorem ou déroulage), vérifier, conclure |
| [[Complexité de l'exponentiation rapide]] | M(n) = M(n/2) + 1, cas 2 du Master Theorem : O(log n) |
| [[Complexité de puissance3]] | Deux appels sur n/2 au lieu d'un : M(n) = 2M(n/2) + 1, cas 1 du Master Theorem, Θ(n) |
| [[Complexité des tours de Hanoï]] | T(n) = 2T(n−1) + 1 se déroule en 2^n − 1 : exponentiel |
| [[Complexité de Fibonacci naïf]] | A(n) = A(n−1) + A(n−2) + 1 appels : Θ(φ^n), exponentiel |
| [[Pièges de la récursivité]] | Master Theorem inapplicable à n−1, appels dupliqués, recalculs, appel de départ, log_b 1 = 0, O contre Θ |

## Fiche 2 : Décidabilité : diagonalisation, réductions et Rice (TD 6)
[[Fiche 2 - Décidabilité, diagonalisation, réductions et Rice (TD 6)]]

| Note | En une ligne |
| --- | --- |
| [[Vocabulaire de la décidabilité]] | Décidable, semi-décidable, co-RE, complémentaire, Ld, Lacc, L_HALT, réduction, propriété sémantique, syntaxique, non triviale |
| [[Relations entre R, RE et co-RE]] | R ⊂ RE, R ⊂ co-RE, R = RE ∩ co-RE ; complémentaire d'un décidable ; la plupart des langages ne sont reconnus par aucune machine |
| [[Classement des langages usuels en R, RE et co-RE]] | L_HALT et Lacc dans RE pas R, leurs complémentaires et Ld dans co-RE pas RE, aⁿbⁿ et propriétés syntaxiques dans R |
| [[Conséquences d'une réduction many-one]] | Si A ≤m B et B décidable alors A décidable ; contraposée : A indécidable donne B indécidable ; transitivité par g ∘ f |
| [[Théorème de Rice en bref]] | Toute question non triviale sur ce que fait une machine est indécidable ; celles sur son code peuvent être décidables |
| [[Montrer qu'un langage n'est pas RE]] | Diagonalisation : supposer qu'une machine Mk reconnaît L, demander si ⟨Mk⟩ ∈ L(Mk), contradiction dans les deux cas |
| [[Montrer qu'un problème est indécidable par réduction]] | Partir d'un indécidable connu A, construire f, prouver les deux sens, conclure A ≤m B donc B indécidable |
| [[Appliquer le théorème de Rice]] | Identifier P, vérifier qu'elle est sémantique, trouver un langage RE qui l'a et un qui ne l'a pas, conclure |
| [[Classer un langage dans R, RE ou co-RE]] | Le langage est-il RE ? son complémentaire ? les deux donnent R, un seul RE \ R ou co-RE \ R ; justifier la non-décidabilité |
| [[Le langage diagonal n'est pas RE]] | Si Mk reconnaissait Ld, ⟨Mk⟩ serait à la fois dans L(Mk) et hors de L(Mk) |
| [[Réduction de l'acceptation à l'arrêt]] | Lacc ≤m L_HALT : M′ simule M, s'arrête si M accepte et boucle si M rejette, donc L_HALT est indécidable |
| [[Exemples d'application du théorème de Rice]] | L(M) = ∅ et L(M) fini sont indécidables par Rice ; M a 101 états est syntaxique et décidable |
| [[Classe du complémentaire de l'arrêt]] | Le complémentaire de L_HALT n'est pas RE mais L_HALT l'est : il est dans co-RE \ R |
| [[Pièges de la décidabilité]] | Sens de la réduction, Rice ne vaut que pour le sémantique, prouver non triviale, RE n'est pas décidable, deux sens |

## Fiche 3 : P, NP et NP-complétude (TD 7)
[[Fiche 3 - P, NP et NP-complétude (TD 7)]]

| Note | En une ligne |
| --- | --- |
| [[Vocabulaire de P et NP]] | Problème de décision, P, NP, certificat, réduction polynomiale, NP-difficile, NP-complet |
| [[Problèmes de graphes classiques]] | CLIQUE, ENSEMBLE STABLE, COUVERTURE DE SOMMETS, 3-COLORATION et CONNEXITÉ sur un graphe G = (V, E) |
| [[Graphe complémentaire]] | Mêmes sommets ; deux sommets y sont reliés si et seulement s'ils ne le sont pas dans G |
| [[Relations entre P, NP et les problèmes NP-complets]] | P ⊆ NP ; P = NP est ouvert ; un seul NP-complet dans P suffirait pour P = NP |
| [[Conséquences d'une réduction polynomiale]] | Si A ≤p B : B ∈ P donne A ∈ P, A ∉ P donne B ∉ P, A NP-difficile donne B NP-difficile ; transitivité |
| [[Classement des problèmes de graphes et de SAT]] | Cook-Levin, chaîne CLIQUE ≤p STABLE ≤p COUVERTURE ; CONNEXITÉ dans P, les autres NP-complets |
| [[Mur exponentiel de l'ensemble stable]] | Algorithme naïf en O(2^n) : un processeur 1 000 fois plus rapide ne fait gagner qu'environ 10 sommets |
| [[Montrer qu'un problème est dans NP]] | Décrire le certificat, vérifier sa taille, décrire la vérification, donner sa complexité polynomiale, conclure |
| [[Construire une réduction polynomiale]] | Partir d'une instance de A, construire une instance de B, prouver l'équivalence, prouver que c'est polynomial, conclure |
| [[Prouver qu'un problème est NP-complet en 5 étapes]] | L dans NP, choisir un NP-complet connu, le réduire vers L, transitivité, conclure NP-complet |
| [[Certificats de l'ensemble stable, de la clique, de SAT et de la 3-coloration]] | Un sous-ensemble, une affectation ou une coloration de taille O(n), vérifiés en temps polynomial |
| [[Réduction de la clique à l'ensemble stable]] | CLIQUE ≤p ENSEMBLE STABLE : même k sur le graphe complémentaire, construit en O(n²) |
| [[Réduction de l'ensemble stable à la couverture de sommets]] | ENSEMBLE STABLE ≤p COUVERTURE DE SOMMETS : même graphe avec n − k, car V \\ S couvre toutes les arêtes |
| [[NP-complétude de la 3-coloration]] | 3-COLORATION est dans NP et 3-SAT s'y réduit (admis), donc elle est NP-complète |
| [[Pièges de P et NP]] | NP n'est pas non polynomial, sens de la réduction, deux conditions pour NP-complet, certificat du oui, pire cas, réduction polynomiale |

## Fiche 4 : Problèmes NP-complets classiques et stratégies (TD 8)
[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]

| Note | En une ligne |
| --- | --- |
| [[Vocabulaire des problèmes NP-complets classiques]] | Littéral, clause, FNC, SAT, k-SAT, TSP, version décisionnelle, sac à dos, k-coloration, biparti, χ(G), pseudo-polynomial, approximation, heuristique, FPT |
| [[Frontière entre 2 et 3]] | 1-SAT, 2-SAT et 2-COLORATION sont dans P ; 3-SAT, 3-COLORATION, TSP et sac à dos sont NP-complets ; χ(G) est NP-difficile |
| [[Graphe 2-coloriable]] | 2-coloriable ⇔ biparti ⇔ aucun cycle de longueur impaire |
| [[Nombre de candidats du TSP et du sac à dos]] | (n − 1)!/2 tours pour le TSP, 2^n sous-ensembles pour le sac à dos |
| [[Complexité pseudo-polynomiale]] | W s'écrit avec b ≈ log₂ W bits, donc O(nW) = O(n × 2^b) est exponentiel en la taille de l'entrée |
| [[Quatre stratégies face à un problème NP-difficile]] | Exact avec élagage, approximation, heuristiques, complexité paramétrée : principe et garantie |
| [[Résoudre une petite instance par énumération]] | Compter les possibilités, les lister, calculer chacune, éliminer celles hors contrainte, garder la meilleure |
| [[Évaluer une formule SAT]] | Choisir une affectation, remplacer les littéraux, évaluer chaque clause puis la formule, sinon changer d'affectation |
| [[Montrer qu'un problème est dans NP]] | Décrire le certificat, vérifier sa taille, décrire la vérification, donner sa complexité polynomiale, conclure |
| [[Heuristique du plus proche voisin]] | Aller toujours à la ville non visitée la plus proche, revenir au départ, comparer avec l'optimum |
| [[TSP à 4 villes par énumération]] | 3 tours possibles ; le meilleur est A → B → D → C → A, de coût 80 |
| [[Sac à dos à 4 objets par énumération]] | 16 sous-ensembles, 6 trop lourds ; le meilleur est {2, 4}, valeur 90 pour un poids de 7 |
| [[Évaluation d'une formule 3-SAT]] | Avec tout à vrai, les trois clauses de φ sont vraies : φ est satisfaisable |
| [[TSP et sac à dos sont dans NP]] | Certificat : un ordre de visite ou un sous-ensemble d'objets, vérifié en O(n) |
| [[Plus proche voisin sur le TSP à 4 villes]] | A → B → D → C → A, coût 80 : l'optimum ici, mais ce n'est pas garanti en général |
| [[2-coloration d'un graphe biparti]] | Parcours depuis a en alternant : a, d, f en bleu, b, c, e en rouge ; toutes les arêtes relient bleu et rouge |
| [[Pièges des problèmes NP-complets]] | Pseudo-polynomial, 2 contre 3, heuristique contre approximation, version décisionnelle, (n − 1)!/2, χ(G), plus proche voisin |

## Fiche 5 : Maths complémentaires : dénombrement, logique, ensembles, graphes (TD 5 à 8)
[[Fiche 5 - Maths complémentaires (TD 5 à 8)]]

| Note | En une ligne |
| --- | --- |
| [[Symboles de logique]] | ∧ et, ∨ ou, ¬ non, ⇒ implique, ⇔ si et seulement si, ∀ pour tout, ∃ il existe |
| [[Symboles des ensembles]] | ∈, ∉, ⊆, ∩, ∪, privé de, ∅, Σ* et la taille \|S\| d'un ensemble |
| [[Vocabulaire des graphes]] | G = (V, E), n et m, adjacents, Kₙ, graphe complémentaire, connexe, cycle impair, biparti, BFS et DFS |
| [[Composition, partie entière supérieure et combinaisons]] | g ∘ f applique f puis g, ⌈x⌉ arrondit au-dessus, C(n, k) compte les choix de k éléments parmi n |
| [[Formules de dénombrement]] | n! pour un ordre, 2^n sous-ensembles, C(n, k) choix, k(k − 1)/2 paires, (n − 1)!/2 tours, 2^n affectations |
| [[Tables de vérité de et, ou, implique]] | Tables de A ∧ B, A ∨ B et A ⇒ B ; l'implication n'est fausse que si A est vrai et B faux |
| [[Règles de logique usuelles]] | Contraposée (A ⇒ B) ⇔ (¬B ⇒ ¬A), clause (a ∨ b) ⇔ (¬a ⇒ b), double négation |
| [[Taille d'un nombre en bits]] | W s'écrit avec environ log₂ W bits, un nombre de b bits vaut jusqu'à environ 2^b, et 2^(log₂ n) = n |
| [[Compter des possibilités]] | Identifier ce qu'on choisit, choisir la formule, enlever les doublons, vérifier sur un petit cas, conclure |
| [[Prouver par contraposée ou par l'absurde]] | Écrire A ⇒ B, puis prouver ¬B ⇒ ¬A, ou supposer A et ¬B jusqu'à une contradiction |
| [[Compter les ensembles stables de taille 2]] | C(4, 2) = 6 paires de sommets à tester ; en général C(n, k), exponentiel pour k ≈ n/2 |
| [[Compter les tours du TSP]] | Départ fixé, 3! = 6 ordres, divisés par 2 pour le sens : 3 tours ; (n − 1)!/2 en général |
| [[Contraposée dans une réduction]] | Lacc ≤m L_HALT donne : si L_HALT décidable alors Lacc décidable ; Lacc ne l'est pas, donc L_HALT non plus |
| [[n³ n'est pas un O(n²)]] | Par l'absurde : n³ ≤ C × n² donnerait n ≤ C pour tout n assez grand, faux pour n = C + 1 |
| [[Pièges de logique et de dénombrement]] | Ou inclusif, implication à prémisse fausse, contraposée contre réciproque, C(n, k) contre n^k, 2^n avec ∅, valeur contre taille |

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
