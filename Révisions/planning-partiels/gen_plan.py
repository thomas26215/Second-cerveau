"""Génère le planning de révision (JSON), version 3 : du 14 décembre 2026 aux examens du 27 janvier 2027.

Refait le 14/12/2026 : Thomas part de zéro dans toutes les matières. Chaque notion a donc un bloc
« apprendre » (mode Apprendre de l'appli Interro, ou lecture des notes du coffre) avant ses exercices.
Séances aussi le week-end jusqu'au 17 janvier (environ 4 h ; 26 décembre libre), 1 h par jour de
répétition espacée dans l'appli, semaine de révision du 20 au 26 janvier.
Aucun devoir à rendre dans ce planning (demandé par Thomas) : ni le devoir d'Évaluation de programmes,
ni le DM2 d'AGC, ni l'étude de cas ISTQB, ni les rendus d'anglais.
Usage : python3 -I gen_plan.py > plan.json
"""
import datetime as dt
import json
import re
import sys

START = dt.date(2026, 12, 14)
MARGE = dt.date(2027, 1, 20)
EXAM = dt.date(2027, 1, 27)
LIBRES = {dt.date(2026, 12, 25), dt.date(2026, 12, 26), dt.date(2027, 1, 1),
          dt.date(2027, 1, 23), dt.date(2027, 1, 24)}
EXAM_SUBJECTS = ("ep", "agc", "alo", "fdt", "idex")
ID_PREFIX = "v3"

B = {}


def bloc(key, s, m, p, k, t, d):
    """Un bloc de travail : matière, minutes, priorité (1 à 3), type, titre, consigne."""
    assert key not in B, key
    B[key] = {"s": s, "m": m, "p": p, "k": k, "t": t, "d": d}


# ------------------------------------------------------------ Algorithmes sur les graphes et combinatoire
# Programmation linéaire d'abord (exercice sûr de l'examen), puis dynamique et glouton, puis graphes.
bloc("A1", "agc", 30, 1, "apprendre", "L'examen d'AGC et les objets autorisés",
     "Apprends « Réussir l'examen d'AGC » (les 3 exercices qui reviennent chaque année) et « Objets algorithmiques autorisés en AGC » (Liste, File, Pile). Tu sauras ce que tu vises avant de commencer.")
bloc("A2", "agc", 60, 1, "apprendre", "Prog. linéaire — Ce que c'est",
     "Apprends « Optimisation combinatoire » puis « Programme linéaire » : variables, fonction objectif, contraintes. Pour finir, invente un petit exemple à deux produits et écris son programme linéaire.")
bloc("A3", "agc", 60, 1, "exercice", "Prog. linéaire — Modéliser",
     "Graphes - ExosProgLin.pdf, exercice 1 (yaourts), question 1.1 : cherche 15 minutes, puis lis la correction ligne à ligne et réécris le programme linéaire sans regarder.")
bloc("A4", "agc", 75, 1, "apprendre", "Prog. linéaire — Résolution graphique",
     "Apprends « Résolution graphique d'un programme linéaire » : tracer chaque contrainte, colorier la zone des solutions, faire glisser la droite objectif. Refais l'exemple de la note sur papier quadrillé.")
bloc("A5", "agc", 60, 1, "exercice", "Résolution graphique — ExosProgLin, ex. 5",
     "Exercice 5 (minimisation) sur papier quadrillé, puis compare avec la correction. S'il reste du temps, résous graphiquement le programme de l'exercice 1.")
bloc("A6", "agc", 60, 1, "apprendre", "Formes canonique et standard",
     "Apprends « Forme canonique et forme standard » (variables d'écart). Puis ExosProgLin, exercice 3, question 3.1 : mets le programme sous forme standard et vérifie avec la correction.")
bloc("A7", "agc", 90, 1, "apprendre", "Simplexe — Le principe",
     "Apprends « Méthode du simplexe » : variables de base et hors base, variable entrante, contrainte la plus stricte, pivot. Refais l'exemple de la note pivot par pivot sur papier. Les doutes classiques sont dans la FAQ du cours (Graphes - faq.pdf).")
bloc("A8", "agc", 90, 1, "exercice", "Simplexe — ExosProgLin, ex. 3 puis ex. 2",
     "Exercice 3, questions 3.2 et 3.3, avec la correction à côté pour vérifier chaque pivot. Puis exercice 2 (sites internet), questions 2.1 et 2.3, seul.")
bloc("A9", "agc", 60, 1, "apprendre", "Prog. linéaire — Réduire à deux variables",
     "Apprends « Réduire un programme linéaire à deux variables » (éliminer une variable grâce à une égalité). Puis ExosProgLin, exercice 2, question 2.2, et compare avec la correction.")
bloc("A10", "agc", 75, 1, "exercice", "ExosProgLin, ex. 4 seul (aliment pour bétail)",
     "Les trois questions sans aide : modéliser, réduire à deux variables, simplexe. Compare ensuite avec la correction et note où tu as bloqué.")
bloc("A11", "agc", 75, 1, "exercice", "Annale 2026 — Vente de fruits (ex. 3)",
     "Exercice 3 de Graphes - AGC-exam2526.pdf comme le jour de l'examen, sans notes. Puis compare avec Graphes - Correction-AGC-exam2526.pdf et la note « Vente de fruits par programmation linéaire ».")
bloc("A12", "agc", 75, 1, "apprendre", "Prog. dynamique — Le principe",
     "Apprends « Programmation dynamique » (principe de Bellman) puis « Mémoïsation » : calcule Fibonacci(6) à la main, d'abord naïvement, puis avec un tableau, et compte les appels évités.")
bloc("A13", "agc", 75, 1, "apprendre", "Prog. dynamique — La méthode en 4 étapes",
     "Apprends « Concevoir un algorithme de programmation dynamique » : structure, récurrence, algorithme, complexité. Remplis toi-même le tableau V[i][c] du sac à dos de la note, puis compare.")
