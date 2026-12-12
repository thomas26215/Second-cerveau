"""Génère le planning de révision (JSON), version 2 : du 14 décembre 2026 aux examens du 27 janvier 2027.

Repart de zéro (demandé par Thomas le 12/12/2026) avec les cinq matières d'examen, 1 h par jour
de répétition espacée dans l'appli Interro (en plus des cours) et une semaine de révision du 20 au 26 janvier.
Usage : python3 -I gen_plan.py > plan.json
"""
import datetime as dt
import json
import sys

START = dt.date(2026, 12, 14)
MARGE = dt.date(2027, 1, 20)
EXAM = dt.date(2027, 1, 27)
DEVOIR = dt.date(2026, 12, 18)
FERIES = {dt.date(2026, 12, 25), dt.date(2027, 1, 1)}
EXAM_SUBJECTS = ("ep", "agc", "alo", "fdt", "idex")

B = {}


def bloc(key, s, m, p, k, t, d):
    """Un bloc de travail : matière, minutes, priorité (1 à 3), type, titre, consigne."""
    assert key not in B, key
    B[key] = {"s": s, "m": m, "p": p, "k": k, "t": t, "d": d}


# ------------------------------------------------------------ Évaluation de programmes : le devoir (rendu le 18 déc.)
bloc("DV1", "ep", 45, 1, "apprendre", "Fiche 3 — P, NP et certificats",
     "Lis « Vocabulaire de P et NP », « Montrer qu'un problème est dans NP » et « Certificats de l'ensemble stable, de la clique, de SAT et de la 3-coloration ». Redis chaque définition avec tes mots.")
bloc("DV2", "ep", 60, 1, "devoir", "Devoir — Ex. 3 : P, NP, Ensemble Stable dans NP",
     "Rédige seul les définitions de P et de NP, puis montre qu'Ensemble Stable est dans NP en suivant la méthode : certificat, taille, vérification, temps.")
bloc("DV3", "ep", 45, 1, "devoir", "Devoir — Ex. 3 (NP-complet) et Ex. 2",
     "Définis NP-complet (les deux conditions). Ex. 2 : compte ce que l'algorithme naïf essaie et le travail fait pour chaque essai, écris le coût puis son ordre de grandeur, et calcule-le pour les valeurs de n de l'énoncé.")
bloc("DV4", "ep", 45, 1, "apprendre", "Fiche 3 — Réductions polynomiales",
     "« Construire une réduction polynomiale » et « Conséquences d'une réduction polynomiale », puis refais sans regarder la réduction de la clique à l'ensemble stable.")
bloc("DV5", "ep", 60, 1, "devoir", "Devoir — Ex. 4 Q1 : Stable ≤p Couverture",
     "Rédige la réduction avec tes mots : construction de l'instance, les deux sens de l'équivalence, temps polynomial.")
bloc("DV6", "ep", 45, 1, "devoir", "Devoir — Ex. 4 Q2 : comprendre l'Ensemble Dominant",
     "Dessine 3 petits graphes et trouve à la main un ensemble dominant de taille minimale dans chacun. Note ce qui change par rapport à une couverture de sommets.")
bloc("DV7", "ep", 60, 1, "devoir", "Devoir — Ex. 4 Q2 : la réduction",
     "À partir d'une instance (G, k) de Couverture, quelle instance d'Ensemble Dominant construire ? Teste tes idées sur tes petits graphes, puis rédige construction, deux sens et temps polynomial. Claude peut te poser des questions, pas te donner la réponse.")
bloc("DV8", "ep", 30, 1, "devoir", "Devoir — Ex. 4 Q3 : décidabilité contre complexité",
     "Relis « Problème décidable et indécidable » et « Problème traitable et non traitable » (ton point faible), puis réponds avec un exemple tiré de l'énoncé.")
bloc("DV9", "ep", 60, 1, "devoir", "Machine de Turing, puis Ex. 1 Q1",
     "« Machine de Turing », « Fonction de transition », « Configuration d'une machine de Turing », et déroule « Calcul sur la machine des mots de longueur paire ». Puis Ex. 1 Q1, en t'appuyant sur « Thèse de Church-Turing » et « Langage décidable ».")
bloc("DV10", "ep", 60, 1, "devoir", "Devoir — Ex. 1 Q2 : la machine et son nombre d'actions",
     "Décris l'idée de la machine (ses états, ce qu'elle lit et écrit pour tester une arête), puis estime son nombre d'actions en fonction de n et m.")
