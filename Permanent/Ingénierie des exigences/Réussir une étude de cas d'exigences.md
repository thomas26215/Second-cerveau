---
type: methode
matiere: Ingénierie des exigences
theme: Méthode
cours: "[[Devoir 1 - Prélèvement à la source]]"
resume: Objectifs, risques, parties prenantes, exigences, avec Fraglings en exemple
liens: ["[[Rédiger un objectif SMART]]", "[[Rédiger un risque]]", "[[Identification des parties prenantes]]", "[[Gabarits de phrases d'exigence]]", "[[Attributs d'une exigence]]", "[[Types d'exigences]]", "[[Exigence interne et externe]]", "[[ISO 25010]]"]
tags: [idex, methode, hors-cours, revision]
---
# Réussir une étude de cas d'exigences

> [!summary] L'essentiel en 1 minute
> 1. **Objectifs métier** : ce que l'organisation veut gagner, avec un chiffre et une date (SMART).
> 2. **Risques** : ce qui peut mal tourner, projet ou produit, avec un niveau $= \text{probabilité} \times \text{impact}$.
> 3. **Parties prenantes** : une mindmap, côté interne et côté externe, avec le rôle de chacun.
> 4. **Exigences** : ce que le système doit faire (fonctionnelles) et comment (non fonctionnelles), avec leurs attributs et leur source.
> 5. **Tout se relie** : chaque exigence sert un objectif ou répond à un risque.

**Avant de commencer :** relever dans le sujet le nombre d'éléments demandés et les colonnes imposées, puis les respecter à la lettre.

**Fil rouge :** Fraglings, jeu de combat en arène, passe d'un jeu entre amis à un jeu publié sur ordinateur et sur téléphone. Le jeu en ligne fonctionne par salons : l'hôte crée un salon et ses amis le rejoignent avec un code de 5 signes. *Le scénario de publication et les chiffres sont inventés pour l'exemple.*

## 1. Objectifs métier

**Question à se poser :** pour obtenir quoi ? L'objectif est un **résultat ou un gain**, jamais une fonctionnalité.

**Modèle :**

> À partir de / D'ici [date], [qui ou quoi + combien] [résultat].

| Mauvais | Pourquoi | Bon |
| --- | --- | --- |
| Ajouter le jeu en ligne | C'est une fonctionnalité | D'ici fin 2027, 5 000 parties en ligne sont jouées chaque mois |
| Avoir plus de joueurs | Ni chiffre ni date | D'ici fin 2027, le jeu atteint 10 000 téléchargements |
| Avoir 1 million de joueurs en un mois | Ni atteignable ni réaliste | 30 % des joueurs d'un mois rejouent le mois suivant, d'ici fin 2027 |

**Vérifier avec SMART** (exemple : 10 000 téléchargements) :

| Lettre | Question | Réponse |
| --- | --- | --- |
| **S**pécifique | Quoi, précisément ? | Les téléchargements du jeu publié |
| **M**esurable | Quel chiffre ? | 10 000 |
| **A**tteignable | Possible avec ces moyens ? | Oui, le jeu est gratuit et sort sur téléphone |
| **R**éaliste | Cohérent avec la stratégie ? | Oui, le but est d'élargir la communauté |
| **T**emporellement défini | Pour quand ? | Fin 2027 |

**Tableau attendu :**

| Numéro | Libellé | Description |
| --- | --- | --- |
| OM1 | Élargir la communauté | D'ici fin 2027, le jeu atteint 10 000 téléchargements. |
| OM2 | Faire jouer à distance | D'ici fin 2027, 5 000 parties en ligne sont jouées chaque mois. |
| OM3 | Fidéliser les joueurs | D'ici fin 2027, 30 % des joueurs d'un mois rejouent le mois suivant. |

**Ajouter une justification** : d'où vient le chiffre, et quel gain est attendu.

## 2. Risques projet et produit

**Trier :** le risque existe-t-il encore une fois le système en service ?

- **Non → projet** : il menace le déroulement (délais, budget, organisation).
- **Oui → produit** : il menace la qualité du système livré.

**Modèle de description**, au conditionnel :

> [Qui ou quoi] pourrait [événement], car [cause], ce qui entraînerait [conséquence].

**Calculer le niveau :**

$$\text{Niveau} = \text{Probabilité} \times \text{Impact}$$

Avec faible = 1, moyen = 2, fort = 3 : un produit de 1 donne faible, de 2 à 4 moyen, de 6 à 9 fort. L'échelle peut changer (YouBank : $3 \times 4 = 12$), mais elle doit être annoncée et appliquée partout.