bloc("A14", "agc", 90, 1, "exercice", "ExosProgDyn, ex. 1 — Pyramide de nombres",
     "Graphes - ExosProgDyn.pdf, questions 1.1 à 1.5 (laisse le code des questions 1.6 à 1.8). Cherche 15 minutes par question avant de lire la correction.")
bloc("A15", "agc", 75, 2, "exercice", "ExosProgDyn, ex. 3 — Chaîne de montage",
     "Seul, en écrivant les quatre étapes : structure, récurrence, algorithme, complexité. Puis compare avec la correction.")
bloc("A16", "agc", 75, 1, "apprendre", "Glouton — Principe et preuve",
     "Apprends « Programmation gloutonne », « Prouver qu'un algorithme glouton est optimal ou non » (contre-exemple, échange, absurde) et « Problème du choix d'activités ».")
bloc("A17", "agc", 75, 1, "exercice", "ExosProgGlouton, ex. 3 — Étapes de voiture",
     "Graphes - ExosProgGlouton.pdf : propose la stratégie gloutonne, puis prouve qu'elle est optimale ; correction après 15 minutes de recherche par question. Termine par « Glouton ou dynamique ».")
bloc("A18", "agc", 90, 1, "exercice", "Annale 2026 — Plus grande sous-séquence (ex. 2)",
     "Exercice 2 de Graphes - AGC-exam2526.pdf sans notes : solution gloutonne, fonction, complexité, optimalité. Puis compare avec la correction.")
bloc("A20", "agc", 75, 1, "apprendre", "Graphes — Le vocabulaire",
     "Apprends « Graphe, sommet, arête et arc », « Adjacence, incidence et successeurs », « Chemin, chaîne, cycle et circuit », « Distance, diamètre et degré », « Caractérisation des graphes ». Dessine un exemple pour chaque mot.")
bloc("A21", "agc", 60, 1, "apprendre", "Graphes — En mémoire",
     "Apprends « Représenter un graphe en mémoire » (matrice, FS/APS, listes de voisins). Puis Graphes - ExosAlgoGraphes.pdf, exercices 6 et 7, avec la correction.")
bloc("A22", "agc", 75, 1, "apprendre", "Parcours en largeur et en profondeur",
     "Apprends « Bordure et parcours d'un graphe », « Parcours en largeur », « Parcours en profondeur », « Retrouver un chemin avec le tableau des pères ». Déroule les deux parcours à la main sur un graphe de 6 sommets.")
bloc("A23", "agc", 60, 1, "exercice", "Parcours — ExosAlgoGraphes, ex. 10 et 11",
     "Les deux exercices de parcours, en écrivant l'état de la file ou de la pile à chaque étape. Correction après 15 minutes de recherche.")
bloc("A24", "agc", 60, 2, "apprendre", "Connexité et fermeture transitive",
     "Apprends « Connexité et forte connexité », « Calculer les composantes connexes », « Fermeture transitive ». S'il reste du temps : ExosAlgoGraphes, exercice 9.")
bloc("A25", "agc", 90, 1, "apprendre", "Plus courts chemins",
     "Apprends « Algorithme de Dijkstra », « Algorithme de Bellman-Ford », « Algorithme de Floyd-Warshall ». Déroule Dijkstra à la main sur l'exemple de la note, puis dis quand chacun s'applique.")
bloc("A26", "agc", 60, 2, "exercice", "ExosAlgoGraphes, ex. 1 — Choix d'un itinéraire",
     "Modélise les villes en graphe et trouve le trajet le plus rapide avec Dijkstra, à la main. Puis compare avec la correction.")
bloc("A27", "agc", 75, 1, "apprendre", "Arbres et arbre couvrant",
     "Apprends « Arbre, forêt et arborescence », « Trier avec un arbre binaire » (l'exercice de l'examen 2026) et « Arbre couvrant de poids minimal » (Kruskal, Prim).")
bloc("A28", "agc", 60, 2, "apprendre", "Coloration et cycles",
     "Apprends « Coloration gloutonne d'un graphe », « Cycles eulériens et postier chinois », « Cycles hamiltoniens et approximation du voyageur de commerce ». S'il reste du temps : ExosAlgoGraphes, exercice 13.")
bloc("A29", "agc", 75, 1, "exercice", "Écrire un algorithme sur un graphe",
     "ExosAlgoGraphes, exercice 12 (planification de tâches) : d'abord la solution en phrases, puis l'algorithme avec Liste, File et Pile seulement, commenté. Compare avec la correction.")
bloc("A30", "agc", 90, 1, "exercice", "Annale 2026 — Tri par arbre binaire (ex. 1)",
     "Exercice 1 de Graphes - AGC-exam2526.pdf sans notes, puis compare avec la correction.")
bloc("A31", "agc", 30, 1, "revision", "Pièges de l'examen d'AGC",
     "Relis « Pièges de l'examen d'AGC » et « Objets algorithmiques autorisés en AGC » avant l'examen blanc.")
bloc("A32", "agc", 180, 1, "exercice", "Examen blanc d'AGC (3 h)",
     "Graphes - exam2425.pdf en entier, chronométré, sans document. Commence par l'exercice 3 (programmation linéaire), le plus sûr.")
bloc("A33", "agc", 45, 1, "revision", "Correction de l'examen blanc d'AGC",
     "Pas de corrigé pour 2025 : compare avec tes notes et le corrigé de 2026. Tu peux montrer les exercices 1 et 3 à Claude, pas l'exercice 2 : ce damier est presque celui du DM2, où l'IA est interdite.")

# ------------------------------------------------------------ Évaluation de programmes
# Les bases et le calcul de complexité d'abord, puis machines de Turing, P et NP, la décidabilité en dernier.
bloc("E1", "ep", 45, 1, "apprendre", "Ch. 1 — Problème, instance, algorithme",
     "Dans l'appli, l'Avant-propos puis le chapitre 1, parties 1.1 et 1.2 : « Problème informatique », « Instance d'un problème », « Problème de décision », « Algorithme », « Programme ». Donne ensuite ton propre exemple de problème avec deux instances.")