bloc("DV11", "ep", 60, 1, "devoir", "Devoir — Partie II : le tableau dynamique",
     "Calcule à la main le coût de chaque insertion jusqu'à la 10e en suivant la règle de l'énoncé, puis cherche le coût total pour N insertions et le coût d'une insertion en moyenne.")
bloc("DV12", "ep", 30, 1, "devoir", "Devoir — Relecture",
     "Relis tout le devoir, vérifie chaque formule et chaque justification, et note ce qui te fait encore douter.")
bloc("DV13", "ep", 45, 1, "devoir", "Devoir — Mise au propre et rendu",
     "Lève tes derniers doutes avec tes notes, mets en forme et dépose le devoir aujourd'hui.")

# ------------------------------------------------------------ Évaluation de programmes : après le devoir (parties mécaniques d'abord)
bloc("E1", "ep", 45, 1, "apprendre", "Définitions de base et pièges",
     "Fiche de révision d'Évaluation de programmes : « Pièges à revoir en premier », puis la section 1 (problème, instance, problème de décision, algorithme mécanique, décidable contre traitable). Cache et récite.")
bloc("E2", "ep", 60, 1, "exercice", "Calculer une complexité",
     "Section 2 de la fiche : notations O et Θ, règles de comptage, sommes usuelles, boucles imbriquées. Puis TD 4, exercices 1 à 3 sans corrigé.")
bloc("E3", "ep", 60, 1, "exercice", "Master Theorem",
     "Section 3 : « Récurrence de type diviser pour régner », « Master Theorem » (l'exposant est log_b a, pas a), « Récurrences classiques ». Puis TD 5, exercice 1 sans corrigé.")
bloc("E4", "ep", 45, 2, "exercice", "Déroulage : Hanoï et Fibonacci",
     "« Complexité des tours de Hanoï », « Complexité de Fibonacci naïf », « Pièges de la récursivité ». Déroule T(n) = 2T(n−1) + 1 à la main, puis TD 5, exercices 2 et 3.")
bloc("E5", "ep", 60, 2, "exercice", "Machines de Turing",
     "Section 4 de la fiche : le septuplet et les transitions ; déroule « Machine qui ajoute 1 à un nombre binaire » sur 1011. Puis un exercice du TD 1 sans corrigé.")
bloc("E6", "ep", 60, 2, "exercice", "P, NP et NP-complétude",
     "Sections 5 et 6 : « Prouver qu'un problème est NP-complet en 5 étapes » et les deux réductions du TD 7. Puis TD 7, exercices 1 et 2 sans corrigé.")
bloc("E7", "ep", 45, 2, "apprendre", "Problèmes NP-complets classiques",
     "« Frontière entre 2 et 3 », « Complexité pseudo-polynomiale », « Quatre stratégies face à un problème NP-difficile », « Pièges des problèmes NP-complets ». Puis TD 8, exercice 1.")
bloc("E8", "ep", 45, 3, "apprendre", "Décidabilité (en dernier)",
     "Section 7 de la fiche : R, RE et co-RE, problème de l'arrêt, sens d'une réduction, théorème de Rice. Seulement si le reste est acquis.")
bloc("E9", "ep", 90, 1, "exercice", "Examen blanc d'Évaluation de programmes (1 h 30)",
     "Refais les exercices 2 à 4 du devoir sans notes, chronométré, comme le jour J.")
bloc("E10", "ep", 30, 1, "revision", "Correction de l'examen blanc",
     "Compare avec ta copie corrigée et la fiche ; ajoute ce qui a raté à tes pièges.")

# ------------------------------------------------------------ Algorithmes sur les graphes et combinatoire
bloc("A1", "agc", 30, 1, "apprendre", "L'examen et les objets autorisés",
     "« Réussir l'examen d'AGC » (3 exercices qui reviennent chaque année), « Objets algorithmiques autorisés en AGC » (Liste, File, Pile) et « Pièges de l'examen d'AGC ».")
bloc("A2", "agc", 90, 1, "exercice", "Prog. linéaire — Modéliser",
     "« Optimisation combinatoire » et « Programme linéaire » : variables, fonction objectif, contraintes. Puis ExosProgLin, exercice 1 : écris le programme linéaire seul.")
bloc("A3", "agc", 90, 1, "exercice", "Prog. linéaire — Résolution graphique",
     "« Résolution graphique d'un programme linéaire » : trace les contraintes et le polygone, fais glisser la droite objectif. ExosProgLin, exercices 2 et 5.")
bloc("A4", "agc", 60, 1, "exercice", "Prog. linéaire — Formes canonique et standard",
     "« Forme canonique et forme standard » (variables d'écart), puis ExosProgLin, exercice 3 (réécriture).")
