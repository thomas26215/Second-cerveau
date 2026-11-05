# Devoir #1 : Étude de cas – Prélèvement de l'impôt à la source

**[Nom Prénom]** – Master Informatique ITVL – Cours IDEX / Ingénierie des exigences

## Introduction

Depuis le 1er janvier 2019, l'impôt sur le revenu est prélevé au moment où les revenus sont perçus : il est retenu par l'employeur ou la caisse de retraite pour les salariés et les retraités, et prélevé sous forme d'acomptes par l'administration fiscale pour les indépendants, les agriculteurs et les bénéficiaires de revenus fonciers. Cette réforme impose une évolution importante du système d'information de la Direction générale des Finances publiques (DGFiP). Ce document en présente les objectifs métier, les risques projet et produit, les parties prenantes et les exigences métier de haut niveau.

## 1. Objectifs métier

Les objectifs métier ci-dessous respectent les critères SMART : spécifiques, mesurables, atteignables, réalistes et temporellement définis.

| Numéro | Libellé | Description |
| ------ | ------- | ----------- |
| OM1 | Adapter le taux de prélèvement à l'évolution des revenus | À partir du 2 janvier 2019, les contribuables qui déclarent une évolution de leurs revenus voient leur taux de prélèvement modifié au plus tard le deuxième mois suivant leur déclaration. |
| OM2 | Payer l'impôt l'année même des revenus | À partir du 1er janvier 2019, 100 % des salariés et retraités voient leur impôt directement collecté par leur employeur ou leur caisse de retraite, le mois même de la perception des revenus imposables. |
| OM3 | Supprimer toute démarche pour les contribuables sans changement de situation | À partir du 1er janvier 2019, pour 100 % des contribuables dont la situation n'a pas changé depuis la dernière déclaration de revenus, le taux « foyer » qui figure sur l'avis d'impôt reçu en 2018 est automatiquement appliqué, sauf s'ils ont déjà choisi un autre taux. |

**Justification de OM1 :** la date et le délai proviennent du site du Gouvernement (info.gouv.fr, « Prélèvement à la source : les informations pratiques à retenir ») : la modulation du taux est possible « à compter du 2 janvier » 2019 via le service « gérer mon prélèvement à la source », et les changements sont « pris en compte le mois suivant ou celui d'après », soit au plus tard le deuxième mois suivant la déclaration.

**Justification de OM2 :** avant la réforme, l'impôt était payé l'année suivant la perception des revenus (par exemple, en 2018 pour les revenus de 2017). L'objectif de la réforme est que l'impôt soit payé l'année en cours, « en même temps que la perception des revenus imposables » (sujet du devoir), afin d'éviter « un décalage d'un an » (DGFiP, *Tout savoir sur le prélèvement à la source – Chefs d'entreprise*, juillet 2017, p. 4). La date du 1er janvier 2019 correspond à l'entrée en vigueur de la réforme (info.gouv.fr). L'objectif de 100 % s'explique par le caractère obligatoire de la réforme.

**Justification de OM3 :** l'objectif de 100 % s'explique par le caractère automatique de l'application du taux. Selon le site du Gouvernement (info.gouv.fr), lorsque la situation n'a pas changé depuis la dernière déclaration de revenus, le contribuable n'a « rien à faire » : le taux « foyer » « sera automatiquement appliqué ».

## 2. Risques du projet

Le niveau de chaque risque est évalué selon la formule Niveau = Probabilité × Impact. Chaque critère reçoit une valeur : faible = 1, moyen = 2, fort = 3. Le produit obtenu détermine le niveau du risque : 1 = faible, de 2 à 4 = moyen, de 6 à 9 = fort.

### 2.1 Risques projet

Les risques projet menacent le déroulement de la mise en place du prélèvement à la source (délais, coûts, organisation) ; ils disparaissent une fois le système en service.

| Numéro | Libellé du risque | Description | Probabilité | Impact | Niveau |
| ------ | ----------------- | ----------- | ----------- | ------ | ------ |
| RJ1 | Retard de mise en service | La mise en place du prélèvement à la source pourrait être retardée en raison d'une phase de tests approfondie avec les entreprises volontaires, ce qui entraînerait une perte de confiance des contribuables envers la réforme et des coûts supplémentaires pour l'État, qui devrait maintenir plus longtemps l'ancien système. | Forte | Fort | Fort |
| RJ2 | Préparation insuffisante des entreprises | Les entreprises pourraient ne pas être prêtes pour le 1er janvier 2019, car elles doivent mettre à jour leurs logiciels de paie et former leurs équipes au prélèvement à la source, ce qui entraînerait des salariés non prélevés ou prélevés d'un mauvais montant, ainsi que des sanctions pour les employeurs ne respectant pas leurs nouvelles obligations. | Moyenne | Fort | Fort |
| RJ3 | Dépassement de budget | Le projet de mise en place du prélèvement à la source pourrait coûter plus cher que prévu, notamment en raison de l'ampleur des tests à mener avec un grand nombre d'entreprises et d'acteurs à coordonner, ce qui réduirait le budget disponible pour d'autres projets de l'État ou conduirait à reporter certaines fonctionnalités. | Faible | Moyen | Moyen |

