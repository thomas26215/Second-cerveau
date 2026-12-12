---
type: concept
matiere: Fondement du test
theme: Cycle de vie
chapitre: 2
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Le cycle de vie influence le test ; bonnes pratiques pour tous les cycles : une activité de test par activité de développement, objectifs propres à chaque niveau, analyse et conception tôt, revue des ébauches dès qu'elles existent"
liens: ["[[Approche shift left]]", "[[Niveaux de test]]", "[[TDD, ATDD et BDD]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Le **cycle de vie du développement logiciel** (SDLC) choisi influence : la **portée et le calendrier** des activités de test (niveaux, types), le niveau de détail de la documentation, le choix des techniques et de l'approche, l'étendue de l'**automatisation**, et le rôle du testeur.

- **Séquentiel** (cycle en V) : au début, les testeurs participent aux **revues** des exigences, à l'analyse et à la conception des tests ; le code exécutable n'arrive que plus tard, donc le **test dynamique** aussi.
- **Itératif et incrémental** : chaque itération livre un prototype ou un incrément ; le test **statique et dynamique** se fait à **chaque itération, à tous les niveaux**. Les livraisons fréquentes exigent un retour rapide et un **test de régression** important.
- **Agile** : le changement est attendu ; documentation légère, **automatisation importante** ; le test manuel s'appuie souvent sur des techniques basées sur l'expérience.

**Bonnes pratiques valables pour tous les cycles**
1. à **chaque activité de développement** correspond une **activité de test**, pour que toutes soient soumises au contrôle qualité ;
2. chaque **niveau de test** a des **objectifs spécifiques et différents**, pour un test complet sans redondance ;
3. l'**analyse et la conception** des tests d'un niveau commencent **pendant la phase de développement correspondante** (test précoce) ;
4. les testeurs **relisent les produits d'activités dès que des ébauches existent** (*shift left*), sans attendre leur publication.

**Piège** : la règle « à chaque activité de développement, une activité de test » vaut pour les modèles **séquentiels, itératifs et incrémentaux**, pas pour un seul type.
