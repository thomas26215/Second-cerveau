---
type: plan
tags: [plan, revisions]
aliases: [Planning de révision, Calendrier de révision]
---
# Planning partiels 2027

**Ouvrir le planning :** [Planning partiels 2027](https://claude.ai/artifact/Hqv9UxQkXQav4Ge1M5LHbb)

| Date | Étape |
| --- | --- |
| 14 déc. 2026 → 19 janv. 2027 | Séances en semaine (25 déc. et 1er janv. libres) : 1 h d'appli Interro, puis environ 4 h 15 à 5 h de cours |
| 14 → 18 déc. 2026 | Devoir d'Évaluation de programmes, à rendre le 18 déc. |
| 31 déc. → 5 janv. | DM2 d'AGC, seul et sans IA (date de rendu à vérifier) |
| 12 → 15 janv. et 18 janv. | Examens blancs : AGC, ALO, FDT, Évaluation de programmes, étude de cas IDEX |
| 20 → 26 janv. 2027 | Semaine de révision : rattrapage d'abord, puis révision de chaque matière |
| 27 janv. 2027 | Examens |

## Matières et fiches
| Matière | Fiche de révision | Volume |
| --- | --- | --- |
| [[MOC Algorithmes sur les graphes et combinatoire\|AGC]] | [[Fiche de révision - Algorithmes sur les graphes et combinatoire]] | environ 34 h (programmation linéaire en premier) |
| [[MOC Architectures logicielles à objets\|ALO]] | [[Fiche de révision - Architectures logicielles à objets]] | environ 21 h |
| [[MOC Fondement du test\|FDT]] | [[Fiche de révision - Fondement du test]] | environ 21 h |
| [[MOC Évaluation de programmes\|Évaluation de programmes]] | [[Fiche de révision - Évaluation de programmes]] | environ 20 h, dont le devoir |
| [[MOC Ingénierie des exigences\|IDEX]] | [[Fiche de révision - Ingénierie des exigences]] | environ 18 h |
| [[MOC Anglais\|Anglais]] | pas d'examen | 1 h par semaine : rendus en ligne et participation |

## Priorités
Chaque bloc a une priorité : **1 Essentiel**, **2 Important**, **3 Si tu as le temps**. Une journée est réussie quand ses Essentiels sont cochés. Les cases cochées sont enregistrées dans la page, et Claude peut les lire pour voir ce qui est en retard.

## Sources
Le dossier `planning-partiels/` contient :
- `gen_plan.py` : les blocs et leur répartition jour par jour (dictionnaire `JOURS`) ;
- `template.html` : la page.

Régénérer : `python3 -I gen_plan.py > plan.json`, remplacer `__PLAN__` dans `template.html` par le JSON (avec `<` échappé en `\u003c`), puis republier sur la même URL.

Retour à [[Accueil]].