**Justification de RJ1 :** la probabilité est jugée forte car ce risque s'est réellement produit : initialement prévue début 2018, la mise en place du prélèvement à la source a été reportée d'un an, au 1er janvier 2019 (acuite.fr, « Impôts : le prélèvement à la source reporté en 2019 », 8 juin 2017 ; la brochure de la DGFiP de juillet 2017 mentionne également ce « report au 1er janvier 2019 »). L'impact est jugé fort car ce retard repousse l'ensemble des gains attendus de la réforme (OM1 à OM3).

**Justification de RJ2 :** la probabilité est jugée moyenne car les entreprises dépendent des éditeurs de logiciels de paie : la généralisation de la DSN, une réforme comparable, a déjà été repoussée à plusieurs reprises en raison d'une « coordination insuffisante avec les développeurs de logiciels de paie » ; de plus, « c'est sur les petites et moyennes entreprises (PME) que repose l'essentiel des coûts de conformité » (Sénat, rapport d'information n° 98, 2016-2017, partie III). La DGFiP estime toutefois que, grâce à la DSN, « les modifications à opérer dans les logiciels de paie […] sont réduites » (brochure DGFiP, p. 7), ce qui justifie de ne pas retenir une probabilité forte. L'impact est jugé fort car un prélèvement absent ou erroné touche directement les salariés et compromet l'objectif OM2.

**Justification de RJ3 :** la probabilité est jugée faible car le dispositif réutilise l'infrastructure existante de la Déclaration sociale nominative, ce qui « évite la création d'une déclaration spécifique » (brochure DGFiP, p. 7) et limite les développements à réaliser. L'impact est jugé moyen car un dépassement de budget serait absorbé par l'État sans toucher directement les contribuables, tout en pouvant retarder certaines fonctionnalités.

### 2.2 Risques produit

Les risques produit menacent la qualité du système une fois en service ; ils peuvent survenir à tout moment de son exploitation.

| Numéro | Libellé du risque | Description | Probabilité | Impact | Niveau |
| ------ | ----------------- | ----------- | ----------- | ------ | ------ |
| RD1 | Complexité d'utilisation de la modulation en ligne | Les contribuables dont les revenus évoluent pourraient rencontrer des difficultés pour moduler leur taux en ligne, notamment les personnes peu à l'aise avec l'outil informatique, ce qui entraînerait la saisie d'informations erronées, le calcul d'un taux inadapté et le prélèvement d'un mauvais montant chaque mois jusqu'à la régularisation de l'année suivante. | Moyenne | Moyen | Moyen |
| RD2 | Erreur de logiciel de paie | Une erreur de programmation introduite lors d'une mise à jour d'un logiciel de paie pourrait fausser l'application du taux de prélèvement, ce qui entraînerait des salariés prélevés d'un mauvais montant chaque mois et des sanctions pour les employeurs concernés, responsables de la retenue. | Faible | Fort | Moyen |
| RD3 | Fuite de données fiscales | Les taux de prélèvement transmis par la DGFiP aux employeurs pourraient être piratés ou divulgués, car ces données circulent désormais entre de nombreux intermédiaires et chaque mise à jour peut introduire des failles de sécurité imprévues, ce qui porterait atteinte à la vie privée des familles, puisque le taux reflète les revenus de l'ensemble du foyer, et entraînerait une perte de confiance des contribuables envers la réforme. | Faible | Fort | Moyen |