bloc("A5", "agc", 90, 1, "exercice", "Simplexe — Principe et premier pivot",
     "« Méthode du simplexe » : variables de base et hors base, variable entrante, variable sortante. Déroule le premier pivot sur l'exercice 1 ; la FAQ du cours (faq.pdf) répond aux doutes classiques.")
bloc("A6", "agc", 75, 1, "exercice", "Simplexe — Jusqu'à l'optimum",
     "Termine le simplexe de l'exercice 1, puis refais l'exercice 2 au simplexe et vérifie que tu retrouves la solution graphique.")
bloc("A7", "agc", 75, 1, "exercice", "Prog. linéaire — Réduire à deux variables",
     "« Réduire un programme linéaire à deux variables », puis ExosProgLin, exercice 4 (aliment pour bétail) seul.")
bloc("A8", "agc", 75, 1, "exercice", "Prog. linéaire — Exercice d'annale",
     "Exercice 3 de AGC-exam2526 (vente de fruits) seul, puis compare avec Correction-AGC-exam2526 et la note « Vente de fruits par programmation linéaire ».")
bloc("A9", "agc", 75, 1, "apprendre", "Prog. dynamique — Principe",
     "« Programmation dynamique » et « Mémoïsation » : sous-structure optimale, récurrence, tableau. Puis le premier exercice de ExosProgDyn.")
bloc("A10", "agc", 90, 1, "exercice", "Prog. dynamique — Concevoir un algorithme",
     "« Concevoir un algorithme de programmation dynamique » : refais le sac à dos (tableau V[i][c]) sans regarder, puis un exercice de ExosProgDyn.")
bloc("A11", "agc", 60, 2, "exercice", "Prog. dynamique — Exercices",
     "Un exercice de plus de ExosProgDyn, en écrivant les quatre étapes : structure, récurrence, algorithme, complexité.")
bloc("A12", "agc", 75, 1, "apprendre", "Glouton — Principe et preuve",
     "« Programmation gloutonne », « Prouver qu'un algorithme glouton est optimal ou non », « Problème du choix d'activités ».")
bloc("A13", "agc", 60, 2, "exercice", "Glouton — Exercices",
     "Un ou deux exercices de ExosProgGlouton, puis « Glouton ou dynamique ».")
bloc("A14", "agc", 90, 1, "exercice", "Exercice d'annale — dynamique ou glouton",
     "Exercice 2 de AGC-exam2526 seul, puis compare avec Correction-AGC-exam2526.")
bloc("DM1", "agc", 105, 1, "devoir", "DM2 d'AGC — Exercice 1 (ton travail)",
     "Plus long chemin dans un graphe trié. Le sujet interdit l'IA (c'est une fraude) : travaille seul, avec ton cours et tes notes. Date de rendu à vérifier sur Moodle ; si elle tombe plus tôt, avance ces blocs.")
bloc("DM2", "agc", 105, 1, "devoir", "DM2 d'AGC — Exercice 2 (ton travail)",
     "Le damier. Même règle : seul, sans IA.")
bloc("DM3", "agc", 30, 1, "devoir", "DM2 d'AGC — Relecture et rendu",
     "Vérifie que chaque réponse est justifiée et que tes algorithmes n'utilisent que Liste, File et Pile, puis dépose le devoir.")
bloc("G1", "agc", 75, 2, "apprendre", "Graphes — Vocabulaire, mémoire, connexité",
     "« Graphe, sommet, arête et arc », « Adjacence, incidence et successeurs », « Représenter un graphe en mémoire », « Chemin, chaîne, cycle et circuit », « Connexité et forte connexité », « Calculer les composantes connexes ».")
bloc("G2", "agc", 75, 1, "exercice", "Graphes — Parcours en largeur et en profondeur",
     "« Bordure et parcours d'un graphe », « Parcours en largeur », « Parcours en profondeur », « Retrouver un chemin avec le tableau des pères ». Déroule les deux parcours à la main sur un graphe de 6 sommets.")
bloc("G3", "agc", 90, 2, "exercice", "Graphes — Plus courts chemins",
     "« Algorithme de Dijkstra », « Algorithme de Bellman-Ford », « Algorithme de Floyd-Warshall ». Déroule Dijkstra à la main, puis dis quand chacun s'applique.")
