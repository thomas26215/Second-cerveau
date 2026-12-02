"""Génère le planning de révision (JSON) jusqu'aux examens du 27 janvier 2027."""
import datetime as dt
import json
import sys

START = dt.date(2026, 11, 30)
MARGE = dt.date(2027, 1, 20)
EXAM = dt.date(2027, 1, 27)
DEVOIR = dt.date(2026, 12, 18)
FERIES = {dt.date(2026, 12, 25), dt.date(2027, 1, 1)}

days = []
d = START
while d < EXAM:
    if d.weekday() < 5 and d not in FERIES:
        days.append(d)
    d += dt.timedelta(days=1)

# ---------------------------------------------------------------- Évaluation de programmes
# (minutes, titre, consigne, kind)  kind : apprendre | devoir | exercice | revision
EP = {'2026-11-30': [(60, 'Fiche 3 — Définitions : P, NP, certificat', 'Ouvre « Vocabulaire de P et NP ». Pour chaque ligne, dis-la à voix haute avec tes mots, puis cache la colonne « En clair » et retrouve-la.', 'apprendre'), (60, 'Fiche 3 — Problèmes de graphes', '« Problèmes de graphes classiques » et « Graphe complémentaire ». Dessine un graphe à 5 sommets et trouve à la main une clique, un stable et une couverture.', 'apprendre')], '2026-12-01': [(60, "Fiche 3 — Méthode A : montrer qu'un problème est dans NP", "« Montrer qu'un problème est dans NP » puis le tableau des 4 certificats. Refais la colonne CLIQUE sans regarder.", 'apprendre'), (60, 'Devoir — Ex. 3 Q1 à Q3', 'Rédige seul : définition de P, de NP, puis Ensemble Stable ∈ NP avec les 5 étapes de la méthode A.', 'devoir')], '2026-12-02': [(60, 'Fiche 3 — Méthode B : réductions', '« Construire une réduction polynomiale », puis CLIQUE ≤p STABLE et STABLE ≤p COUVERTURE. Refais la 2e sans regarder.', 'apprendre'), (60, 'Devoir — Ex. 3 Q4 et Ex. 4 Q1', 'Rédige NP-complet (les deux conditions !) puis la réduction Stable ≤p Couverture par Sommets.', 'devoir')], '2026-12-03': [(60, 'Fiche 6 — Puissances, logs, hiérarchie', '« Règles de calcul sur les puissances et les logs » et « Hiérarchie des complexités ». Calcule log₂ 64, log₃ 81, 100¹⁰ en puissance de 10.', 'apprendre'), (60, 'Fiche 6 — Comparer deux ordres de grandeur', 'Méthode A + exemples 10¹⁰⁰ contre 100¹⁰ et n⁵ contre 2ⁿ. Refais-les sur une feuille.', 'apprendre')], '2026-12-04': [(60, 'Fiche 6 — Prouver ou réfuter f = O(g)', 'Méthode B + 3ⁿ ≠ O(2ⁿ), log 3ⁿ = O(log 2ⁿ), n³ ≠ O(n²). Refais les trois sans regarder.', 'apprendre'), (60, 'Fiche 6 — Processeur plus rapide et boucles', "« Gain d'un processeur plus rapide », « Sommes usuelles », « Triple boucle imbriquée ».", 'apprendre')], '2026-12-07': [(60, 'Devoir — Ex. 2 Q1', 'Compte les sous-ensembles (2ⁿ) et les arêtes testées (m) : écris f(n, m) puis le O.', 'devoir'), (60, 'Devoir — Ex. 2 Q2', 'Calcule f pour n = 10, 20, 40 et le temps à 10⁻⁶ s par action. Conclus sur « raisonnable ».', 'devoir')], '2026-12-08': [(45, "Comprendre l'Ensemble Dominant", 'Dessine 3 petits graphes et trouve à la main un ensemble dominant de taille minimale dans chacun.', 'apprendre'), (75, 'Devoir — Ex. 4 Q2 : chercher la réduction', 'Méthode B de la fiche 3 : à partir de (G, k) pour CS, quelle instance de ED construire ? Teste tes idées sur un petit graphe.', 'devoir')], '2026-12-09': [(60, 'Devoir — Ex. 4 Q2 : rédiger', "Rédige la construction, les deux sens de l'équivalence et le temps polynomial. Montre-la à Claude.", 'devoir'), (60, 'Chapitre 1 — Indécidable ou non traitable', "« Problème décidable et indécidable » et « Problème traitable et non traitable ». C'est ton point faible : fais la différence avec le puzzle des singes.", 'apprendre')], '2026-12-10': [(60, 'Devoir — Ex. 4 Q3', 'Décidabilité contre complexité, avec un exemple pris dans Graphopolis.', 'devoir'), (60, 'Chapitre 2 — La machine de Turing', "« Composants d'une machine de Turing », « Machine de Turing » (septuplet), « Fonction de transition ».", 'apprendre')], '2026-12-11': [(60, 'Chapitre 2 — Configurations et calcul', '« Configuration », « Étape de calcul », « Machine des mots de longueur paire » : déroule le calcul sur 1111.', 'apprendre'), (60, 'TD 1 — Machines de Turing', 'Refais le premier exercice du TD 1 sans regarder le corrigé, puis compare.', 'exercice')], '2026-12-14': [(60, 'Chapitre 2 — Langage reconnu et décidable', '« Langage reconnu », « Langage décidable », « Machine qui ajoute 1 à un nombre binaire ».', 'apprendre'), (60, 'Devoir — Ex. 1 Q1', "Explique avec tes mots pourquoi une machine de Turing peut décider l'ensemble stable (thèse de Church-Turing, algorithme qui s'arrête toujours).", 'devoir')], '2026-12-15': [(60, 'Devoir — Ex. 1 Q2 : les états', "Décris l'idée de la machine : quels états, quelles transitions, comment elle teste chaque arête.", 'devoir'), (60, "Devoir — Ex. 1 Q2 : nombre d'actions", "Estime le nombre d'actions élémentaires en fonction de n et m, puis rédige.", 'devoir')], '2026-12-16': [(60, 'Devoir — Partie II : 10 insertions', "Tableau dynamique : calcule le coût de chaque insertion jusqu'à la 10e (capacité paire ×2, impaire ×3).", 'devoir'), (60, 'Devoir — Partie II : coût total', "Coût total pour N insertions, puis complexité d'une insertion.", 'devoir')], '2026-12-17': [(90, 'Devoir — Relecture complète', 'Relis tout le devoir du début à la fin, mets en forme, vérifie chaque formule.', 'devoir'), (30, 'Devoir — Dernières questions', 'Liste ce qui te fait encore douter et vérifie-le avec Claude.', 'devoir')], '2026-12-18': [(30, 'Rendre le devoir', "Dépose le devoir. C'est le jour J.", 'devoir'), (30, 'Fiche 1 — Reprise', 'Log = compter les divisions ; exposant = log_b a, pas a ; M(0) = 0.', 'revision'), (45, 'Fiche 1 — Déroulage : Hanoï', '« Complexité des tours de Hanoï » : joue à 3 disques sur papier, puis déroule T(n) = 2T(n−1) + 1.', 'apprendre')], '2026-12-21': [(60, 'Fiche 1 — Fibonacci', "Dessine l'arbre des appels de F(5) (15 appels), puis écris la version itérative avec une boucle.", 'apprendre'), (45, 'TD 5 — Ex. 1 sans corrigé', 'Puissance1, 2, 3 : refais tout, puis compare au corrigé.', 'exercice')], '2026-12-22': [(60, 'TD 5 — Ex. 2 et 3 sans corrigé', 'Hanoï et Fibonacci, puis compare.', 'exercice'), (45, 'Fiche 4 — Définitions et frontière 2 / 3', '« Vocabulaire des problèmes NP-complets classiques » et « Frontière entre 2 et 3 ».', 'apprendre')], '2026-12-23': [(45, 'Fiche 4 — Pseudo-polynomial et stratégies', '« Complexité pseudo-polynomiale » et « Quatre stratégies face à un problème NP-difficile ».', 'apprendre'), (60, 'Fiche 4 — Énumérer, évaluer SAT', 'TSP à 4 villes, sac à dos à 4 objets, évaluer une formule 3-SAT : refais les trois.', 'apprendre')], '2026-12-24': [(45, 'Fiche 4 — Méthodes C, D et pièges', 'TSP et sac à dos dans NP, plus proche voisin, pièges.', 'apprendre'), (60, 'TD 8 — Ex. 1 et 2 sans corrigé', 'SAT et ses variantes, voyageur de commerce.', 'exercice')], '2026-12-28': [(60, 'Fiche 2 — R, RE et co-RE', '« Vocabulaire de la décidabilité » avec un exemple concret par ligne (comme « chat ⇒ animal »).', 'apprendre'), (45, 'Fiche 2 — Classer les langages', '« Relations entre R, RE et co-RE » et le tableau de classement des langages.', 'apprendre')], '2026-12-29': [(60, 'Fiche 2 — Diagonalisation', "« Le langage diagonal n'est pas RE » : refais les 5 étapes sans regarder.", 'apprendre'), (45, 'Chapitre 3 — Langage diagonal', "« Codage des machines de Turing », « Langage diagonal », « Preuve de l'indécidabilité du langage diagonal ».", 'apprendre')], '2026-12-30': [(60, 'Fiche 2 — Réductions ≤m', "« Réduction de l'acceptation à l'arrêt » : les deux sens.", 'apprendre'), (45, 'Fiche 5 — Contraposée', '« Contraposée dans une réduction », « Règles de logique usuelles ».', 'apprendre')], '2026-12-31': [(60, 'Fiche 2 — Théorème de Rice', '« Appliquer le théorème de Rice » + les 3 exemples (vide, fini, 101 états).', 'apprendre'), (45, 'Fiche 2 — Classer un langage', "Méthode D + « Classe du complémentaire de l'arrêt ».", 'apprendre')], '2027-01-04': [(60, 'Fiche 2 — Pièges + TD 6 Ex. 1', 'Pièges de la décidabilité, puis TD 6 Ex. 1 sans corrigé.', 'exercice'), (45, 'TD 6 — Ex. 2 sans corrigé', 'Réductions many-one.', 'exercice')], '2027-01-05': [(60, 'TD 6 — Ex. 3 et 4 sans corrigé', 'Rice et classification RE / co-RE.', 'exercice'), (45, 'Fiche 3 — Révision', "Relis « L'essentiel », les méthodes A-B-C et les pièges.", 'revision')], '2027-01-06': [(60, 'TD 7 — Ex. 1 et 2 sans corrigé', 'P ou NP, réductions polynomiales.', 'exercice'), (45, 'TD 7 — Ex. 3 et 4 sans corrigé', 'NP-complétude, ensemble stable.', 'exercice')], '2027-01-07': [(60, 'TD 4 — Ex. 1 à 3 sans corrigé', 'Ordres de grandeur, comparaisons, processeur.', 'exercice'), (45, 'TD 4 — Ex. 4 à 7 sans corrigé', "Choix d'algorithme, boucles imbriquées.", 'exercice')], '2027-01-08': [(60, 'TD 8 — Ex. 3 à 5 sans corrigé', 'Sac à dos, coloration, stratégies.', 'exercice'), (45, 'Fiche 5 — Logique et dénombrement', 'Tables de vérité, formules de dénombrement, pièges.', 'revision')], '2027-01-11': [(60, 'Chapitre 1 — Quiz + points faibles', '« Quiz du chapitre 1 » ; insiste sur instance, problème de décision, algorithme (mécanique !).', 'revision'), (45, 'Chapitre 2 — Quiz', '« Quiz du chapitre 2 ».', 'revision')], '2027-01-12': [(60, 'Chapitre 3 — Quiz et exercices', '« Quiz du chapitre 3 » puis « Exercices du chapitre 3 ».', 'revision'), (45, 'Chapitres 4 et 5 — Quiz', '« Quiz du chapitre 4 », puis relis le chapitre 5.', 'revision')], '2027-01-13': [(60, 'Chapitres 4 et 5 — Exercices', '« Exercices du chapitre 4 » et « Exercices du chapitre 5 ».', 'exercice'), (45, 'TD 1 à 3 — Machines de Turing', 'Un exercice de chaque TD, sans corrigé.', 'exercice')], '2027-01-14': [(45, 'Pièges — Fiches 1 à 6', 'Tous les « Pièges classiques » : cache, récite, vérifie.', 'revision'), (60, 'Devoir refait — Ex. 2 à 4', 'Sans notes, en temps limité.', 'exercice')], '2027-01-15': [(120, 'Examen blanc (2 h)', 'Sujet du devoir, chronométré, sans document, comme le jour J.', 'exercice')], '2027-01-18': [(60, "Correction de l'examen blanc", 'Avec Claude, question par question.', 'revision'), (45, 'Points faibles', "Reprends ce qui a raté à l'examen blanc.", 'revision')], '2027-01-19': [(60, "Les méthodes et « L'essentiel »", 'Récite toutes les méthodes en 5 étapes et le résumé de chaque fiche.', 'revision'), (45, 'Interro avec Claude', 'Questions une par une sur tout le programme.', 'revision')]}