**Justification de RD1 :** la probabilité est jugée moyenne car le dispositif comporte de nombreux taux et options, au point que le Sénat le qualifie de « choc de complexité » (rapport d'information n° 98, 2016-2017, partie II.B), mais seuls les contribuables dont la situation évolue doivent effectuer une modulation. L'impact est jugé moyen car l'erreur n'est pas définitive : le contribuable peut moduler à nouveau son taux « tout le long de l'année » (info.gouv.fr), s'adresser à son service des impôts des particuliers ou au numéro dédié (brochure DGFiP, p. 14), et l'impôt définitif est régularisé l'année suivante.

**Justification de RD2 :** la probabilité est jugée faible car le taux est calculé par la seule administration fiscale, si bien que « les risques d'erreurs de calcul du prélèvement par l'employeur […] sont donc limités » (brochure DGFiP, p. 17), et les logiciels de paie ont été testés en amont lors de la phase de test ouverte le 1er juillet 2017 (acuite.fr, 27 juillet 2017). L'impact est jugé fort en raison d'un effet multiplicateur : une seule erreur toucherait tous les salariés des entreprises clientes de l'éditeur ; l'entreprise « peut […] être pénalisée », et les sommes non prélevées sont réclamées au contribuable lors du calcul définitif de l'impôt l'année suivante (brochure DGFiP, p. 17).

**Justification de RD3 :** la probabilité est jugée faible car le taux est la seule information transmise à l'employeur, la grande majorité des contribuables (90 %) ayant un taux compris entre 0 et 10 % qui « peut recouvrir des situations très variées » ; ce taux est soumis au secret professionnel, et le salarié peut opter pour un taux neutre afin de ne pas le transmettre (brochure DGFiP, p. 9 à 11). Le Sénat juge cependant cette protection « lacunaire » (rapport d'information n° 98, partie V), ce qui interdit de considérer ce risque comme négligeable. L'impact est jugé fort car une fuite révélerait la situation fiscale de l'ensemble du foyer et remettrait en cause la confiance dans la réforme.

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
      Service du contrôle fiscal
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

