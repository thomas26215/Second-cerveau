---
type: concept
matiere: Ingénierie des exigences
theme: Analyse des exigences
chapitre: 3
cours: "[[Chapitre 3 - Développement des exigences]]"
resume: "Lien entre exigences et gestion de projet ; coût selon le type de projet, la maturité, la technologie, la complexité, l'équipe… ; par analogie (planning poker, Delphi) ou par algorithme (points de fonction, points de cas d'utilisation)"
liens: ["[[Analyse des exigences]]", "[[Priorisation des exigences]]"]
tags: [idex, concept]
---
L'**estimation de la charge** fait le **lien entre l'ingénierie des exigences et la gestion de projet**. Les premières estimations portent sur les exigences de **haut niveau** et servent à estimer le **coût du projet**. Lors du raffinement ou de l'évolution des exigences, ces estimations initiales servent à **contrôler** le projet et à estimer la charge et le coût des changements.

Les aspects les plus sujets à estimation sont **les coûts, le temps et les exigences**.

**Le coût du projet dépend** : du type de projet ; de la maturité des processus ; des approches de conception et de test, des méthodes et des outils ; de la technologie ; de la complexité de la solution ; des objectifs de qualité ; des qualifications de l'équipe ; de sa répartition ; de l'expérience.

Plus le projet est avancé et mature, plus l'estimation est **précise**.

🎯 **Deux approches**
- **Par analogie** (fondée sur l'expérience) : comparer avec des projets antérieurs (nombre et complexité des exigences, stabilité métier, périmètre de la solution, technologie, compétences et expérience du personnel). Exemples :
  - le **planning poker** (projet agile avec Scrum) ;
  - la **méthode Delphi** : un groupe d'experts répond de façon **itérative** ; après chaque tour, une **synthèse anonyme** de leurs estimations et arguments est faite, et ils revoient leurs réponses jusqu'au **consensus**.
- **Par procédure algorithmique** : la charge est calculée à partir de **paramètres** qui décrivent le produit (volume, durée) ou les conditions aux limites (efficacité). Exemples :
  - l'**analyse des points de fonction** : un point de fonction mesure la **quantité de fonctionnalités métier** fournies à un utilisateur ; on compte ceux de la solution envisagée, et le coût d'un point vient des projets antérieurs ; les fonctions sont classées sur **trois niveaux de complexité** ;
  - l'**analyse des points de cas d'utilisation** : même principe, à partir du nombre et de la complexité des **cas d'utilisation** et des **acteurs**.