| Numéro | Libellé | Description | Proba. | Impact | Niveau |
| --- | --- | --- | --- | --- | --- |
| RJ1 | Retard de la version téléphone | La version téléphone pourrait sortir en retard, car les commandes tactiles doivent couvrir tous les modes, ce qui repousserait les téléchargements attendus. | Forte | Moyen | Fort (6) |
| RJ2 | Droits non réglés | La sortie pourrait être bloquée, car certains personnages sont des dessins de personnages protégés, ce qui obligerait à retirer du contenu. | Faible | Fort | Moyen (3) |
| RJ3 | Dépendance à un seul développeur | Le développement pourrait s'arrêter, car il repose sur une seule personne, ce qui décalerait toutes les livraisons. | Moyenne | Moyen | Moyen (4) |
| RD1 | Désynchronisation en ligne | Les joueurs pourraient voir une partie décalée, car tout passe par l'ordinateur de l'hôte, ce qui rendrait les combats injouables. | Moyenne | Fort | Fort (6) |
| RD2 | Commandes tactiles peu pratiques | Les joueurs sur téléphone pourraient mal contrôler leur personnage, car l'écran est petit, ce qui les ferait abandonner. | Moyenne | Moyen | Moyen (4) |
| RD3 | Perte de progression | Une mise à jour pourrait effacer les sauvegardes, car leur format évolue, ce qui décevrait les joueurs réguliers. | Faible | Moyen | Moyen (2) |

**Justifier chaque niveau :**

> La probabilité est jugée moyenne car tout passe par l'ordinateur de l'hôte, dont la connexion varie. L'impact est jugé fort car une partie décalée ne se joue plus du tout.

**Où trouver des idées :**