**Explication des choix :** la carte distingue les parties prenantes internes à la DGFiP, qui conçoivent, pilotent et opèrent le dispositif, et les parties prenantes externes, qui le décident, le financent par l'impôt ou participent à son fonctionnement. Côté interne, on retrouve les entités qui définissent les règles (direction de la législation fiscale), calculent et recouvrent l'impôt (service de la gestion fiscale), construisent le système informatique (service du système d'information), contrôlent les collecteurs (service du contrôle fiscal) et accompagnent les usagers au quotidien (services des impôts des particuliers et des entreprises). Côté externe, les collecteurs (employeurs privés et publics, caisses de retraite, particuliers employeurs) et les éditeurs de logiciels de paie occupent une place centrale : sans eux, l'impôt ne peut pas être retenu à la source. Les autres acteurs externes interviennent comme relais (experts-comptables, Urssaf et MSA, banques) ou comme garants du cadre légal (Gouvernement, Parlement, CNIL).

**Sources :** le lien vers l'organigramme indiqué dans le sujet renvoyant désormais à la page d'accueil du ministère, l'organisation de la DGFiP a été établie à partir de la page Wikipédia « Direction générale des Finances publiques », qui décrit l'organisation actuelle de la direction (celle de 2019 pouvait présenter quelques différences). Les acteurs externes proviennent du sujet du devoir, de la brochure de la DGFiP (p. 5 : « employeurs privés ou publics, caisses de retraites »), du rapport d'information du Sénat n° 98 (2016-2017), « Le prélèvement à la source : un choc de complexité » (partie III, auditions et contributions écrites), et de l'article d'acuite.fr du 27 juillet 2017 sur la phase de test.

## 4. Exigences métier

Les exigences ci-dessous portent sur le système d'information de la DGFiP. Elles sont toutes de type **produit** (figure 3 du chapitre 1) et triées en deux catégories : fonctionnelles (ce que fait le système) et non fonctionnelles (comment il le fait, classées selon les caractéristiques de qualité de la norme ISO/IEC 25010). Leur origine (figure 4) est précisée : **externe** lorsqu'elle est imposée par la loi ou les usagers, **interne** lorsqu'elle relève d'un choix de la DGFiP.

Les attributs sont évalués ainsi :
- **Priorité** selon la méthode MoSCoW : Must (indispensable), Should (important), Could (souhaitable), Won't (reporté) ;
- **Criticité** selon la même échelle que les risques (impact × probabilité de non-satisfaction de l'exigence) : faible, moyenne, forte ;
- **Engagement**, c'est-à-dire le niveau d'obligation de l'exigence : **légal** (imposé par la loi), **de service** (engagement pris publiquement envers les usagers ou les entreprises) ou **interne** (choix d'organisation de la DGFiP).

### 4.1 Exigences fonctionnelles

| Numéro | Origine | Libellé | Description | Priorité | Criticité | Engagement | Source |
| ------ | ------- | ------- | ----------- | -------- | --------- | ---------- | ------ |
| EF1 | Externe | Calcul du taux de prélèvement | Le système doit calculer, pour chaque foyer fiscal, un taux de prélèvement à partir de sa dernière déclaration de revenus. | Must | Forte | Légal | Brochure DGFiP, p. 5 ; objectif OM2 |
| EF2 | Externe | Transmission du taux aux collecteurs | Le système doit transmettre chaque mois, à chaque collecteur, le taux de chacun de ses salariés ou bénéficiaires via le compte rendu métier de la DSN, en communiquant le même taux à tous les employeurs d'un même salarié. | Must | Forte | Légal | Brochure DGFiP, p. 5, 8 et 16 ; objectif OM2 |
| EF3 | Externe | Gestion des options et de la modulation | Le système doit permettre au contribuable, depuis son espace sécurisé sur impots.gouv.fr, de moduler son taux, d'opter pour un taux individualisé au sein du couple ou pour un taux neutre non transmis à l'employeur. | Must | Moyenne | Légal | info.gouv.fr ; brochure DGFiP, p. 5 et 10 ; objectifs OM1 et OM3 |
| EF4 | Externe | Encaissement des reversements | Le système doit recevoir les déclarations des montants prélevés et les reversements des collecteurs, le 8 ou le 18 du mois suivant selon la taille de l'entreprise, ou chaque trimestre sur option pour les entreprises de moins de 11 salariés. | Must | Forte | Légal | Brochure DGFiP, p. 8 |

### 4.2 Exigences non fonctionnelles

| Numéro | Caractéristique ISO 25010 | Origine | Libellé | Description | Priorité | Criticité | Engagement | Source |
| ------ | ------------------------- | ------- | ------- | ----------- | -------- | --------- | ---------- | ------ |
| ENF1 | Sécurité | Externe | Confidentialité de la situation fiscale | Le système ne doit transmettre aux collecteurs que le taux de prélèvement de chaque salarié, à l'exclusion de toute information sur ses revenus ou sa situation familiale. | Must | Forte | Légal | Brochure DGFiP, p. 9 et 11 ; risque RD3 |
| ENF2 | Compatibilité | Interne | Réutilisation de la DSN | Le système doit échanger avec les collecteurs exclusivement via la Déclaration sociale nominative existante, sans créer de déclaration spécifique au prélèvement à la source. | Must | Moyenne | Interne | Brochure DGFiP, p. 7 ; risques RJ2 et RJ3 |
| ENF3 | Efficience des performances | Externe | Délai de prise en compte des changements | Le système doit répercuter toute modulation au plus tard le deuxième mois suivant la demande, et transmettre le taux d'un nouveau salarié à son employeur dans un délai maximal de deux mois, un taux neutre étant appliqué dans l'intervalle. | Must | Moyenne | De service | info.gouv.fr ; brochure DGFiP, p. 15 ; objectif OM1 |
| ENF4 | Fiabilité | Externe | Disponibilité du service en ligne | Le service « gérer mon prélèvement à la source » doit être accessible 24 h/24 depuis l'espace sécurisé du contribuable sur impots.gouv.fr. | Should | Moyenne | De service | info.gouv.fr ; risque RD1 |

**Explication des choix :** les quatre exigences fonctionnelles couvrent le cycle complet du prélèvement : le calcul du taux (EF1), sa transmission aux collecteurs (EF2), son adaptation par le contribuable (EF3) et l'encaissement des sommes prélevées (EF4). Les exigences non fonctionnelles répondent directement aux risques identifiés : la confidentialité (ENF1) traite le risque de fuite de données (RD3), la réutilisation de la DSN (ENF2) limite la charge des entreprises et le coût du projet (RJ2, RJ3), le délai de prise en compte (ENF3) garantit l'atteinte de l'objectif OM1, et la disponibilité du service en ligne (ENF4) réduit les difficultés d'utilisation (RD1). La disponibilité est classée Should car une indisponibilité ponctuelle reste contournable par le contact avec le service des impôts des particuliers.

## Conclusion

Le prélèvement à la source transforme la DGFiP d'un organisme qui encaisse directement l'impôt en un organisme qui calcule et transmet des taux à une multitude de collecteurs. Les objectifs métier visent un impôt contemporain des revenus et adapté à la situation de chacun ; les principaux risques portent sur la préparation des acteurs externes et sur la confidentialité des données ; les exigences retenues traduisent ces objectifs et répondent à ces risques, en s'appuyant sur l'infrastructure existante de la DSN.

## Sources

- Sujet du Devoir #1, Cours IDEX, Université de Franche-Comté / CTU.
- Gouvernement, info.gouv.fr, « Prélèvement à la source : les informations pratiques à retenir », publié le 1er janvier 2019, modifié le 23 février 2022.
- Sénat, A. de Montgolfier, rapport d'information n° 98 (2016-2017), « Le prélèvement à la source : un choc de complexité », 2 novembre 2016 (présenté sur vie-publique.fr).
- DGFiP, *Tout savoir sur le prélèvement à la source – Chefs d'entreprise*, juillet 2017 (brochure disponible sur acuite.fr).
- acuite.fr, « Impôts : Participez à la phase de test du prélèvement à la source », 27 juillet 2017, et « Impôts : le prélèvement à la source reporté en 2019 », 8 juin 2017.
- Wikipédia, « Direction générale des Finances publiques ».