# ---------------------------------------------------------------- Ingénierie des exigences
IDEX = [
("Ch. 1 — Fondamentaux", "Besoin, problème et solution ; risque de la non-qualité ; définition IEEE 610 d'une exigence.", "apprendre"),
("Ch. 1 — Classer les exigences", "Types d'exigences, interne / externe, niveaux et raffinement, niveau d'abstraction.", "apprendre"),
("Ch. 1 — Attributs", "MoSCoW, criticité, valeur métier, statut.", "apprendre"),
("Ch. 1 — Qualité : INVEST", "Qualité des exigences, INVEST. Attention : S = Small (pas Spécifique), V = Valuable.", "apprendre"),
("Ch. 1 — Ensemble, V&V, normes", "Qualité d'un ensemble d'exigences, vérification et validation, normes et standards.", "apprendre"),
("Ch. 1 — Analyse métier et processus", "Analyse métier, processus connexes, processus générique d'ingénierie des exigences.", "apprendre"),
("Ch. 1 — Développement et gestion", "Facteurs de variation, facteurs nuisibles, développement contre gestion des exigences, rôles.", "apprendre"),
("Ch. 1 — Cycle en V, Agile, Scrum", "Cycle en V et Agile, Scrum, ingénierie des exigences en Agile.", "apprendre"),
("Ch. 1 — User stories", "User story, critères d'acceptation, hiérarchie agile, bonnes pratiques, facteurs de réussite.", "apprendre"),
("Ch. 1 — Risques", "Risque projet et risque produit, rédiger un risque (probabilité × impact).", "apprendre"),
("Ch. 1 — Exercice corrigé + Fiche 1", "Refais l'exercice corrigé du chapitre 1, puis la Fiche 1 sans regarder.", "exercice"),
("Ch. 2 — Développement et élicitation", "Étapes du développement des exigences, élicitation.", "apprendre"),
("Ch. 2 — Parties prenantes", "Partie prenante, client, contrat, vision du projet.", "apprendre"),
("Ch. 2 — Identifier les parties prenantes", "Procédure, les 14 questions, acteurs autour de l'ingénieur, mindmap YouBank.", "apprendre"),
("Ch. 2 — SMART", "SMART et « Rédiger un objectif SMART ». Compare avec INVEST : écris les deux acronymes côte à côte.", "apprendre"),
("Ch. 2 — Techniques d'élicitation", "Demander, réunir, s'immerger, s'appuyer sur l'existant.", "apprendre"),
("Ch. 2 — Choisir une technique", "Quelle technique pour quelle situation ; fais-toi 3 cas pratiques.", "apprendre"),
("Ch. 2 — Fonctionnel et ISO 25010", "Exigences fonctionnelles / non fonctionnelles, les 8 caractéristiques ISO 25010.", "apprendre"),
("Ch. 2 — Décrire les exigences", "Les 4 approches, gabarits de phrases, modèles graphiques.", "apprendre"),
("Ch. 2 — Synthèse et questions", "Questions de révision du chapitre 2, sans regarder les réponses.", "exercice"),
("Méthode — Réussir une étude de cas", "« Réussir une étude de cas d'exigences » : apprends l'ordre objectifs → risques → parties prenantes → exigences.", "apprendre"),
("YouBank 02 — Objectifs métier", "Fais l'étude de cas 02 seul, objectifs SMART.", "exercice"),
("YouBank 03 — Parties prenantes", "Fais l'étude de cas 03 seul.", "exercice"),
("YouBank 04 — Besoins métier", "Fais l'étude de cas 04 seul.", "exercice"),
("YouBank 05 — Risques produit / projet", "Fais l'étude de cas 05 seul.", "exercice"),
("YouBank 06 — Processus en BPMN", "Fais l'étude de cas 06 seul.", "exercice"),
("YouBank 07 — Spécifications", "Fais l'étude de cas 07 seul, avec les gabarits de phrases.", "exercice"),
("Devoir 1 — Relecture des corrections", "Relis ton devoir 1 (prélèvement à la source) et ses corrections.", "revision"),
("Points faibles — INVEST contre SMART", "Interro éclair : S et V d'INVEST, S d'SMART. 10 questions.", "revision"),
("Points faibles — Vrai / faux", "Vrai / faux sur le chapitre 1 : écris TOUJOURS la correction d'une affirmation fausse.", "revision"),
("Révision — Concept et attributs", "Interro (app Interro) sur concept d'exigence et attributs.", "revision"),
("Révision — Élicitation et description", "Interro sur le chapitre 2, parties 4 à 6.", "revision"),
("Étude de cas complète chronométrée", "Une étude de cas YouBank de bout en bout, en temps limité.", "exercice"),
("Correction de l'étude de cas", "Avec Claude, partie par partie.", "revision"),
("Révision — Pièges QCM", "Notes taguées piege-qcm de la matière.", "revision"),
]

