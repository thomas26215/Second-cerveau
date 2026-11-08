# Devoir #1 : Étude de cas – Prélèvement de l'impôt à la source

**Venouil Thomas** – Master Informatique DVL / ITVL – Cours IDEX / Ingénierie des exigences – Enseignants : Caroline Distriquin, Raphaël Friess

## Introduction

Depuis le 1er janvier 2019, l'impôt sur le revenu est prélevé au moment où les revenus sont perçus : il est retenu par l'employeur ou la caisse de retraite pour les salariés et les retraités, et prélevé sous forme d'acomptes par l'administration fiscale pour les indépendants, les agriculteurs et les bénéficiaires de revenus fonciers. Cette réforme impose une évolution importante du système d'information de la Direction générale des Finances publiques (DGFiP). Ce document en présente les objectifs métier, les risques projet et produit, les parties prenantes et les exigences métier de haut niveau.

## 1. Objectifs métier

Les objectifs métier ci-dessous, qui traduisent les résultats et gains attendus de la réforme, respectent les critères SMART : spécifiques, mesurables, atteignables, réalistes et temporellement définis. Chacun précise la population concernée (S), un seuil chiffré (M) et une date (T), et s'appuie sur des sources officielles qui le rendent atteignable et réaliste (A, R).

| Numéro | Libellé | Description |
| ------ | ------- | ----------- |
| OM1 | Adapter le taux de prélèvement à l'évolution des revenus | À partir du 2 janvier 2019, les contribuables qui déclarent une évolution de leurs revenus voient leur taux de prélèvement modifié au plus tard le deuxième mois suivant leur déclaration. |
| OM2 | Payer l'impôt l'année même des revenus | À partir du 1er janvier 2019, 100 % des salariés et retraités, hors revenus exclus du dispositif, voient leur impôt directement collecté par leur employeur ou leur caisse de retraite, le mois même de la perception des revenus imposables. |
| OM3 | Supprimer toute démarche pour les contribuables sans changement de situation | À partir du 1er janvier 2019, pour 100 % des contribuables dont la situation n'a pas changé depuis la dernière déclaration de revenus, le taux « foyer » qui figure sur l'avis d'impôt reçu en 2018 est automatiquement appliqué, sauf s'ils ont déjà choisi un autre taux. |

**Justification de OM1 :** la date et le délai proviennent du site du Gouvernement (info.gouv.fr, « Prélèvement à la source : les informations pratiques à retenir ») : la modulation du taux est possible « à compter du 2 janvier » 2019 via le service « gérer mon prélèvement à la source », et les changements sont « pris en compte le mois suivant ou celui d'après », soit au plus tard le deuxième mois suivant la déclaration. Le gain attendu est un impôt qui correspond à la situation réelle du contribuable, ce qui limite les difficultés de trésorerie nées du décalage entre l'impôt et les revenus (brochure DGFiP, p. 4).

**Justification de OM2 :** avant la réforme, l'impôt était payé l'année suivant la perception des revenus (par exemple, en 2018 pour les revenus de 2017). L'objectif de la réforme est que l'impôt soit payé l'année en cours, « en même temps que la perception des revenus imposables » (sujet du devoir), afin d'éviter « un décalage d'un an » (DGFiP, *Tout savoir sur le prélèvement à la source – Chefs d'entreprise*, juillet 2017, p. 4). La date du 1er janvier 2019 correspond à l'entrée en vigueur de la réforme (info.gouv.fr). L'objectif de 100 % s'explique par le caractère obligatoire de la réforme ; il ne porte pas sur les revenus qui en sont exclus, comme les salaires et pensions versés à des personnes non domiciliées fiscalement en France (Sénat, rapport d'information n° 98, 2016-2017, partie I.E). Les salaires versés par un employeur établi à l'étranger relèvent quant à eux de l'acompte (partie I.C). Le gain attendu pour l'État est aussi un recouvrement sécurisé : le taux de recouvrement des cotisations sociales, déjà prélevées à la source, dépasse 99 %, contre 98 % pour l'impôt sur le revenu (brochure DGFiP, p. 17).

