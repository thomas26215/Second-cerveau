---
type: plan
tags: [plan, revisions]
aliases: [Planning de révision, Calendrier de révision]
---
# Planning partiels 2027

**Ouvrir le planning :** [Planning partiels 2027](https://claude.ai/artifact/Hqv9UxQkXQav4Ge1M5LHbb)

Refait le 14 décembre 2026 pour partir de zéro dans toutes les matières : chaque notion a un bloc « apprendre » (mode Apprendre de l'appli Interro, ou cours avec Claude) avant ses exercices. Les devoirs à rendre ne sont pas dans le planning.

| Date | Étape |
| --- | --- |
| 14 déc. 2026 → 19 janv. 2027 | Une séance par jour : 1 h d'appli Interro, puis 4 h à 5 h de cours en semaine et environ 4 h le week-end |
| 25 et 26 déc., 1er janv. | Jours libres |
| Chaque dimanche jusqu'au 10 janv. | Une heure de rattrapage des blocs en retard |
| 12 → 19 janv. | Examens blancs : FDT (12), ALO (14), AGC (16), Évaluation de programmes (18), étude de cas IDEX (19) |
| 20 → 26 janv. 2027 | Semaine de révision (23 et 24 janv. libres) : rattrapage d'abord, puis révision de chaque matière |
| 27 janv. 2027 | Examens |

## Matières et fiches
| Matière | Fiche de révision | Volume |
| --- | --- | --- |
| [[MOC Algorithmes sur les graphes et combinatoire\|AGC]] | [[Fiche de révision - Algorithmes sur les graphes et combinatoire]] | environ 42 h : programmation linéaire, puis dynamique et glouton, puis graphes |
| [[MOC Évaluation de programmes\|Évaluation de programmes]] | [[Fiche de révision - Évaluation de programmes]] | environ 28 h 30 : complexité, machines de Turing, P et NP, décidabilité en dernier |
| [[MOC Architectures logicielles à objets\|ALO]] | [[Fiche de révision - Architectures logicielles à objets]] | environ 28 h |
| [[MOC Fondement du test\|FDT]] | [[Fiche de révision - Fondement du test]] | environ 26 h |
| [[MOC Ingénierie des exigences\|IDEX]] | [[Fiche de révision - Ingénierie des exigences]] | environ 25 h |
| [[MOC Anglais\|Anglais]] | pas d'examen | hors planning : ses rendus en ligne sont des devoirs |

## Priorités
Chaque bloc a une priorité : **1 Essentiel**, **2 Important**, **3 Si tu as le temps**. Une journée est réussie quand ses Essentiels sont cochés. Les cases cochées sont enregistrées dans la page, et Claude peut les lire pour voir ce qui est en retard. Les blocs « Rattrapage » du dimanche et ceux de la semaine de révision ne passent jamais en retard.

## Sources
Le dossier `planning-partiels/` contient :
- `gen_plan.py` : les blocs et leur répartition jour par jour (dictionnaire `JOURS`) ;
- `template.html` : la page.

Régénérer : `python3 -I gen_plan.py > plan.json`, remplacer `__PLAN__` dans `template.html` par le JSON (avec `<` échappé en `\u003c`), puis republier sur la même URL.

Retour à [[Accueil]].