# ---------------------------------------------------------------- Algorithmes sur les graphes et combinatoire
AGC = [
("Graphes — Vocabulaire", "Sommets, arêtes, arcs, degré, orienté / non orienté (ton cours AGC, chapitre I).", "apprendre"),
("Graphes — Complémentaire et inverse", "Refais le Devoir 1, Ex. 1 Q1 et Q3 sans regarder ta copie.", "exercice"),
("Graphes — Composantes connexes", "Devoir 1, Ex. 1 Q2 et Q4 sans regarder.", "exercice"),
("Graphes — Fortement connexes", "Devoir 1, Ex. 1 Q5 : cherche les circuits.", "exercice"),
("Graphes — Coloration et biparti", "Devoir 1, Ex. 2 ; « Graphe 2-coloriable ».", "exercice"),
("Graphes — Parcours BFS et DFS", "Déroule un BFS et un DFS à la main sur un graphe de 6 sommets.", "apprendre"),
("Prog. linéaire — Les bases", "Variables, contraintes, fonction objectif (ExosProgLin, chapitre II).", "apprendre"),
("Prog. linéaire — Ex. 1 yaourts : modéliser", "Écris le programme linéaire des yaourts.", "exercice"),
("Prog. linéaire — Formes canonique et standard", "Max et ≤ pour la canonique ; variables d'écart pour la standard.", "apprendre"),
("Prog. linéaire — Ex. 1 : les deux formes", "Mets le programme des yaourts sous les deux formes.", "exercice"),
("Prog. linéaire — Résolution graphique", "Tracer les contraintes, le polygone, faire glisser la droite objectif.", "apprendre"),
("Prog. linéaire — Ex. 2 sites internet", "Résolution graphique.", "exercice"),
("Prog. linéaire — Ex. 5 minimisation", "Résolution graphique d'une minimisation.", "exercice"),
("Prog. linéaire — Ex. 3 réécriture", "Réécrire un programme (égalités, variables ≤ 0).", "exercice"),
("Simplexe — Principe", "Variables de base et hors base, N, B, A, b, c, v.", "apprendre"),
("Simplexe — Premier pivot", "Déroule le simplexe sur l'Ex. 1.", "exercice"),
("Simplexe — Jusqu'à l'optimum", "Termine l'Ex. 1 au simplexe.", "exercice"),
("Ex. 4 aliment pour bétail", "Refais-le seul : réduire à 2 variables, résoudre graphiquement (29,4 par tonne).", "exercice"),
("Ex. 4 au simplexe", "Question 4.3.", "exercice"),
("Ex. 2 au simplexe", "Sites internet au simplexe.", "exercice"),
("Révision — Graphes", "Refais le Devoir 1 en entier, sans ta copie.", "revision"),
("Révision — Modélisation", "Modélise un problème nouveau (demande-le à Claude).", "revision"),
("Révision — Formes et graphique", "Un exercice de chaque type.", "revision"),
("Révision — Simplexe", "Un simplexe complet sans aide.", "revision"),
]
AGC_FILL = [("Révision AGC — Exercice au choix", "Refais un exercice où tu as hésité (graphes ou programmation linéaire).", "revision")]