bloc("G4", "agc", 90, 1, "apprendre", "Arbres et problèmes classiques",
     "« Arbre, forêt et arborescence », « Trier avec un arbre binaire », « Arbre couvrant de poids minimal », « Coloration gloutonne d'un graphe », « Cycles eulériens et postier chinois », « Cycles hamiltoniens et approximation du voyageur de commerce ».")
bloc("G5", "agc", 75, 1, "exercice", "Écrire un algorithme sur un graphe",
     "Un exercice de ExosAlgoGraphes : d'abord « proposer une solution » en phrases, puis « donner l'algorithme » avec Liste, File et Pile seulement, commenté.")
bloc("G6", "agc", 90, 1, "exercice", "Exercice d'annale — graphe ou arbre",
     "Exercice 1 de AGC-exam2526 seul, puis compare avec Correction-AGC-exam2526.")
bloc("A15", "agc", 180, 1, "exercice", "Examen blanc d'AGC (3 h)",
     "exam2425 en entier, chronométré, sans document. Commence par la programmation linéaire.")
bloc("A16", "agc", 45, 1, "revision", "Correction de l'examen blanc d'AGC",
     "Il n'y a pas de corrigé pour 2024-2025 : compare avec tes notes et le corrigé de 2025-2026, puis montre tes réponses à Claude.")

# ------------------------------------------------------------ Architectures logicielles à objets
bloc("L1", "alo", 30, 1, "apprendre", "L'examen et les bases objet",
     "« Réussir l'examen d'ALO » (barème, QCM à −0,25, un pattern non nommé ne rapporte rien), « Pièges de l'examen d'ALO », « Encapsulation, héritage et polymorphisme ».")
bloc("L2", "alo", 90, 1, "apprendre", "UML — Classes et relations",
     "« Représenter une classe en UML », « Relations entre classes en UML », « Multiplicités en UML », « Agrégation ou composition », « Classe d'association ». Dessine un exemple de chaque relation sans regarder.")
bloc("L3", "alo", 90, 1, "exercice", "UML — Diagramme de classes à partir d'un énoncé",
     "« Construire un diagramme de classes à partir d'un énoncé », puis le devoir 1 d'ALO (anneeA_devoir1_sujet), parties 1 et 2 sans corrigé ; compare avec anneeA_devoir1_corrige.")
bloc("L4", "alo", 90, 1, "apprendre", "Les principes SOLID",
     "Les cinq notes de principes et « Principes SOLID ». Pour chaque lettre : la définition, un exemple de violation, la correction.")
bloc("L5", "alo", 75, 2, "apprendre", "Patterns — Principes GoF et création",
     "« Principes des patrons GoF », « Privilégier la composition à l'héritage », « Design pattern et anti-pattern », puis Singleton, Builder, Fabrique et Fabrique abstraite : intention et schéma.")
bloc("L6", "alo", 75, 1, "apprendre", "Patterns — Structure",
     "Composite, Décorateur, Adaptateur, Façade : intention, schéma de classes, quand l'utiliser. Redessine chaque schéma de mémoire.")
bloc("L7", "alo", 75, 1, "apprendre", "Patterns — Comportement (1)",
     "Stratégie, État, Observateur : intention, schéma, et la différence entre Stratégie et État.")
bloc("L8", "alo", 75, 1, "apprendre", "Patterns — Comportement (2)",
     "Commande, Patron de méthode, Visiteur : intention, schéma, un exemple pour chacun.")
bloc("L9", "alo", 60, 1, "exercice", "Choisir le bon pattern",
     "« Choisir le bon design pattern » et « Confusions fréquentes entre design patterns ». Cache la colonne des patterns et retrouve-la à partir du besoin.")
bloc("L10", "alo", 75, 1, "exercice", "Refactoring",
     "« Code smell », « Refactoring », « Des code smells vers les patterns ». Puis le devoir 1 d'ALO, parties 5 et 6 sans corrigé : relève au moins trois problèmes en nommant le principe ou le smell.")
bloc("L11", "alo", 60, 2, "exercice", "Diagramme de séquence et code",
     "« Diagramme de séquence », puis le devoir 1 d'ALO, parties 3 et 4 sans corrigé.")
bloc("L12", "alo", 60, 2, "apprendre", "Architectures",
     "« Architecture logicielle », « Architecture en couches », « Client-serveur et pair à pair », « Monolithe et microservices », « Modèle MVC », « Injection de dépendances ».")
bloc("L13", "alo", 75, 1, "exercice", "Conception avec patterns",
     "Demande à Claude un énoncé de conception avec 4 ou 5 points d'attention. Pour chacun : le pattern, son nom écrit sur le schéma, une phrase de justification.")