bloc("E2", "ep", 60, 1, "apprendre", "Ch. 1 — Décidable ou traitable ?",
     "Chapitre 1, parties 1.3 à 1.6 : « Problème décidable et indécidable », « Problème traitable et non traitable », « Complexité d'un algorithme », « Carte de l'informatique théorique ». Indécidable : aucun algorithme ; non traitable : un algorithme, mais trop lent. Puis le « Quiz du chapitre 1 ».")
bloc("E3", "ep", 60, 1, "apprendre", "Outils de calcul — Puissances, logs, sommes",
     "Apprends « Règles de calcul sur les puissances et les logs », « Sommes usuelles », « Hiérarchie des complexités », « Taille d'un nombre en bits ». Refais chaque exemple de tête.")
bloc("E4", "ep", 75, 1, "apprendre", "Mesurer une complexité : O, Ω, Θ",
     "Chapitre 4, parties 4.1 à 4.3 : « Opération fondamentale », « Notation grand-O », « Notation Oméga », « Notation Thêta », « Règles de comptage », puis « Règles de calcul sur la notation O ».")
bloc("E5", "ep", 75, 1, "exercice", "TD 4 — Ordres de grandeur (ex. 1 et 3)",
     "EvalProg - td4_2026.pdf, exercices 1 et 3, en suivant les méthodes « Comparer deux ordres de grandeur » et « Calculer le gain d'un processeur plus rapide ». Corrigé à la fin du TD, après 15 minutes de recherche.")
bloc("E6", "ep", 75, 1, "exercice", "TD 4 — Boucles et choix d'algorithme (ex. 4 et 7)",
     "Exercices 4 et 7 avec « Compter les opérations de boucles imbriquées » et « Choisir entre plusieurs algorithmes ». Puis relis « Pièges des ordres de grandeur ».")
bloc("E7", "ep", 75, 1, "apprendre", "Récursivité et Master Theorem",
     "Apprends « Vocabulaire de la récursivité », « Récurrence de type diviser pour régner », « Master Theorem » (l'exposant est log_b a, pas a), « Récurrences classiques », « Analyser un algorithme récursif ».")
bloc("E8", "ep", 75, 1, "exercice", "TD 5 — Puissance, Hanoï, Fibonacci",
     "EvalProg - td5_2026.pdf, exercices 1 à 3. Aide-toi de « Complexité des tours de Hanoï », « Complexité de Fibonacci naïf » et « Pièges de la récursivité ».")
bloc("E9", "ep", 75, 1, "apprendre", "Ch. 2 — La machine de Turing",
     "Chapitre 2, parties 2.1 à 2.4 : « Alphabet », « Mot sur un alphabet », « Composants d'une machine de Turing », « Machine de Turing », « Fonction de transition », « Configuration d'une machine de Turing ». Déroule à la main « Calcul sur la machine des mots de longueur paire ».")
bloc("E10", "ep", 60, 2, "apprendre", "Ch. 2 — Langages décidables et variantes",
     "Chapitre 2, parties 2.5 à 2.11 : « Langage reconnu », « Langage décidable », « Machine qui ajoute 1 à un nombre binaire » (déroule-la sur 1011), « Machine non déterministe », « Thèse de Church-Turing », « Machine de Turing universelle ».")
bloc("E11", "ep", 75, 1, "exercice", "TD 1 — Machines de Turing",
     "EvalProg - td1_2026.pdf, exercices 1 à 3 (machine mystère, conception, parité), corrigé à la fin. Puis le « Quiz du chapitre 2 ».")
bloc("E13", "ep", 60, 1, "apprendre", "Ch. 4 — Classes de complexité",
     "Chapitre 4, parties 4.4 à 4.9 : « Classe P », « Classe NP », « Vérificateur et certificat », « co-NP », « Sudoku et NP », « Hiérarchie des classes de complexité ». Puis le « Quiz du chapitre 4 ».")
bloc("E14", "ep", 45, 1, "apprendre", "Logique, ensembles et graphes pour NP",
     "Fiche 5 : « Symboles de logique », « Symboles des ensembles », « Tables de vérité de et, ou, implique », « Formules de dénombrement », « Vocabulaire des graphes ».")
bloc("E15", "ep", 75, 1, "apprendre", "Ch. 5 — P, NP et NP-complétude",
     "Chapitre 5, parties 5.1 à 5.3 : « P vs NP », « Réduction polynomiale », « Problème NP-complet », « Problème NP-difficile », « Problème SAT », « Théorème de Cook-Levin », « 3-SAT ».")
bloc("E16", "ep", 75, 1, "apprendre", "Certificats et réductions",
     "Fiche 3 : « Problèmes de graphes classiques », « Graphe complémentaire », « Montrer qu'un problème est dans NP », « Construire une réduction polynomiale ». Refais sans regarder « Réduction de la clique à l'ensemble stable ».")
bloc("E17", "ep", 75, 1, "exercice", "TD 7 — Certificats et réductions (ex. 1 et 2)",
     "EvalProg - td7_2026.pdf, exercices 1 et 2, corrigé à la fin. Puis relis « Conséquences d'une réduction polynomiale » et « Pièges de P et NP ».")
bloc("E18", "ep", 75, 1, "exercice", "TD 7 — Prouver la NP-complétude (ex. 3)",
     "Apprends « Prouver qu'un problème est NP-complet en 5 étapes », puis fais l'exercice 3 du TD 7 en suivant les 5 étapes. Compare avec le corrigé.")
bloc("E19", "ep", 60, 2, "apprendre", "Problèmes NP-complets classiques",
     "Chapitre 5, parties 5.4 et 5.5, et fiche 4 : « Frontière entre 2 et 3 », « Complexité pseudo-polynomiale », « Quatre stratégies face à un problème NP-difficile », « Pièges des problèmes NP-complets ».")
