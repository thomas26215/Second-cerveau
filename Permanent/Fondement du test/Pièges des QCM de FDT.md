---
type: concept
matiere: Fondement du test
theme: Examen
chapitre: 
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Défaut contre défaillance, prouver ou garantir, confirmation contre régression, revue dirigée par l'auteur, données de test à l'implémentation, Q1 à Q4, entrée contre sortie, MTTF, poids 4 sur la valeur la plus probable"
liens: ["[[Réussir l'examen de FDT]]", "[[Les sept principes du test]]", "[[Types de revues]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
- **Défaut ou défaillance** : le test statique et les revues trouvent des **défauts** ; seul le test dynamique provoque des **défaillances**.
- **« Prouver », « garantir », « tous », « toujours »** : presque toujours faux (principes 1, 2 et 7).
- **Confirmation ou régression** : rejouer un test **échoué** après correction = confirmation ; rejouer un test **réussi** après un changement = régression.
- **Activités** : conditions de test → analyse ; cas de test et éléments de couverture → conception ; **données de test**, procédures, suites, environnement → **implémentation** ; rapport de défaut → exécution ; estimation → planification.
- **Revues** : dirigée par l'**auteur** → relecture technique ; **modérateur formé**, métriques, maximum d'anomalies → inspection ; consensus technique → revue technique ; présence d'un scribe → pas informelle.
- **Rôles de revue** : le **manager** décide quoi revoir et donne les ressources ; le **responsable de la revue** organise ; le **modérateur** anime ; le **scribe** consigne.
- **Couvertures** : branches ⊃ instructions ; transitions valides ⊃ tous les états ; toutes les transitions ⊃ transitions valides ; on compte les éléments **couverts**, jamais au-delà de 100 %.
- **Valeurs limites** : 2 valeurs = la borne et son voisin de l'autre partition ; 3 valeurs = la borne et ses deux voisins.
- **Quadrants** : Q1 composants (technologie, soutien) ; Q2 fonctionnels (métier, soutien) ; Q3 utilisabilité, exploratoire, UAT (métier, critique) ; Q4 non fonctionnels, fiabilité, smoke tests (technologie, critique).
- **Critères** : environnement prêt, ressources, exigences testables → **entrée** ; couverture, densité de défauts, régression automatisée → **sortie**.
- **Métriques** : MTTF → qualité du produit ; densité de défauts → défauts.
- **Trois points** : $E = (a + 4m + b)/6$, le 4 sur la valeur **la plus probable**.
- **Risques** : réponse « assurance » → transfert ; « on ne peut rien y faire » → acceptation ; tests ciblés → atténuation.
- **Table de décision** : boîte noire ; **branches** : boîte blanche.
- **Test exploratoire** : utile quand les spécifications manquent ou que le temps presse ; pas de cas écrits à l'avance.
- **Approche équipe intégrée** : tout le monde est responsable de la qualité, mais chacun ne tient pas n'importe quel rôle.
- **Shift left** : revues précoces, TDD, non fonctionnel tôt, CI ; écrire des scripts avant la gestion de configuration n'en fait pas partie.