bloc("L14", "alo", 60, 1, "revision", "Patterns de mémoire et pièges",
     "Redessine les 14 patterns de mémoire, puis relis « Pièges de l'examen d'ALO ».")
bloc("L15", "alo", 180, 1, "exercice", "Examen blanc d'ALO (3 h)",
     "examen3_sujet en entier, chronométré, sans document. Au QCM, ne réponds pas quand tu hésites.")
bloc("L16", "alo", 60, 1, "revision", "Correction de l'examen blanc d'ALO",
     "examen3_corrige partie par partie : note les points perdus et pourquoi.")

# ------------------------------------------------------------ Fondement du test
bloc("F1", "fdt", 30, 1, "apprendre", "L'examen et ses pièges",
     "« Réussir l'examen de FDT » (80 QCM, pas de points négatifs : réponds à tout) et « Pièges des QCM de FDT ».")
bloc("F2", "fdt", 90, 1, "apprendre", "Ch. 1 — Pourquoi tester",
     "« Objectifs du test », « Test et débogage », « Erreur, défaut, défaillance et cause racine », « Assurance qualité et contrôle qualité », « Les sept principes du test » (récite-les dans l'ordre).")
bloc("F3", "fdt", 60, 2, "apprendre", "Ch. 1 — Processus, testware et rôles",
     "« Activités et testware du processus de test », « Contexte du processus de test », « Traçabilité en test », « Rôles de management des tests et de testeur », « Compétences du testeur », « Approche équipe intégrée », « Indépendance du test ».")
bloc("F4", "fdt", 60, 2, "apprendre", "Ch. 2 — Le test dans le cycle de vie",
     "« Le test dans le cycle de vie du développement », « TDD, ATDD et BDD », « DevOps et test », « Approche shift left », « Rétrospectives et amélioration des processus ».")
bloc("F5", "fdt", 75, 1, "apprendre", "Ch. 2 — Niveaux et types de test",
     "« Niveaux de test », « Types de test », « Test de confirmation et test de régression », « Test de maintenance ».")
bloc("F6", "fdt", 60, 2, "apprendre", "Ch. 3 — Test statique et revues",
     "« Test statique », « Bénéfices du feedback précoce et fréquent », « Processus de revue », « Rôles dans une revue », « Types de revues », « Facteurs de réussite des revues ».")
bloc("F7", "fdt", 90, 1, "exercice", "Ch. 4 — Partitions et valeurs limites",
     "« Familles de techniques de test », « Partitions d'équivalence », « Analyse des valeurs limites ». Refais les calculs de couverture et de nombre minimal de tests.")
bloc("F8", "fdt", 75, 1, "exercice", "Ch. 4 — Tables de décision et transitions d'état",
     "« Test par tables de décision », « Test de transition d'état » : construis une table et un diagramme d'états, puis compte les cas de test.")
bloc("F9", "fdt", 60, 2, "apprendre", "Ch. 4 — Boîte blanche et expérience",
     "« Test et couverture des instructions », « Test et couverture des branches », « Valeur du test boîte blanche », « Estimation d'erreurs », « Test exploratoire », « Test basé sur des checklists ».")
bloc("F10", "fdt", 45, 2, "apprendre", "Ch. 4 — Approches collaboratives",
     "« User stories collaboratives et critères d'acceptation », « Développement piloté par les tests d'acceptation ».")
bloc("F11", "fdt", 75, 1, "exercice", "Ch. 5 — Planification et estimation",
     "« Plan de test », « Contribution du testeur à la planification agile », « Critères d'entrée et de sortie », « Techniques d'estimation des tests » (refais les calculs à trois points et par ratio), « Priorisation des cas de test », « Pyramide des tests », « Quadrants de test ».")
bloc("F12", "fdt", 60, 2, "apprendre", "Ch. 5 — Risques, pilotage et défauts",
     "« Risque en test », « Analyse et contrôle des risques produit », « Pilotage, contrôle et clôture des tests », « Métriques de test », « Rapports de test et communication », « Gestion de la configuration », « Gestion des défauts et rapport de défaut ».")
bloc("F13", "fdt", 30, 2, "apprendre", "Ch. 6 — Outils de test",
     "« Outils de test », « Bénéfices et risques de l'automatisation des tests ».")
bloc("F14", "fdt", 45, 2, "exercice", "Étude de cas ISTQB — Q1 à Q9",
     "Régulateur de vitesse (Etude_de_cas_ISTQB_Fondation_V4.0_Enoncé) : variables, calibrations, logique. Réponds dans Template_Reponse_Etude_de_cas.xlsx. Date de rendu à vérifier.")
