---
type: concept
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Boîte noire : à partir des spécifications, indépendante de l'implémentation ; boîte blanche : à partir de la structure, après conception ou codage ; basée sur l'expérience : à partir des connaissances du testeur, complémentaire"
liens: ["[[Partitions d'équivalence]]", "[[Analyse des valeurs limites]]", "[[Test et couverture des branches]]", "[[Estimation d'erreurs]]", "[[Test exploratoire]]"]
tags: [fdt, concept, hors-cours, revision, piege-qcm]
---
Les **techniques de test** aident à identifier les **conditions de test**, les **éléments de couverture** et les **données de test**.

| Famille | Base | Caractéristiques |
| --- | --- | --- |
| **Boîte noire** (basée sur les spécifications) | le **comportement spécifié**, sans référence à la structure interne | cas de test **indépendants de l'implémentation** (ils restent valables si le code change mais pas le comportement) ; ils détectent les **lacunes des exigences** et les écarts par rapport aux exigences |
| **Boîte blanche** (basée sur la structure) | la **structure interne** et le traitement (code, architecture, conception détaillée) | cas de test **dépendants de la conception** : ils ne peuvent être créés qu'**après** la conception ou l'implémentation ; la couverture est mesurée sur les éléments d'une structure choisie |
| **Basée sur l'expérience** | les **connaissances et l'expérience** du testeur (usage prévu, environnement, défauts probables et leur distribution) | efficacité très dépendante du testeur ; trouve des défauts manqués par les deux autres familles : **complémentaire** |

- Boîte noire : partitions d'équivalence, analyse des valeurs limites, tables de décision, transitions d'état.
- Boîte blanche : test des instructions, test des branches.
- Expérience : estimation d'erreurs, test exploratoire, test basé sur des checklists.