bloc("E20", "ep", 75, 2, "exercice", "TD 8 — SAT, voyageur de commerce, sac à dos",
     "EvalProg - td8_2026.pdf, exercices 1 à 3, avec « Résoudre une petite instance par énumération » et « Évaluer une formule SAT ».")
bloc("E21", "ep", 75, 2, "apprendre", "Ch. 3 — Indécidabilité et réductions",
     "Chapitre 3, parties 3.1 à 3.4 : « Codage des machines de Turing », « Langage diagonal », « Preuve de l'indécidabilité du langage diagonal », « Réduction », « Problème de l'acceptation », « Problème de l'arrêt ».")
bloc("E22", "ep", 60, 2, "apprendre", "Ch. 3 — RE, co-RE et théorème de Rice",
     "Chapitre 3, parties 3.5 à 3.7 : « Langage semi-décidable », « Classes R, RE et co-RE », « Théorème de Rice ». Puis le « Quiz du chapitre 3 ».")
bloc("E24", "ep", 30, 1, "revision", "Pièges de l'examen d'Évaluation de programmes",
     "Relis « Pièges de l'examen d'Évaluation de programmes » avant l'examen blanc.")
bloc("E25", "ep", 90, 1, "exercice", "Examen blanc d'Évaluation de programmes (1 h 30)",
     "Sans notes, chronométré : le « Quiz final », puis l'exercice 2 du TD 4, l'exercice 4 du TD 7 et l'exercice 4 du TD 8, que tu n'as pas encore faits.")
bloc("E26", "ep", 30, 1, "revision", "Correction de l'examen blanc d'Évaluation de programmes",
     "Corrige avec les corrigés des TD et la fiche de révision, et ajoute à tes pièges ce qui a raté.")
bloc("E23", "ep", 60, 3, "exercice", "TD 6 — Diagonale, réductions et Rice",
     "EvalProg - td6_2026.pdf, exercices 1 à 3, avec « Montrer qu'un problème est indécidable par réduction » et « Appliquer le théorème de Rice ». Seulement si le reste est acquis.")

# ------------------------------------------------------------ Architectures logicielles à objets
bloc("L1", "alo", 45, 1, "apprendre", "Les bases objet et l'examen",
     "Apprends « Encapsulation, héritage et polymorphisme », puis « Réussir l'examen d'ALO » : 6 parties, QCM à −0,25, un pattern non nommé ne rapporte rien.")
bloc("L2", "alo", 75, 1, "apprendre", "UML — La classe et ses relations",
     "Apprends « Représenter une classe en UML », « Relations entre classes en UML », « Multiplicités en UML ». Dessine un exemple de chaque relation sans regarder.")
bloc("L3", "alo", 60, 1, "apprendre", "UML — Agrégation, composition, classe d'association",
     "Apprends « Agrégation ou composition » et « Classe d'association ». Puis les exercices 2.4.2 et 2.4.3 du cours (ArchiObjet - alo - V14.pdf), solutions en 2.5.")
bloc("L4", "alo", 75, 1, "exercice", "UML — Diagramme de classes à partir d'un énoncé",
     "Apprends « Construire un diagramme de classes à partir d'un énoncé », puis fais l'exercice 2.4.4 du cours (du texte au diagramme). Compare avec la solution.")
bloc("L5", "alo", 60, 2, "apprendre", "UML — Diagramme de séquence",
     "Apprends « Diagramme de séquence » (messages, fragments alt et loop), puis l'exercice 2.4.5 du cours.")
bloc("L6", "alo", 60, 1, "apprendre", "SOLID (1) — S et O",
     "Apprends « Principe de responsabilité unique » et « Principe ouvert-fermé » : pour chacun, la définition, un exemple de violation, la correction.")
bloc("L7", "alo", 60, 1, "apprendre", "SOLID (2) — L, I et D",
     "Apprends « Principe de substitution de Liskov », « Principe de ségrégation des interfaces », « Principe d'inversion des dépendances », puis le récapitulatif « Principes SOLID ».")
bloc("L8", "alo", 60, 1, "exercice", "SOLID — Exercices du cours",
     "Exercices 4.5.2 à 4.5.6 du cours, un par principe, solutions en 4.6.")
bloc("L9", "alo", 60, 1, "apprendre", "Code smells et refactoring",
     "Apprends « Code smell » et « Refactoring ». Puis l'exercice 4.5.8 du cours (identifier les code smells).")
bloc("L10", "alo", 60, 1, "exercice", "Analyse et refactoring d'un code",
     "Sujet d'entraînement d'ALO (ArchiObjet - anneeA_devoir1_sujet.pdf), parties 5 et 6 : relève les problèmes en nommant le principe ou le smell, puis compare avec ArchiObjet - anneeA_devoir1_corrige_.pdf.")
bloc("L11", "alo", 60, 1, "apprendre", "Patterns — Les principes GoF",
     "Apprends « Design pattern et anti-pattern », « Principes des patrons GoF », « Privilégier la composition à l'héritage ».")
bloc("L12", "alo", 75, 1, "apprendre", "Patterns de création",
     "Apprends « Pattern Singleton », « Pattern Builder », « Pattern Fabrique », « Pattern Fabrique abstraite » : intention, schéma de classes, quand l'utiliser. Redessine chaque schéma de mémoire.")
bloc("L13", "alo", 75, 1, "apprendre", "Patterns de structure",
     "Apprends « Pattern Composite », « Pattern Décorateur », « Pattern Adaptateur », « Pattern Façade ». Redessine chaque schéma de mémoire.")
bloc("L14", "alo", 75, 1, "apprendre", "Patterns de comportement (1)",
     "Apprends « Pattern Stratégie », « Pattern État », « Pattern Observateur », et la différence entre Stratégie et État.")
bloc("L15", "alo", 75, 1, "apprendre", "Patterns de comportement (2)",
     "Apprends « Pattern Commande », « Pattern Patron de méthode », « Pattern Visiteur », avec un exemple pour chacun.")