bloc("F15", "fdt", 45, 2, "exercice", "Étude de cas ISTQB — Q10 à Q14",
     "Partitions d'équivalence et valeurs limites de VEHICLE_SPEED.")
bloc("F16", "fdt", 60, 2, "exercice", "Étude de cas ISTQB — Q15 à Q23",
     "Combinatoires et MC/DC, puis estimation du nombre de tests.")
bloc("F17", "fdt", 45, 2, "exercice", "Étude de cas ISTQB — Q24 à Q26",
     "Fiche de test (Template Fiche de Tests.xlsx) et exécution sur le simulateur EXPLEO_CC (Windows), puis compare avec Corrige_Reponse_Etude_de_cas.xlsx et Corrige_Fiche_de_Tests.xlsx.")
bloc("F18", "fdt", 45, 1, "exercice", "Questions d'entraînement Expleo",
     "« FDT - Testeur Certifié Niveau Fondation_V4.0_260923_Enoncés » : réponds sans regarder, puis vérifie avec les notes du chapitre.")
bloc("F19", "fdt", 180, 1, "exercice", "Examen blanc de FDT (3 h)",
     "Sujet_Examen_FDT_2025_2026 : 80 questions en 3 h, sans matériel. Réponds à tout.")
bloc("F20", "fdt", 60, 1, "revision", "Correction de l'examen blanc de FDT",
     "Correction_Examen_FDT_2025_2026 : classe tes erreurs par chapitre et relis les notes concernées.")

# ------------------------------------------------------------ Ingénierie des exigences
bloc("I1", "idex", 60, 2, "apprendre", "Ch. 1 — L'exigence et ses types",
     "Fiche de révision d'IDEX, section 1 : « Exigence », « Besoin, problème, produit d'activité et solution », « Types d'exigences », « Exigence fonctionnelle et non fonctionnelle », « ISO 25010 », « Exigence interne et externe », « Niveaux d'exigences et raffinement ».")
bloc("I2", "idex", 60, 1, "apprendre", "Ch. 1 — Attributs et qualité",
     "Section 2 : MoSCoW, criticité, valeur métier, statut, qualité, « INVEST » (S = Small et V = Valuable, pas SMART !), vérification et validation.")
bloc("I3", "idex", 60, 2, "apprendre", "Ch. 1 — Processus, cycle en V et Agile",
     "Sections 3 et 4 : processus, développement et gestion des exigences, rôles, normes ; cycle en V et Agile, Scrum, user story, critères d'acceptation, hiérarchie agile.")
bloc("I4", "idex", 60, 2, "exercice", "Ch. 1 — Exercices",
     "Cahier des exercices du chapitre 1 sans corrigé, puis la correction. En vrai / faux, écris toujours la correction d'une affirmation fausse.")
bloc("I5", "idex", 60, 1, "apprendre", "Ch. 2 — Parties prenantes et SMART",
     "Section 5 : partie prenante, client, contrat, vision, « SMART », identification des parties prenantes. Puis « Pièges de l'examen d'IDEX » : INVEST et SMART côte à côte.")
bloc("I6", "idex", 75, 2, "apprendre", "Ch. 2 — Élicitation et description",
     "Section 6 : les 10 techniques en 4 familles, choisir une technique, gabarits de phrases, modèles graphiques.")
bloc("I7", "idex", 60, 2, "exercice", "Ch. 2 — Exercices",
     "Cahier des exercices du chapitre 2 sans corrigé, puis la correction.")
bloc("I8", "idex", 75, 1, "apprendre", "Ch. 3 — Analyse des exigences",
     "Section 7 : les 5 étapes de l'analyse, estimation (analogie ou algorithme), priorisation, acceptation (quand, qui, pourquoi).")
bloc("I9", "idex", 60, 2, "apprendre", "Ch. 3 — Modèles et spécification",
     "« Modèles d'analyse » (exigences, solution, conceptuel), « Diagrammes UML », « SysML », maquettage, « Spécification des exigences », « Degrés de formalisation d'une spécification ».")
bloc("I10", "idex", 60, 2, "apprendre", "Ch. 3 — Les exigences en Agile",
     "Section 9 : Product Owner, équipe de développement, Scrum Master, backlog du produit, atelier d'exigences, facteurs de valeur métier.")
bloc("I11", "idex", 60, 1, "apprendre", "Méthode de l'étude de cas",
     "« Réussir une étude de cas d'exigences », « Rédiger un objectif SMART », « Rédiger un risque ». Relis ton devoir 1 et ses corrections.")