# ---------------------------------------------------------------- Anglais
EN = [
("Grammaire — Présent simple", "Note « Présent simple » + 10 phrases à écrire.", "apprendre"),
("Vocabulaire — La famille", "Note « Vocabulaire anglais - la famille » : cache la traduction, récite.", "apprendre"),
("Grammaire — To be", "Note « Verbe to be » + 10 phrases.", "apprendre"),
("Vocabulaire — L'école", "Note « Vocabulaire anglais - l'école ».", "apprendre"),
("Grammaire — a, an, the", "Note « Articles a, an, the » + exercices.", "apprendre"),
("Vocabulaire — La routine", "Note « Vocabulaire anglais - la routine ».", "apprendre"),
("Expression — Vie perso / vie pro", "Relis ton exercice « Equilibre vie personnelle - professionnelle » et réécris un paragraphe.", "exercice"),
("Expressions utiles", "Saluer, se présenter : dis-les à voix haute.", "apprendre"),
]

def pick(seq, i, fill=None):
    if i < len(seq):
        return seq[i]
    if fill:
        return fill[0]
    return seq[len(seq) - 8 + (i - len(seq)) % 8] if len(seq) >= 8 else seq[i % len(seq)]


ESSENTIEL = ("Fiche 3", "Fiche 6", "Examen blanc", "Correction de l'examen", "Indécidable", "Points faibles", "INVEST", "SMART",
             "YouBank", "étude de cas", "Étude de cas", "Chapitre 2 —", "Rattrapage", "Veille", "Pièges —", "Les méthodes", "Simplexe", "Formes canonique")