bloc("L16", "alo", 60, 1, "exercice", "Choisir le bon pattern",
     "Apprends « Choisir le bon design pattern » et « Confusions fréquentes entre design patterns ». Puis l'exercice 5.3.4.1 du cours (quel patron ?), solutions en 5.3.5.")
bloc("L17", "alo", 60, 1, "exercice", "Une conception maladroite",
     "Exercice 5.3.4.2 du cours, puis « Des code smells vers les patterns ».")
bloc("L18", "alo", 60, 2, "apprendre", "Architectures",
     "Apprends « Architecture en couches », « Client-serveur et pair à pair », « Monolithe et microservices », « Modèle MVC », « Injection de dépendances ». Puis les exercices 6.6 du cours.")
bloc("L19", "alo", 60, 1, "revision", "Les 14 patterns de mémoire",
     "Redessine les 14 patterns sans regarder, avec leur nom et leur intention, puis vérifie avec les notes.")
bloc("L20", "alo", 75, 1, "exercice", "Conception avec patterns",
     "Demande à Claude un énoncé de conception avec 4 ou 5 points d'attention, comme la partie 5 de l'examen. Pour chacun : le pattern, son nom écrit sur le schéma, une phrase de justification. Puis demande la correction.")
bloc("L21", "alo", 30, 1, "revision", "Pièges de l'examen d'ALO",
     "Relis « Pièges de l'examen d'ALO » avant l'examen blanc.")
bloc("L22", "alo", 180, 1, "exercice", "Examen blanc d'ALO (3 h)",
     "ArchiObjet - examen3_sujet(1).pdf en entier, chronométré, sans document. Au QCM, ne réponds pas quand tu hésites.")
bloc("L23", "alo", 60, 1, "revision", "Correction de l'examen blanc d'ALO",
     "ArchiObjet - examen3_corrige(1).pdf partie par partie : note les points perdus et pourquoi.")

# ------------------------------------------------------------ Fondement du test
bloc("F1", "fdt", 30, 1, "apprendre", "L'examen de FDT",
     "Apprends « Réussir l'examen de FDT » : 80 QCM en 3 h, sans points négatifs, donc tu réponds à tout.")
bloc("F2", "fdt", 75, 1, "apprendre", "Ch. 1 — Pourquoi tester",
     "Apprends « Objectifs du test », « Test et débogage », « Erreur, défaut, défaillance et cause racine », « Assurance qualité et contrôle qualité ». Explique la chaîne erreur, défaut, défaillance avec un exemple à toi.")
bloc("F3", "fdt", 30, 1, "apprendre", "Ch. 1 — Les sept principes du test",
     "Apprends « Les sept principes du test » : comprends chaque principe avec un exemple, puis relie des situations au bon principe, en QCM. Inutile de les réciter.")
bloc("F4", "fdt", 75, 1, "apprendre", "Ch. 1 — Processus, rôles, indépendance",
     "Apprends « Activités et testware du processus de test », « Contexte du processus de test », « Traçabilité en test », « Rôles de management des tests et de testeur », « Compétences du testeur », « Approche équipe intégrée », « Indépendance du test ». Puis les questions de révision Q1 à Q7 du support Expleo (FDT - Testeur Certifié Niveau Fondation_V4.0_260923_Enoncés.pdf).")
bloc("F5", "fdt", 60, 1, "apprendre", "Ch. 2 — Le test dans le cycle de vie",
     "Apprends « Le test dans le cycle de vie du développement », « TDD, ATDD et BDD », « DevOps et test », « Approche shift left », « Rétrospectives et amélioration des processus ». Les vidéos 047 à 053 du cours disent la même chose, si tu préfères.")
bloc("F6", "fdt", 75, 1, "apprendre", "Ch. 2 — Niveaux et types de test",
     "Apprends « Niveaux de test », « Types de test », « Test de confirmation et test de régression », « Test de maintenance » (vidéos 054 à 057). Puis les questions Q8 à Q14 du support Expleo.")
bloc("F7", "fdt", 75, 1, "apprendre", "Ch. 3 — Test statique et revues",
     "Apprends « Test statique », « Bénéfices du feedback précoce et fréquent », « Processus de revue », « Rôles dans une revue », « Types de revues », « Facteurs de réussite des revues » (vidéos 059 à 068). Puis les questions Q15 à Q21.")
bloc("F8", "fdt", 75, 1, "apprendre", "Ch. 4 — Partitions et valeurs limites",
     "Apprends « Familles de techniques de test », « Partitions d'équivalence », « Analyse des valeurs limites ». Refais les calculs d'exemple des notes.")
bloc("F9", "fdt", 75, 1, "exercice", "Ch. 4 — Exercices 1 à 5 (partitions, limites)",
     "Support Expleo, exercices 1 à 5. Vérifie chaque réponse avec les notes ; en cas de doute, demande à Claude de t'expliquer.")
bloc("F10", "fdt", 45, 1, "apprendre", "Ch. 4 — Tables de décision",
     "Apprends « Test par tables de décision » : une règle par colonne. Construis la table de l'exemple de la note sans regarder.")
bloc("F11", "fdt", 60, 1, "exercice", "Ch. 4 — Exercices 6 à 9 (tables de décision)",
     "Support Expleo, exercices 6 à 9, puis vérifie avec la note.")
bloc("F12", "fdt", 45, 1, "apprendre", "Ch. 4 — Transitions d'état",
     "Apprends « Test de transition d'état » : états, transitions, couverture 0-switch. Dessine le diagramme de l'exemple de la note.")
bloc("F13", "fdt", 60, 1, "exercice", "Ch. 4 — Exercices 10 à 14 (transitions d'état)",
     "Support Expleo, exercices 10 à 14, puis vérifie avec la note.")
bloc("F14", "fdt", 60, 1, "apprendre", "Ch. 4 — Boîte blanche",
     "Apprends « Test et couverture des instructions », « Test et couverture des branches », « Valeur du test boîte blanche ». Puis les exercices 15 et 16 du support Expleo.")
