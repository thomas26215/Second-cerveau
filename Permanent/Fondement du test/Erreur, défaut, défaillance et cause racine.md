---
type: concept
matiere: Fondement du test
theme: Fondamentaux
chapitre: 1
cours: "[[Fiche de révision - Fondement du test]]"
resume: "Une erreur humaine introduit un défaut dans un produit d'activités ; exécuté, le défaut peut provoquer une défaillance ; la cause racine est la raison fondamentale de l'erreur"
liens: ["[[Test et débogage]]", "[[Test statique]]"]
tags: [fdt, concept, hors-cours, revision, definition, piege-qcm]
---
- **Erreur** (méprise) : une action humaine qui produit un résultat incorrect (pression du temps, complexité, fatigue, manque de formation).
- **Défaut** (bogue) : l'imperfection introduite dans un **produit d'activités** (documentation, exigence, script de test, code source, artefact de build).
- **Défaillance** : l'écart du système par rapport au comportement attendu, **à l'exécution** d'un code qui contient un défaut. Un défaut n'entraîne pas toujours une défaillance (il faut que le code soit exécuté, dans certaines conditions).
- Une défaillance peut aussi venir de **conditions environnementales** (rayonnement, champ électromagnétique) qui provoquent des défauts dans le microprogramme.
- **Cause racine** : la **raison fondamentale** d'un problème (la situation qui a mené à l'erreur). On la trouve par une **analyse des causes racines**, en général après une défaillance ou un défaut ; la traiter évite d'autres défaillances ou défauts semblables.

**Chaîne** : erreur → défaut → (exécution) → défaillance.

**Piège** : le **test statique** (revue, analyse statique) trouve des **défauts**, jamais des défaillances ; le **test dynamique** provoque des **défaillances**.