bloc("I12", "idex", 60, 1, "exercice", "YouBank — Objectifs métier",
     "À partir du document 01 (présentation), écris toi-même les objectifs métier SMART, puis compare avec le document 02.")
bloc("I13", "idex", 60, 1, "exercice", "YouBank — Parties prenantes et besoins",
     "Écris toi-même la liste des parties prenantes et des besoins métier, puis compare avec les documents 03 et 04.")
bloc("I14", "idex", 45, 1, "exercice", "YouBank — Risques produit et projet",
     "Écris 5 risques (probabilité × impact), puis compare avec le document 05.")
bloc("I15", "idex", 60, 2, "exercice", "YouBank — Processus et spécification",
     "Lis le processus BPMN (document 06), rédige 5 exigences avec un gabarit, puis compare avec la spécification (document 07).")
bloc("I16", "idex", 90, 1, "exercice", "Étude de cas chronométrée (1 h 30)",
     "Refais le devoir 1 (prélèvement à la source) en 1 h 30 sans ta copie : objectifs, risques, parties prenantes, exigences. Compare ensuite avec ta copie corrigée.")
bloc("I17", "idex", 45, 1, "revision", "Pièges et vrai / faux",
     "« Pièges de l'examen d'IDEX », puis 10 vrai / faux (appli ou Claude) : corrige toujours les affirmations fausses.")

# ------------------------------------------------------------ Anglais : pas d'examen, rendus en ligne et participation
for n in range(1, 6):
    bloc(f"N{n}", "en", 60, 2, "exercice", "Anglais — Rendus en ligne et participation",
         "Fais les rendus en ligne de la semaine et prépare ta participation. L'anglais n'est pas à l'examen : rien d'autre à réviser.")

# ------------------------------------------------------------ Les séances, jour par jour
JOURS = {
    "2026-12-14": ["DV1", "DV2", "DV3", "A1", "A2"],
    "2026-12-15": ["DV4", "DV5", "DV6", "L1", "L2"],
    "2026-12-16": ["DV7", "DV8", "DV9", "F1", "F2"],
    "2026-12-17": ["DV10", "DV11", "DV12", "I1", "I2"],
    "2026-12-18": ["DV13", "A3", "L3", "N1"],
    "2026-12-21": ["E1", "A4", "A5", "F3"],
    "2026-12-22": ["A6", "L4", "I3", "F4"],
    "2026-12-23": ["E2", "A7", "L5", "I4"],
    "2026-12-24": ["A8", "F5", "L6", "N2"],
    "2026-12-28": ["E3", "A9", "A10", "I5"],
    "2026-12-29": ["A11", "A12", "L7", "F6"],
    "2026-12-30": ["E4", "A13", "A14", "I6"],
    "2026-12-31": ["DM1", "L8", "F14", "N3"],
    "2027-01-04": ["DM2", "F7", "I7"],
    "2027-01-05": ["DM3", "G1", "F8", "L9", "E5"],
    "2027-01-06": ["E6", "G2", "I8", "L10"],
    "2027-01-07": ["G3", "F9", "F15", "I9", "I14"],
    "2027-01-08": ["E7", "G4", "L11", "F10", "N4"],
    "2027-01-11": ["G5", "G6", "F11", "I10"],
    "2027-01-12": ["A15", "L12", "I11"],
    "2027-01-13": ["A16", "L13", "F12", "F13", "I12"],
    "2027-01-14": ["L15", "F18", "I13"],
    "2027-01-15": ["F19", "L16", "N5"],
    "2027-01-18": ["F20", "E9", "I15", "L14"],
    "2027-01-19": ["E10", "I16", "F16", "F17", "I17", "E8"],
}