bloc("F15", "fdt", 60, 2, "apprendre", "Ch. 4 — Expérience et approches collaboratives",
     "Apprends « Estimation d'erreurs », « Test exploratoire », « Test basé sur des checklists », « User stories collaboratives et critères d'acceptation », « Développement piloté par les tests d'acceptation ». Puis les questions Q22 à Q27.")
bloc("F16", "fdt", 75, 1, "apprendre", "Ch. 5 — Planifier et estimer",
     "Apprends « Plan de test », « Contribution du testeur à la planification agile », « Critères d'entrée et de sortie », « Techniques d'estimation des tests » (refais les calculs à trois points et par ratio), « Priorisation des cas de test », « Pyramide des tests », « Quadrants de test ».")
bloc("F17", "fdt", 75, 1, "apprendre", "Ch. 5 — Risques, pilotage et défauts",
     "Apprends « Risque en test », « Analyse et contrôle des risques produit », « Pilotage, contrôle et clôture des tests », « Métriques de test », « Rapports de test et communication », « Gestion de la configuration », « Gestion des défauts et rapport de défaut ». Puis les questions Q28 à Q33.")
bloc("F18", "fdt", 45, 1, "apprendre", "Ch. 6 — Outils de test",
     "Apprends « Outils de test » et « Bénéfices et risques de l'automatisation des tests » : sache distinguer un bénéfice d'un risque, sans les apprendre par cœur. Puis les questions Q34 et Q35.")
bloc("F19", "fdt", 45, 2, "exercice", "Les 35 questions de révision d'une traite",
     "Support Expleo, Q1 à Q35 sans regarder tes notes. Réapprends la note de chaque question ratée.")
bloc("F20", "fdt", 30, 1, "revision", "Pièges des QCM de FDT",
     "Relis « Pièges des QCM de FDT » avant l'examen blanc.")
bloc("F21", "fdt", 180, 1, "exercice", "Examen blanc de FDT (3 h)",
     "FDT - Sujet_Examen_FDT_2025_2026.pdf : 80 questions en 3 h, sans document. Réponds à tout.")
bloc("F22", "fdt", 60, 1, "revision", "Correction de l'examen blanc de FDT",
     "FDT - Correction_Examen_FDT_2025_2026.pdf : classe tes erreurs par chapitre et réapprends les notes concernées.")

# ------------------------------------------------------------ Ingénierie des exigences
bloc("I1", "idex", 60, 1, "apprendre", "Ch. 1 — Ce qu'est une exigence",
     "Dans l'appli, Ingénierie des exigences, chapitre 1, partie 1 : « Besoin, problème, produit d'activité et solution », « Risque de la non-qualité », « Exigence » (la définition IEEE en 3 points).")
bloc("I2", "idex", 60, 1, "apprendre", "Ch. 1 — Types et niveaux d'exigences",
     "Chapitre 1, parties 2 et 3 : « Types d'exigences », « Exigence interne et externe », « Niveaux d'exigences et raffinement ». Puis « Exigence fonctionnelle et non fonctionnelle » et « ISO 25010 ».")
bloc("I3", "idex", 60, 1, "apprendre", "Ch. 1 — Attributs des exigences",
     "Chapitre 1, partie 4 : « Attributs d'une exigence », « MoSCoW », « Criticité », « Valeur métier », « Statut d'une exigence ».")
bloc("I4", "idex", 60, 1, "apprendre", "Ch. 1 — Qualité des exigences",
     "Chapitre 1, partie 5 : « Qualité des exigences », « INVEST » (S = Small et V = Valuable, à ne pas confondre avec SMART), « Qualité d'un ensemble d'exigences », « Vérification et validation ».")
bloc("I5", "idex", 75, 2, "apprendre", "Ch. 1 — Normes, contexte et processus",
     "Chapitre 1, parties 5 bis à 6 : « Normes et standards de l'ingénierie des exigences », « Analyse métier », « Processus générique d'ingénierie des exigences », « Facteurs nuisant au processus d'ingénierie des exigences », « Gestion des exigences », « Rôles en ingénierie des exigences ».")
bloc("I6", "idex", 60, 1, "apprendre", "Ch. 1 — Cycle en V, Agile et user stories",
     "Chapitre 1, partie 7 : « Cycle en V et Agile », « Scrum », « User story », « Critères d'acceptation », « Hiérarchie des exigences agiles », « Facteurs de réussite et de risque en Agile ».")
bloc("I7", "idex", 60, 1, "exercice", "Ch. 1 — Cahier d'exercices",
     "IngExigences - 3_Cours EAD IDEX - Cahier des exercices - Chapitre 1 (exercices A à D) sans regarder, puis le fichier de correction du chapitre 1. En vrai ou faux, écris toujours la correction d'une affirmation fausse.")
bloc("I8", "idex", 75, 1, "apprendre", "Ch. 2 — Les parties prenantes",
     "Chapitre 2, partie 3 : « Partie prenante », « Client », « Contrat client », « Vision du projet », « Identification des parties prenantes » (7 étapes), « Questions pour identifier les parties prenantes », « Carte des parties prenantes YouBank ».")
bloc("I9", "idex", 45, 1, "apprendre", "SMART — Les objectifs métier",
     "Apprends « SMART », « SMART - questions à se poser » et « Rédiger un objectif SMART ». Puis mets INVEST et SMART côte à côte avec « Pièges de l'examen d'IDEX ».")
bloc("I10", "idex", 75, 1, "apprendre", "Ch. 2 — L'élicitation",
     "Chapitre 2, partie 4 : « Élicitation des exigences », « Techniques d'élicitation » (10 techniques en 4 familles) et « Choisir une technique d'élicitation ».")
bloc("I11", "idex", 45, 2, "apprendre", "Ch. 2 — Décrire les exigences",
     "Chapitre 2, partie 6 : « Approches de description des exigences » (les 4 approches), « Gabarits de phrases d'exigence », « Modèles graphiques ».")
