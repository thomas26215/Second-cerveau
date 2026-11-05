---
type: concept
matiere: Ingénierie des exigences
theme: Concept d'exigence
chapitre: 2
cours: "[[Chapitre 2 - Élicitation des exigences]]"
resume: Ce que fait / comment il le fait
liens: ["[[ISO 25010]]", "[[Types d'exigences]]"]
tags: [idex, concept]
---
|  | Fonctionnelle | Non fonctionnelle |
| --- | --- | --- |
| Question | **Ce que FAIT** le système | **COMMENT** le système fonctionne |
| Contenu | Fonctions **perçues par l'utilisateur** ; **déclencheurs** des processus (action utilisateur, entrée / sortie de données) | **Attributs qualité** du système ou de ses composants ; peuvent **limiter** la solution |
| Difficulté | Plutôt facile à décrire et tester | Souvent **vagues**, donc **difficiles à tester** : suivi particulier à toutes les étapes |
| Exemple YouBank (cours) | Le système doit calculer les mensualités du prêt | Le temps de réponse de pré-acceptation est inférieur à 2 minutes |
| Exemple TGVMAX | L'abonné peut réserver un trajet à 0 € | La liste des trains s'affiche en moins de 2 secondes |

**Pour résumer :** les fonctionnelles fournissent les **fonctions**, les non fonctionnelles déterminent la **facilité et l'efficacité** de leur utilisation.

**Test rapide :** si on peut ajouter « … en moins de / de façon sûre / sur tel OS » à la phrase, c'est probablement une non fonctionnelle.
