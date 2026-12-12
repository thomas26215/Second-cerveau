---
type: methode
matiere: Fondement du test
theme: Techniques de test
chapitre: 4
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Conditions et actions en lignes, une règle par colonne (combinaison unique de conditions) ; T, F, – (sans importance), N/A ; couverture = colonnes faisables exercées / colonnes faisables ; nombre de règles exponentiel"
liens: ["[[Partitions d'équivalence]]", "[[Familles de techniques de test]]"]
tags: [fdt, methode, hors-cours, revision, piege-qcm]
---
Le **test par tables de décision** teste des exigences où des **combinaisons de conditions** produisent des **résultats différents** : idéal pour les **règles de gestion** complexes.

- Les **conditions** et les **actions** sont en **lignes** ; chaque **colonne** est une **règle de décision** : une combinaison unique de conditions et ses actions.
- **Table à entrées limitées** : conditions et actions booléennes ; **à entrées étendues** : plusieurs valeurs possibles (plages, partitions).
- Notation des conditions : **T** (vraie), **F** (fausse), **–** (sans importance pour le résultat), **N/A** (infaisable). Actions : **X** (l'action a lieu), vide (elle n'a pas lieu).
- Une table complète a une colonne par combinaison ; on la **simplifie** en supprimant les combinaisons infaisables et on la **minimise** en fusionnant les colonnes où une condition n'influence pas le résultat.

**Couverture** : les éléments de couverture sont les **colonnes à combinaisons faisables**.

$$\text{couverture} = \frac{\text{colonnes exercées}}{\text{colonnes faisables}}$$

**Force** : une approche systématique qui fait apparaître des combinaisons oubliées et des **lacunes ou contradictions** dans les exigences. **Faiblesse** : le nombre de règles croît **exponentiellement** avec le nombre de conditions (n conditions booléennes : $2^n$ règles) ; on minimise la table ou on choisit les règles selon les risques.

**Exemple** : table de 5 colonnes ; TC1 et TC2 couvrent la règle 4, TC3 et TC4 la règle 2, TC5 la règle 5 → 3 colonnes sur 5 = **60 %**.

**Piège** : la table de décision est une technique **boîte noire** (fondée sur la spécification de la logique métier), alors que le test des branches est **boîte blanche** (fondé sur le flot de contrôle du code).