bloc("I12", "idex", 60, 1, "exercice", "Ch. 2 — Cahier d'exercices",
     "Cahier des exercices du chapitre 2 (A : parties prenantes, B : exigences) sans regarder, puis la correction du chapitre 2.")
bloc("I13", "idex", 75, 1, "apprendre", "Ch. 3 — Analyser les exigences",
     "Chapitre 3, partie 2 : « Analyse des exigences », « Estimation de la charge des exigences », « Priorisation des exigences », « Acceptation des exigences », « Modèles d'analyse », « Notation BPMN ».")
bloc("I14", "idex", 45, 2, "apprendre", "Ch. 3 — Spécifier les exigences",
     "Chapitre 3, partie 3 : « Spécification des exigences », « Degrés de formalisation d'une spécification », « Documentation riche des exigences ».")
bloc("I15", "idex", 60, 2, "apprendre", "Ch. 3 — Les exigences en Agile",
     "Chapitre 3, partie 4 : « Product Owner », « Équipe de développement Agile », « Scrum Master », « Backlog du produit », « Atelier d'exigences Agile », « Facteurs de valeur métier ».")
bloc("I16", "idex", 45, 1, "apprendre", "Les risques",
     "Apprends « Risque projet et risque produit » et « Rédiger un risque » (probabilité × impact).")
bloc("I17", "idex", 45, 1, "apprendre", "Méthode de l'étude de cas",
     "Apprends « Réussir une étude de cas d'exigences » : ce qu'on attend dans chaque partie de la copie.")
bloc("I18", "idex", 60, 1, "exercice", "YouBank — Objectifs métier",
     "À partir du document 01 (présentation), écris toi-même les objectifs métier SMART, puis compare avec le document 02.")
bloc("I19", "idex", 60, 1, "exercice", "YouBank — Parties prenantes et besoins",
     "Écris la liste des parties prenantes et des besoins métier, puis compare avec les documents 03 et 04.")
bloc("I20", "idex", 45, 1, "exercice", "YouBank — Risques produit et projet",
     "Écris 5 risques (probabilité × impact), puis compare avec le document 05.")
bloc("I21", "idex", 60, 2, "exercice", "YouBank — Processus et spécification",
     "Lis le processus BPMN (document 06), rédige 5 exigences avec un gabarit, puis compare avec la spécification (document 07).")
bloc("I22", "idex", 90, 1, "exercice", "Étude de cas chronométrée (1 h 30)",
     "Le sujet « Prélèvement à la source » en 1 h 30, sans notes : objectifs SMART, parties prenantes, risques, exigences. Compare ensuite avec ta copie corrigée.")
bloc("I23", "idex", 45, 1, "revision", "Pièges et vrai ou faux",
     "Relis « Pièges de l'examen d'IDEX », puis 10 vrai ou faux dans l'appli : corrige toujours les affirmations fausses.")

# ------------------------------------------------------------ Rattrapage du dimanche (ne passe jamais en retard)
for n in range(1, 5):
    bloc(f"R{n}", "rep", 60, 2, "marge", "Rattrapage de la semaine",
         "Rattrape les blocs « En retard », les Essentiels d'abord. S'il n'y en a pas, refais un exercice raté cette semaine.")

# ------------------------------------------------------------ Les séances, jour par jour
JOURS = {
    "2026-12-14": ["A1", "A2", "F1", "F2", "I1"],
    "2026-12-15": ["E1", "E2", "A3", "L1", "L2"],
    "2026-12-16": ["A4", "F3", "F4", "I2"],
    "2026-12-17": ["E3", "E4", "A5", "L3"],
    "2026-12-18": ["A6", "I3", "I4", "F5"],
    "2026-12-19": ["E5", "A7", "L4"],
    "2026-12-20": ["A8", "F6", "R1"],
    "2026-12-21": ["E6", "A9", "L5", "I5"],
    "2026-12-22": ["A10", "F7", "L6", "I6"],
    "2026-12-23": ["E7", "A11", "L7", "I7"],
    "2026-12-24": ["E8", "F8", "L8"],
    "2026-12-27": ["A12", "F9", "R2"],
    "2026-12-28": ["A13", "E9", "L9", "I8"],
    "2026-12-29": ["A14", "F10", "F11", "I9", "E10"],
    "2026-12-30": ["E11", "L10", "I10", "A15"],
    "2026-12-31": ["F12", "F13", "L11", "A16"],
    "2027-01-02": ["E13", "A17", "I11", "I12"],
    "2027-01-03": ["A18", "L12", "R3"],
    "2027-01-04": ["E14", "A20", "F14", "I13"],
    "2027-01-05": ["E15", "A21", "L13", "F15"],
    "2027-01-06": ["E16", "A22", "L14", "F16"],
    "2027-01-07": ["E17", "A23", "L15", "I14"],
    "2027-01-08": ["E18", "A24", "F17", "I15"],
    "2027-01-09": ["A25", "L16", "F18", "I16"],
    "2027-01-10": ["A26", "L17", "E19", "R4"],
    "2027-01-11": ["A27", "F19", "F20", "I17", "L18"],
    "2027-01-12": ["F21", "I18"],
    "2027-01-13": ["F22", "A28", "L19", "L20"],
    "2027-01-14": ["I19", "L21", "L22"],
    "2027-01-15": ["L23", "A29", "A30", "I20"],
    "2027-01-16": ["A31", "A32"],
    "2027-01-17": ["A33", "E20", "E21"],
    "2027-01-18": ["E22", "E24", "E25", "I21"],
    "2027-01-19": ["E26", "I22", "I23", "E23"],
}