RATTRAPAGE = "Rattrape d'abord les blocs « En retard », les Essentiels en premier. S'il ne reste rien, révise la matière où tu te sens le plus faible."
MARGE_JOURS = {
    "2027-01-20": [("rep", 90, 1, "Rattrapage", RATTRAPAGE),
                   ("agc", 90, 2, "Révision d'AGC", "Refais un exercice raté à l'examen blanc, puis relis « Pièges de l'examen d'AGC ». En cas de doute, commence par la programmation linéaire."),
                   ("alo", 60, 2, "Révision d'ALO", "Redessine 5 patterns de mémoire et relis « Pièges de l'examen d'ALO ».")],
    "2027-01-21": [("rep", 90, 1, "Rattrapage", RATTRAPAGE),
                   ("fdt", 90, 2, "Révision de FDT", "Refais les questions ratées à l'examen blanc et relis « Pièges des QCM de FDT »."),
                   ("idex", 60, 2, "Révision d'IDEX", "« Pièges de l'examen d'IDEX » (INVEST contre SMART), puis une partie de l'étude de cas YouBank.")],
    "2027-01-22": [("rep", 60, 1, "Rattrapage", RATTRAPAGE),
                   ("ep", 60, 2, "Révision d'Évaluation de programmes", "« Pièges de l'examen d'Évaluation de programmes », puis un Master Theorem et un calcul de boucles sans notes."),
                   ("agc", 90, 2, "Révision d'AGC", "Un exercice de programmation dynamique et un simplexe complet, sans aide."),
                   ("en", 30, 2, "Anglais — Derniers rendus", "Vérifie qu'il ne manque aucun rendu en ligne.")],
    "2027-01-25": [("rep", 60, 1, "Rattrapage", RATTRAPAGE),
                   ("alo", 60, 2, "Révision d'ALO", "Refais la partie conception de l'examen blanc sans regarder ta copie."),
                   ("fdt", 60, 2, "Révision de FDT", "Relis le résumé de la fiche de FDT, puis 20 questions de l'examen blanc prises au hasard."),
                   ("idex", 60, 2, "Révision d'IDEX", "Relis le résumé de la fiche d'IDEX et fais 10 vrai / faux.")],
    "2027-01-26": [("rep", 60, 1, "Veille d'examen", "Relis seulement les résumés (« L'essentiel ») des cinq fiches et les notes de pièges. Prépare tes affaires et couche-toi tôt.")],
}

# ------------------------------------------------------------ Construction
days = []
d = START
while d < EXAM:
    if d.weekday() < 5 and d not in FERIES:
        days.append(d.isoformat())
    d += dt.timedelta(days=1)
expected = set(JOURS) | set(MARGE_JOURS)
assert set(days) == expected, sorted(set(days) ^ expected)

used = [k for keys in JOURS.values() for k in keys]
assert len(used) == len(set(used)), "bloc placé deux fois"
assert set(used) == set(B), sorted(set(B) ^ set(used))

plan = []
prev_learned = []
for key in days:
    if key in MARGE_JOURS:
        veille = key == days[-1]
        app = {"s": "rep", "m": 30 if veille else 60, "p": 2 if veille else 1, "k": "revision",
               "t": "Répétition espacée — appli Interro",
               "d": "Répétition légère, 30 minutes au plus." if veille else "Fais tes révisions du jour dans ton appli Interro."}
        tasks = [app] + [{"s": s, "m": m, "p": p, "k": "marge", "t": t, "d": dsc} for s, m, p, t, dsc in MARGE_JOURS[key]]
        for n, t in enumerate(tasks):
            t["id"] = f"v2-{key}-{n}"
        plan.append({"date": key, "marge": True, "tasks": tasks})
        prev_learned = []
        continue
    blocks = [dict(B[k]) for k in JOURS[key]]
    desc = "Fais tes révisions du jour dans ton appli Interro (répétition espacée)."
    if prev_learned:
        desc += " Ajoute-y ce que tu as vu hier : " + " · ".join(prev_learned) + "."
    tasks = [{"s": "rep", "m": 60, "p": 1, "k": "revision", "t": "Répétition espacée — appli Interro", "d": desc}] + blocks
    for n, t in enumerate(tasks):
        t["id"] = f"v2-{key}-{n}"
    plan.append({"date": key, "tasks": tasks})
    prev_learned = [b["t"] for b in blocks if b["s"] in EXAM_SUBJECTS and b["k"] == "apprendre"]

out = {"marge": MARGE.isoformat(), "generated": dt.date.today().isoformat(), "devoir": DEVOIR.isoformat(),
       "exam": EXAM.isoformat(), "days": plan}
json.dump(out, sys.stdout, ensure_ascii=False, separators=(",", ":"))

# Contrôles affichés sur la sortie d'erreur
for p in plan:
    tot = sum(t["m"] for t in p["tasks"])
    ess = sum(t["m"] for t in p["tasks"] if t["p"] == 1)
    print(f"{p['date']} {'marge' if p.get('marge') else '     '} total {tot:3d} min, essentiels {ess:3d}", file=sys.stderr)
subj = {}
for p in plan:
    for t in p["tasks"]:
        subj[t["s"]] = subj.get(t["s"], 0) + t["m"]
print({s: f"{m / 60:.1f} h" for s, m in subj.items()}, file=sys.stderr)