**Justification de OM3 :** l'objectif de 100 % s'explique par le caractère automatique de l'application du taux. Selon le site du Gouvernement (info.gouv.fr), lorsque la situation n'a pas changé depuis la dernière déclaration de revenus, le contribuable n'a « rien à faire » : le taux « foyer » « sera automatiquement appliqué ». Le gain attendu est une réforme simple pour les foyers dont la situation est stable, sans démarche supplémentaire à traiter pour l'administration.

## 2. Risques du projet

Le niveau de chaque risque est évalué selon la même logique que la criticité (chapitre 1) : Niveau = Probabilité × Impact. Chaque critère reçoit une valeur : faible = 1, moyen = 2, fort = 3. Le produit obtenu détermine le niveau du risque : 1 = faible, de 2 à 4 = moyen, de 6 à 9 = fort.

### 2.1 Risques projet

Les risques projet menacent le déroulement de la mise en place du prélèvement à la source (délais, coûts, organisation) ; ils disparaissent une fois le système en service.

| Numéro | Libellé du risque | Description | Probabilité | Impact | Niveau |
| ------ | ----------------- | ----------- | ----------- | ------ | ------ |
| RJ1 | Retard de mise en service | La mise en place du prélèvement à la source pourrait être retardée en raison d'une phase de tests approfondie avec les entreprises volontaires, ce qui entraînerait une perte de confiance des contribuables envers la réforme et des coûts supplémentaires pour l'État, qui devrait maintenir plus longtemps l'ancien système. | Forte | Fort | Fort |
| RJ2 | Préparation insuffisante des entreprises | Les entreprises pourraient ne pas être prêtes pour le 1er janvier 2019, car elles doivent mettre à jour leurs logiciels de paie et former leurs équipes au prélèvement à la source, ce qui entraînerait des salariés non prélevés ou prélevés d'un mauvais montant, ainsi que des sanctions pour les employeurs ne respectant pas leurs nouvelles obligations. | Moyenne | Fort | Fort |
| RJ3 | Dépassement de budget | Le projet de mise en place du prélèvement à la source pourrait coûter plus cher que prévu, notamment en raison de l'ampleur des tests à mener avec un grand nombre d'entreprises et d'acteurs à coordonner, ce qui réduirait le budget disponible pour d'autres projets de l'État ou conduirait à reporter certaines fonctionnalités. | Faible | Moyen | Moyen |

**Justification de RJ1 :** la probabilité est jugée forte car ce risque s'est réellement produit : initialement prévue début 2018, la mise en place du prélèvement à la source a été reportée d'un an, au 1er janvier 2019 (acuite.fr, « Impôts : le prélèvement à la source reporté en 2019. Explications », 8 juin 2017 ; la brochure de la DGFiP de juillet 2017 mentionne également ce « report au 1er janvier 2019 »). L'impact est jugé fort car ce retard repousse l'ensemble des gains attendus de la réforme (OM1 à OM3).