RATTRAPAGE = "Rattrape d'abord les blocs « En retard », les Essentiels en premier. S'il ne reste rien, révise la matière où tu te sens le plus faible."
MARGE_JOURS = {
    "2027-01-20": [("rep", 90, 1, "Rattrapage", RATTRAPAGE),
                   ("agc", 90, 2, "Révision d'AGC", "Refais l'exercice le plus raté de l'examen blanc, puis relis « Pièges de l'examen d'AGC ». En cas de doute, commence par la programmation linéaire."),
                   ("alo", 60, 2, "Révision d'ALO", "Redessine 5 patterns de mémoire et relis « Pièges de l'examen d'ALO ».")],
    "2027-01-21": [("rep", 90, 1, "Rattrapage", RATTRAPAGE),
                   ("fdt", 90, 2, "Révision de FDT", "Refais les questions ratées à l'examen blanc et relis « Pièges des QCM de FDT »."),
                   ("idex", 60, 2, "Révision d'IDEX", "« Pièges de l'examen d'IDEX » (INVEST contre SMART), puis une partie de l'étude de cas YouBank.")],
    "2027-01-22": [("rep", 60, 1, "Rattrapage", RATTRAPAGE),
                   ("ep", 75, 2, "Révision d'Évaluation de programmes", "« Pièges de l'examen d'Évaluation de programmes », puis un Master Theorem, un calcul de boucles et une preuve d'appartenance à NP, sans notes."),
                   ("agc", 90, 2, "Révision d'AGC", "Un exercice de programmation dynamique et un simplexe complet, sans aide.")],
    "2027-01-25": [("rep", 60, 1, "Rattrapage", RATTRAPAGE),
                   ("alo", 60, 2, "Révision d'ALO", "Refais la partie conception de l'examen blanc sans regarder ta copie."),
                   ("fdt", 60, 2, "Révision de FDT", "Relis le résumé de la fiche de FDT, puis 20 questions de l'examen blanc prises au hasard."),
                   ("idex", 60, 2, "Révision d'IDEX", "Relis le résumé de la fiche d'IDEX et fais 10 vrai ou faux.")],
    "2027-01-26": [("rep", 60, 1, "Veille d'examen", "Relis seulement les résumés (« L'essentiel ») des cinq fiches et les notes de pièges. Prépare tes affaires et couche-toi tôt.")],
}

# ------------------------------------------------------------ Construction
days = []
d = START
while d < EXAM:
    if d not in LIBRES:
        days.append(d.isoformat())
    d += dt.timedelta(days=1)
expected = set(JOURS) | set(MARGE_JOURS)
assert set(days) == expected, sorted(set(days) ^ expected)

used = [k for keys in JOURS.values() for k in keys]
assert len(used) == len(set(used)), "bloc placé deux fois"
assert set(used) == set(B), sorted(set(B) ^ set(used))

# Dans chaque matière, les blocs passent dans l'ordre où ils sont définis.
order = {k: i for i, k in enumerate(B)}
for s in EXAM_SUBJECTS:
    seq = [k for k in used if B[k]["s"] == s]
    assert seq == sorted(seq, key=order.get), (s, seq)

APPLI = "Répétition espacée — appli Interro"
plan = []
prev_learned = []
for key in days:
    if key in MARGE_JOURS:
        veille = key == days[-1]
        app = {"s": "rep", "m": 30 if veille else 60, "p": 2 if veille else 1, "k": "revision", "t": APPLI,
               "d": "Répétition légère, 30 minutes au plus." if veille else "Mode Réviser de l'appli : une interro sur tes points fragiles, puis sur la matière que tu révises aujourd'hui."}
        tasks = [app] + [{"s": s, "m": m, "p": p, "k": "marge", "t": t, "d": dsc} for s, m, p, t, dsc in MARGE_JOURS[key]]
        for n, t in enumerate(tasks):
            t["id"] = f"{ID_PREFIX}-{key}-{n}"
        plan.append({"date": key, "marge": True, "tasks": tasks})
        prev_learned = []
        continue
    blocks = [dict(B[k]) for k in JOURS[key]]
    if not plan:
        app = {"s": "rep", "m": 15, "p": 1, "k": "revision", "t": "Prise en main de l'appli Interro",
               "d": "Premier jour : il n'y a encore rien à réviser. Ouvre l'appli et vérifie que les cinq matières y sont : tu feras les blocs « apprendre » du jour dans son mode Apprendre."}
    else:
        desc = "Mode Réviser de l'appli : "
        if prev_learned:
            desc += "une interro sur ce que tu as appris à la dernière séance (" + " · ".join(prev_learned) + "), puis une sur tes points fragiles."
        else:
            desc += "une interro sur tes points fragiles, puis sur la matière de ton choix."
        app = {"s": "rep", "m": 60, "p": 1, "k": "revision", "t": APPLI, "d": desc}
    tasks = [app] + blocks
    for n, t in enumerate(tasks):
        t["id"] = f"{ID_PREFIX}-{key}-{n}"
    plan.append({"date": key, "tasks": tasks})
    prev_learned = [b["t"] for b in blocks if b["s"] in EXAM_SUBJECTS and b["k"] == "apprendre"]

out = {"marge": MARGE.isoformat(), "generated": dt.date.today().isoformat(), "exam": EXAM.isoformat(), "days": plan}
json.dump(out, sys.stdout, ensure_ascii=False, separators=(",", ":"))

# Contrôles affichés sur la sortie d'erreur
for p in plan:
    cours = sum(t["m"] for t in p["tasks"] if t["t"] not in (APPLI, "Prise en main de l'appli Interro"))
    ess = sum(t["m"] for t in p["tasks"] if t["p"] == 1)
    jour = dt.date.fromisoformat(p["date"]).strftime("%a")
    print(f"{p['date']} {jour} {'marge' if p.get('marge') else '     '} cours {cours:3d} min ({cours / 60:.2f} h), essentiels {ess:3d}", file=sys.stderr)
subj = {}
for p in plan:
    for t in p["tasks"]:
        subj[t["s"]] = subj.get(t["s"], 0) + t["m"]
print({s: f"{m / 60:.1f} h" for s, m in subj.items()}, file=sys.stderr)
notes = sorted({n for b in B.values() for n in re.findall(r"« ([^»]+) »", b["d"])})
print("NOTES", json.dumps(notes, ensure_ascii=False), file=sys.stderr)