def priority(task):
    t = task["t"]
    if task["s"] == "rep" or task["k"] == "devoir" or any(w in t for w in ESSENTIEL):
        return 1
    if task["s"] == "en" or t.startswith("Révision libre") or t.startswith("Révision AGC"):
        return 3
    return 2

plan = []
learned = {}  # date index -> list of titles learned that day
for idx, day in enumerate(days):
    key = day.isoformat()
    tasks = []
    # Reprise espacée : J-1, J-3, J-7 jours de travail
    rev = []
    for back in (1, 3, 7):
        j = idx - back
        if j >= 0:
            rev += learned.get(j, [])
    if rev:
        tasks.append({"s": "rep", "m": 15, "t": "Reprise espacée",
                      "d": "Sans regarder, explique en 1 phrase chacun : " + " · ".join(rev[:6]) + ". Vérifie ensuite dans tes notes.",
                      "k": "revision"})
    before = day <= DEVOIR
    if day >= MARGE:
        marge = [{"s": "rep", "m": 120, "t": "Marge — Rattrapage", "d": "Rattrape d'abord tout ce qui est « En retard », du plus ancien au plus récent. S'il ne reste rien, passe aux révisions libres.", "k": "marge"}]
        for s_, name in (("ep", "Évaluation de programmes"), ("idex", "Ingénierie des exigences"), ("agc", "Graphes et combinatoire")):
            marge.append({"s": s_, "m": 45, "t": "Révision libre — " + name, "d": "Les notes taguées piege-qcm et tes points faibles de la matière.", "k": "marge"})
        marge.append({"s": "en", "m": 30, "t": "Révision libre — Anglais", "d": "Vocabulaire et grammaire de ton choix.", "k": "marge"})
        if day == days[-1]:
            marge = [{"s": "rep", "m": 60, "t": "Veille d'examen", "d": "Relis seulement les résumés et les pièges. Prépare tes affaires, couche-toi tôt.", "k": "marge"}]
        for n, task in enumerate(marge):
            task["id"] = f"{day.isoformat()}-{n}"
            task["p"] = priority(task)
        plan.append({"date": day.isoformat(), "marge": True, "tasks": marge})
        learned[idx] = []
        continue
    for m, t, dsc, k in EP.get(key, []):
        tasks.append({"s": "ep", "m": m, "t": t, "d": dsc, "k": k})
    t, dsc, k = IDEX[idx] if idx < len(IDEX) else IDEX[-1]
    tasks.append({"s": "idex", "m": 60 if before else 75, "t": t, "d": dsc, "k": k})
    t, dsc, k = AGC[idx] if idx < len(AGC) else AGC_FILL[0]
    tasks.append({"s": "agc", "m": 60 if before else 75, "t": t, "d": dsc, "k": k})
    t, dsc, k = EN[idx % len(EN)]
    tasks.append({"s": "en", "m": 30, "t": t, "d": dsc, "k": k})
    for n, task in enumerate(tasks):
        task["id"] = f"{key}-{n}"
        task["p"] = priority(task)
    learned[idx] = [x["t"] for x in tasks if x["k"] == "apprendre" and x["s"] in ("ep", "idex", "agc")]
    plan.append({"date": key, "tasks": tasks})

out = {"marge": MARGE.isoformat(), "generated": dt.date.today().isoformat(), "devoir": DEVOIR.isoformat(), "exam": EXAM.isoformat(), "days": plan}
json.dump(out, sys.stdout, ensure_ascii=False, separators=(",", ":"))
tot = [sum(t["m"] for t in p["tasks"]) for p in plan]
print(f"\n{len(plan)} jours, min {min(tot)} max {max(tot)} moy {sum(tot)/len(tot):.0f} min", file=sys.stderr)
print("IDEX", len(IDEX), "AGC", len(AGC), file=sys.stderr)