- **Projet** : retard, budget, ressources, acteurs pas prêts, droits.
- **Produit** : une caractéristique de [[ISO 25010]] qui échoue (performance, sécurité, fiabilité, facilité d'utilisation).

**Pièges :**

- Raconter un fait passé : écrire « un retard pourrait survenir », pas « le projet a pris du retard ».
- Confondre les deux notes : la probabilité dit **si ça arrive**, l'impact dit **ce que ça coûte quand ça arrive**.
- Inverser la cause et la conséquence, ou oublier la conséquence.

## 3. Parties prenantes

**Définition à garder en tête :** toute personne, groupe ou organisation **affecté** par le résultat ou **responsable** de ce résultat.

**Questions pour n'oublier personne :** qui décide ? qui paie ? qui utilise ? qui construit ? qui teste et maintient ? qui fournit quelque chose ? qui contrôle ?

**Dessin :** le projet au centre, puis une branche par partie prenante, puis son rôle sous chaque branche.

```mermaid
mindmap
  root((Fraglings))
    Interne
      Direction du projet
        Décide des priorités et du budget
      Développement
        Code le jeu et le mode en ligne
      Équilibrage
        Règle les armes et l'économie du Roguelike
      Test
        Vérifie les modes et les mises à jour
    Externe
      Joueurs
        En local
        En ligne
        Sur téléphone
      Amis testeurs
        Proposent des idées et testent
      Auteur d'Arena
        Fournit des graphismes sous licence CC BY-SA
      Éditeur de Godot
        Fournit le moteur du jeu
      Plateformes de téléchargement
        Publient le jeu et imposent leurs règles
      Organisme de classification
        Fixe l'âge conseillé
```

**Si une même personne a plusieurs rôles**, garder les rôles séparés sur la carte.

**Pièges :**

- Partie prenante n'est pas synonyme de client, ni client d'utilisateur.
- Les oublis les plus fréquents : les **fournisseurs** et l'**autorité de contrôle**.
- Mettre le rôle de chacun, pas seulement son nom.

**Expliquer ses choix :** en deux ou trois phrases, dire qui est interne ou externe et pourquoi, et qui est central pour le projet.

## 4. Exigences

**Rester au bon niveau :** ce que le système doit faire, sans la solution technique.

**Modèle** (acteur + action + objectif) :

> Le système **doit / devrait / devra** [action] [objet], afin de [objectif].

**Pour chaque exigence, répondre à quatre questions :**

| Question | Réponse possible | Test |
| --- | --- | --- |
| Quel type ? | Produit, processus, projet, contrainte | Voir [[Types d'exigences]] |
| Fonctionnelle ? | Fonctionnelle ou non fonctionnelle | Ce que fait le système, ou comment il le fait (« en moins de… », « de façon sûre… », « sur tel système… ») |
| Quelle origine ? | Externe ou interne | Demandée par les clients et utilisateurs, ou par l'organisation qui réalise |
| Quelle source ? | Document, objectif, risque ou justification | D'où vient-elle, et pourquoi existe-t-elle ? |

**Choisir les attributs :**

| Attribut | Question | Valeurs |
| --- | --- | --- |
| **Priorité** (MoSCoW) | Peut-on s'en passer ? | **Must** : indispensable · **Should** : important, un contournement existe · **Could** : bonus · **Would** : version future |
| **Criticité** | Que se passe-t-il si elle n'est pas satisfaite ? | Faible, moyenne, forte, selon $\text{Impact utilisateur} \times \text{Probabilité d'apparition}$ |
| **Engagement** | À quel point est-elle obligatoire ? | Doit, devrait, devra (le verbe de la phrase) |

**Tableau attendu, trié par catégorie :**

| N° | Catégorie | Origine | Libellé | Description | Priorité | Criticité | Engag. | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EF1 | Fonctionnelle | Externe | Salons en ligne | Le jeu doit permettre à un joueur de créer un salon et à ses amis de le rejoindre avec un code, afin de jouer ensemble à distance. | Must | Forte | Doit | OM2 |
| EF2 | Fonctionnelle | Externe | Jeu au doigt | Le jeu doit permettre de jouer au doigt sur téléphone, afin d'ouvrir le jeu aux joueurs sans ordinateur. | Must | Moyenne | Doit | OM1, RJ1 |
| EF3 | Fonctionnelle | Externe | Sauvegarde | Le jeu devrait conserver la progression du joueur après une mise à jour, afin qu'il garde ses acquis. | Should | Moyenne | Devrait | OM3, RD3 |
| EF4 | Fonctionnelle | Externe | Classement mondial | Le jeu devra afficher un classement mondial, afin de motiver les joueurs réguliers. | Would | Faible | Devra | OM3 |
| ENF1 | Non fonctionnelle (performance) | Externe | Réactivité en ligne | Le jeu doit garder un décalage inférieur à 100 ms dans 95 % des parties en ligne, afin que les combats restent jouables. | Must | Forte | Doit | OM2, RD1 |
| ENF2 | Non fonctionnelle (portabilité) | Externe | Plateformes | Le jeu doit fonctionner sur Windows, Linux et Android, afin de toucher tous les joueurs visés. | Must | Moyenne | Doit | OM1 |
| ENF3 | Non fonctionnelle (facilité d'utilisation) | Externe | Prise en main | Le jeu devrait permettre à un nouveau joueur de lancer une partie sur téléphone en moins de 2 minutes, afin de limiter les abandons. | Should | Moyenne | Devrait | RD2 |
| ENF4 | Non fonctionnelle (maintenabilité) | Interne | Ajout de contenu | Le jeu devrait permettre d'ajouter une carte sans modifier les règles, afin de renouveler le contenu à moindre coût. | Should | Faible | Devrait | OM3, équipe de développement |

**Pièges :**

- Écrire la solution : « via une base PostgreSQL » n'a pas sa place à ce niveau.
- Mettre deux besoins dans une exigence : si la phrase contient deux actions indépendantes, se demander si elle doit être scindée.
- Écrire une non fonctionnelle vague : « le jeu doit être rapide » ne se teste pas ; « moins de 100 ms dans 95 % des parties » se teste.
- Laisser une exigence sans source : si rien ne la justifie, elle est inutile.
- Annoncer une couverture complète alors qu'il manque un cas : relire le sujet pour vérifier que chaque population et chaque processus cités sont couverts.

## 5. Check-list avant de rendre

- [ ] Le nombre d'éléments et les colonnes demandés sont respectés.
- [ ] Chaque objectif est un gain, avec un chiffre et une date.
- [ ] Chaque risque est au conditionnel, avec cause et conséquence.
- [ ] Chaque niveau de risque correspond à l'échelle annoncée.
- [ ] Les risques projet et produit sont bien séparés.
- [ ] La mindmap contient l'interne, l'externe, les rôles, les fournisseurs et l'autorité de contrôle.
- [ ] Chaque exigence contient un acteur, une action et un objectif.
- [ ] Le tableau des exigences est trié par catégorie.
- [ ] Chaque exigence renvoie à une source, un objectif ou un risque.
- [ ] Les choix importants sont expliqués.

## 6. S'entraîner : Cador

**Sujet :** Cador est une application mobile de suivi des scores entre amis, avec des classements, des groupes et des sous-groupes, et une saisie des scores rapide ou en direct. Les comptes utilisent une adresse e-mail et les données sont stockées sur Firebase. L'application s'ouvre au grand public.

**À faire sans regarder le corrigé :** 1 objectif métier, 1 risque projet, 1 risque produit, 5 parties prenantes (au moins une interne et une externe), 1 exigence fonctionnelle, 1 exigence non fonctionnelle, avec leurs attributs.

> [!example]- Corrigé possible
> **Objectif :** Multiplier les groupes actifs : d'ici fin 2027, 1 000 groupes enregistrent au moins un match par mois.
>
> **Risque projet :** La mise en service pourrait être retardée, car les règles d'accès aux groupes et sous-groupes doivent être entièrement testées, ce qui repousserait l'ouverture au public. Probabilité moyenne $\times$ impact moyen = niveau moyen (4).
>
> **Risque produit :** Les adresses e-mail des membres pourraient être exposées, car des règles d'accès seraient mal configurées, ce qui porterait atteinte à leur vie privée et ferait fuir les utilisateurs. Probabilité faible $\times$ impact fort = niveau moyen (3).
>
> **Parties prenantes :**
> - Interne : développement (conçoit l'application) ; direction du projet (décide des priorités).
> - Externe : joueurs (saisissent leurs scores) ; Google, via Firebase (fournit l'authentification et le stockage) ; CNIL (protège les données personnelles).
>
> **Exigence fonctionnelle (externe) :** L'application doit permettre à un membre d'enregistrer le score d'une partie, afin de mettre à jour le classement de son groupe. Must, criticité forte, doit. Source : objectif.
>
> **Exigence non fonctionnelle (sécurité, externe) :** L'application doit réserver les données d'un groupe à ses membres, afin de protéger leur vie privée. Must, criticité forte, doit. Source : risque produit.