**Justification de RJ2 :** la probabilité est jugée moyenne car les entreprises dépendent des éditeurs de logiciels de paie : la généralisation de la DSN, une réforme comparable, a déjà été repoussée à plusieurs reprises, des retards que le Sénat attribue notamment à une « coordination insuffisante » avec les développeurs de logiciels de paie (rapport d'information n° 98, 2016-2017, partie III.A) ; de plus, « c'est sur les petites et moyennes entreprises (PME) que repose l'essentiel des coûts de conformité » (Conseil des prélèvements obligatoires, cité par le Sénat, partie III.D). La DGFiP estime toutefois que, grâce à la DSN, « les modifications à opérer dans les logiciels de paie […] sont réduites » (brochure DGFiP, p. 7), ce qui justifie de ne pas retenir une probabilité forte. L'impact est jugé fort car un prélèvement absent ou erroné touche directement les salariés et compromet l'objectif OM2.

**Justification de RJ3 :** la probabilité est jugée faible car le dispositif réutilise l'infrastructure existante de la Déclaration sociale nominative, ce qui « évite la création d'une déclaration spécifique » (brochure DGFiP, p. 7) et limite les développements à réaliser. L'impact est jugé moyen car un dépassement de budget serait absorbé par l'État sans toucher directement les contribuables, tout en pouvant retarder certaines fonctionnalités.

### 2.2 Risques produit

Les risques produit menacent la qualité du système une fois en service ; ils peuvent survenir à tout moment de son exploitation.

| Numéro | Libellé du risque | Description | Probabilité | Impact | Niveau |
| ------ | ----------------- | ----------- | ----------- | ------ | ------ |
| RD1 | Complexité d'utilisation de la modulation en ligne | Les contribuables dont les revenus évoluent pourraient rencontrer des difficultés pour moduler leur taux en ligne, notamment les personnes peu à l'aise avec l'outil informatique, ce qui entraînerait la saisie d'informations erronées, le calcul d'un taux inadapté et le prélèvement d'un mauvais montant chaque mois jusqu'à la régularisation de l'année suivante. | Moyenne | Moyen | Moyen |
| RD2 | Erreur de logiciel de paie | Une erreur de programmation introduite lors d'une mise à jour d'un logiciel de paie pourrait fausser l'application du taux de prélèvement, ce qui entraînerait des salariés prélevés d'un mauvais montant chaque mois et des sanctions pour les employeurs concernés, responsables de la retenue. | Faible | Fort | Moyen |
| RD3 | Fuite de données fiscales | Les taux de prélèvement transmis par la DGFiP aux employeurs pourraient être piratés ou divulgués, car ces données circulent désormais entre de nombreux intermédiaires et chaque mise à jour peut introduire des failles de sécurité imprévues, ce qui porterait atteinte à la vie privée des familles, puisque le taux reflète les revenus de l'ensemble du foyer, et entraînerait une perte de confiance des contribuables envers la réforme. | Faible | Fort | Moyen |

**Justification de RD1 :** la probabilité est jugée moyenne car le dispositif comporte de nombreux taux et options (Sénat, rapport d'information n° 98, 2016-2017, partie II.B) : le Sénat, qui intitule son rapport « un choc de complexité », estime qu'il « se révèle d'une complexité telle qu'il sera difficilement intelligible pour les contribuables » (première partie). Seuls les contribuables dont la situation évolue sont toutefois concernés par cette démarche. L'impact est jugé moyen car l'erreur n'est pas définitive : le contribuable peut moduler à nouveau son taux « tout le long de l'année » (info.gouv.fr), s'adresser à son service des impôts des particuliers ou au numéro dédié (brochure DGFiP, p. 14), et l'impôt définitif est régularisé l'année suivante (brochure DGFiP, p. 5 et 17).

**Justification de RD2 :** la probabilité est jugée faible car le taux est calculé par la seule administration fiscale, si bien que « les risques d'erreurs de calcul du prélèvement par l'employeur […] sont donc limités » (brochure DGFiP, p. 17), et les logiciels de paie ont été testés en amont lors de la phase de test ouverte le 1er juillet 2017 (acuite.fr, 27 juillet 2017). L'impact est jugé fort en raison d'un effet multiplicateur : une seule erreur toucherait tous les salariés des entreprises clientes de l'éditeur ; l'entreprise « peut […] être pénalisée », et les sommes non prélevées sont réclamées au contribuable lors du calcul définitif de l'impôt l'année suivante (brochure DGFiP, p. 17).

**Justification de RD3 :** la probabilité est jugée faible car le taux est la seule information transmise à l'employeur, la grande majorité des contribuables (90 %) ayant un taux compris entre 0 et 10 % qui « peut recouvrir des situations très variées » ; ce taux est soumis au secret professionnel, et le salarié peut opter pour un taux neutre afin de ne pas le transmettre (brochure DGFiP, p. 9 à 11). Le Sénat juge cependant cette protection « lacunaire » (rapport d'information n° 98, partie V), ce qui interdit de considérer ce risque comme négligeable. L'impact est jugé fort car une fuite pourrait révéler des éléments de la situation fiscale du foyer et remettrait en cause la confiance dans la réforme.

## 3. Parties prenantes

```mermaid
mindmap
  root((Prélèvement à la source))
    Interne DGFiP
      Direction générale
        Pilotage du projet et arbitrages
      Direction de la législation fiscale
        Rédaction des règles fiscales du prélèvement
      Service de la gestion fiscale
        Calcul des taux et recouvrement de l'impôt
      Service du système d'information
        Conception et exploitation du système informatique
      Service de la sécurité juridique et du contrôle fiscal
        Contrôle des collecteurs et sanctions
      Services des impôts des particuliers
        Accueil et accompagnement des contribuables
      Services des impôts des entreprises
        Suivi des employeurs collecteurs
    Externe
      Gouvernement et Parlement
        Décision de la réforme et vote de la loi
      Contribuables
        Salariés et retraités prélevés à la source
        Indépendants, agriculteurs et propriétaires payant des acomptes
      Collecteurs
        Employeurs privés et publics
        Caisses de retraite
        Particuliers employeurs via CESU et Pajemploi
      Éditeurs de logiciels de paie
        Adaptation des logiciels au prélèvement
      Experts-comptables
        Gestion de la paie des petites entreprises
      Urssaf et MSA
        Relais des déclarations simplifiées
      Banques
        Exécution des prélèvements d'acomptes
      CNIL
        Protection des données personnelles
```

**Explication des choix :** la carte distingue les parties prenantes internes à la DGFiP, qui conçoivent, pilotent et opèrent le dispositif, et les parties prenantes externes, qui le décident, le financent par l'impôt ou participent à son fonctionnement. Côté interne, on retrouve les entités qui définissent les règles (direction de la législation fiscale), calculent et recouvrent l'impôt (service de la gestion fiscale), construisent le système informatique (service du système d'information), contrôlent les collecteurs (service de la sécurité juridique et du contrôle fiscal) et accompagnent les usagers au quotidien (services des impôts des particuliers et des entreprises). Côté externe, les collecteurs (employeurs privés et publics, caisses de retraite, particuliers employeurs) et les éditeurs de logiciels de paie occupent une place centrale : sans eux, l'impôt ne peut pas être retenu à la source. Les autres acteurs externes interviennent comme relais (experts-comptables, Urssaf et MSA, banques) ou comme garants du cadre légal (Gouvernement, Parlement, CNIL).

**Sources :** le lien vers l'organigramme indiqué dans le sujet renvoyant désormais à la page d'accueil du ministère, l'organisation de la DGFiP a été établie à partir de la page Wikipédia « Direction générale des Finances publiques », qui décrit l'organisation actuelle de la direction (celle de 2019 pouvait présenter quelques différences), et de la page « Les métiers de l'informatique » d'impots.gouv.fr pour le service du système d'information. Les acteurs externes proviennent du sujet du devoir, de la brochure de la DGFiP (p. 5 : « employeurs privés ou publics, caisses de retraites »), du rapport d'information du Sénat n° 98 (2016-2017), « Le prélèvement à la source : un choc de complexité » (partie III, auditions et contributions écrites), et de l'article d'acuite.fr du 27 juillet 2017 sur la phase de test.

## 4. Exigences métier

Les exigences ci-dessous portent sur le système d'information de la DGFiP. Elles sont toutes de type **produit** (figure 3 du chapitre 1) et le tableau les trie en deux catégories : fonctionnelles (ce que fait le système) et non fonctionnelles (comment il le fait, classées selon les caractéristiques de qualité de la norme ISO/IEC 25010). Leur origine (figure 4) est précisée : **externe** lorsqu'elle est formulée par les clients ou les utilisateurs (ici l'État, qui impose la réforme par la loi, et les contribuables), **interne** lorsqu'elle provient de l'organisation chargée de réaliser le système (la DGFiP).

Chaque exigence est rédigée selon le gabarit de phrase du chapitre 2 (acteur, action, objectif) et reste volontairement de haut niveau : elle dit ce que le système doit faire, sans entrer dans le détail de la solution.

Les attributs sont évalués ainsi :
- **Priorité**, soit l'importance et l'urgence d'implémentation, selon la méthode MoSCoW : Must (indispensable : sans cela le produit est refusé), Should (important, mais un contournement existe), Could (un bonus agréable), Would (reporté à une version future) ;
- **Criticité**, qui répond à la question « que se passe-t-il si l'exigence n'est pas satisfaite ? », selon la formule Impact utilisateur × Probabilité d'apparition, sur la même échelle que les risques : faible, moyenne, forte ;
- **Engagement**, soit le degré d'obligation de respecter l'exigence (syllabus REQB Niveau Fondation, § 1.1.5), exprimé par le verbe du gabarit de phrase : doit, devrait ou devra.

| Numéro | Catégorie | Origine | Libellé | Description | Priorité | Criticité | Engagement | Source |
| ------ | --------- | ------- | ------- | ----------- | -------- | --------- | ---------- | ------ |
| EF1 | Produit – fonctionnelle | Externe | Calcul du taux de prélèvement | Le système doit calculer le taux de prélèvement de chaque foyer fiscal à partir de sa dernière déclaration de revenus, afin que l'impôt puisse être retenu à la source. | Must | Forte | Doit | Brochure DGFiP, p. 5 ; objectif OM2 |
| EF2 | Produit – fonctionnelle | Externe | Transmission du taux aux collecteurs | Le système doit transmettre à chaque collecteur le taux de prélèvement de chacun de ses salariés ou bénéficiaires, afin qu'il puisse retenir l'impôt sur les revenus versés. | Must | Forte | Doit | Brochure DGFiP, p. 5 et 8 ; objectif OM2 |
| EF3 | Produit – fonctionnelle | Externe | Gestion des options et de la modulation | Le système doit permettre au contribuable de moduler son taux en ligne et d'opter pour un taux individualisé ou un taux neutre, afin d'adapter son prélèvement à sa situation. | Must | Moyenne | Doit | info.gouv.fr ; brochure DGFiP, p. 5 et 10 ; objectifs OM1 et OM3 |
| EF4 | Produit – fonctionnelle | Externe | Encaissement des reversements | Le système doit recevoir les déclarations et les reversements des sommes prélevées par les collecteurs, afin que l'État encaisse l'impôt. | Must | Forte | Doit | Brochure DGFiP, p. 8 |
| ENF1 | Produit – non fonctionnelle (sécurité) | Externe | Confidentialité de la situation fiscale | Le système ne doit transmettre aux collecteurs que le taux de prélèvement, à l'exclusion de toute information sur les revenus ou la situation familiale, afin de garantir la confidentialité de la situation fiscale des contribuables. | Must | Forte | Doit | Brochure DGFiP, p. 9 et 11 ; risque RD3 |
| ENF2 | Produit – non fonctionnelle (compatibilité) | Interne | Réutilisation de la DSN | Le système doit échanger avec les employeurs privés via la Déclaration sociale nominative qu'ils utilisent déjà, afin de ne pas leur imposer de déclaration supplémentaire. | Must | Moyenne | Doit | Brochure DGFiP, p. 5 et 7 ; risques RJ2 et RJ3 |
| ENF3 | Produit – non fonctionnelle (efficience des performances) | Externe | Délai de prise en compte des changements | Le système doit répercuter toute modulation au plus tard le deuxième mois suivant la demande, afin que le prélèvement suive l'évolution des revenus. | Must | Moyenne | Doit | info.gouv.fr ; objectif OM1 |
| ENF4 | Produit – non fonctionnelle (fiabilité) | Externe | Disponibilité du service en ligne | Le service « gérer mon prélèvement à la source » devrait être accessible 24 h/24, afin que le contribuable puisse signaler un changement à tout moment. | Should | Moyenne | Devrait | info.gouv.fr ; risque RD1 |

**Explication des choix :** les quatre exigences fonctionnelles couvrent le cycle complet du prélèvement : le calcul du taux (EF1), sa transmission aux collecteurs (EF2), son adaptation par le contribuable (EF3) et l'encaissement des sommes prélevées (EF4). Les exigences non fonctionnelles répondent directement aux risques et objectifs identifiés : la confidentialité (ENF1) traite le risque de fuite de données (RD3), la réutilisation de la DSN (ENF2) limite la charge des entreprises et le coût du projet (RJ2, RJ3), le délai de prise en compte (ENF3) garantit l'atteinte de l'objectif OM1, et la disponibilité du service en ligne (ENF4) permet au contribuable de corriger une erreur à tout moment (RD1). La disponibilité est classée Should et « devrait » car une indisponibilité ponctuelle reste contournable par le contact avec le service des impôts des particuliers. Les détails, comme les dates de reversement, les flux de la DSN ou le cas d'un nouveau salarié, relèvent du raffinement en exigences solution et ne figurent donc pas à ce niveau.

## Conclusion

Le prélèvement à la source transforme la DGFiP d'un organisme qui encaisse directement l'impôt en un organisme qui calcule et transmet des taux à une multitude de collecteurs. Les objectifs métier visent un impôt contemporain des revenus et adapté à la situation de chacun ; les principaux risques portent sur la préparation des acteurs externes et sur la confidentialité des données ; les exigences retenues traduisent ces objectifs et répondent à ces risques, en s'appuyant sur l'infrastructure existante de la DSN.

## Sources

- Sujet du Devoir #1 et cours IDEX, chapitres 1 et 2, Université de Franche-Comté / CTU.
- Gouvernement, « Prélèvement à la source : les informations pratiques à retenir », publié le 1er janvier 2019, modifié le 23 février 2022 (le lien gouvernement.fr du sujet redirige vers info.gouv.fr) : https://www.info.gouv.fr/action/le-prelevement-a-la-source-de-l-impot-sur-le-revenu
- Sénat, A. de Montgolfier, rapport d'information n° 98 (2016-2017), « Le prélèvement à la source : un choc de complexité », 2 novembre 2016 : https://www.senat.fr/rap/r16-098/r16-098.html, présenté sur https://www.vie-publique.fr/rapport/36067-projet-instauration-du-prelevement-la-source-de-impot-sur-le-revenu
- DGFiP, *Tout savoir sur le prélèvement à la source – Chefs d'entreprise*, juillet 2017. Le lien indiqué dans le sujet étant inactif, la brochure a été récupérée depuis l'article d'acuite.fr du 27 juillet 2017.
- acuite.fr, « Impôts : Participez à la phase de test du prélèvement à la source », 27 juillet 2017, et « Impôts : le prélèvement à la source reporté en 2019. Explications », 8 juin 2017.
- impots.gouv.fr, « Les métiers de l'informatique » : https://www.impots.gouv.fr/les-metiers-de-linformatique
- Wikipédia, « Direction générale des Finances publiques » : https://fr.wikipedia.org/wiki/Direction_g%C3%A9n%C3%A9rale_des_Finances_publiques
- GASQ, syllabus REQB Niveau Fondation, version 1.3 FR, 31 octobre 2011, § 1.1.5 : https://cftl.fr/wp-content/uploads/2015/04/REQB-CPRE-Syllabus-Niveau-Fondation-V_1_3_FR-Released.pdf
