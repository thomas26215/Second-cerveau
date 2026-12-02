---
type: plan
tags: [plan, revisions]
aliases: [Planning de révision, Calendrier de révision]
---
# Planning partiels 2027

**Ouvrir le planning :** [Planning partiels 2027](https://claude.ai/artifact/Hqv9UxQkXQav4Ge1M5LHbb)

| Date | Étape |
| --- | --- |
| 30 nov. 2026 → 19 janv. 2027 | Séances, environ 4 h 45 par jour de semaine (25 déc. et 1er janv. libres) |
| 18 déc. 2026 | Rendu du devoir d'Évaluation de programmes |
| 20 → 26 janv. 2027 | Semaine de marge : rattrapage d'abord, révisions libres ensuite |
| 27 janv. 2027 | Examens |

## Matières
- [[MOC Évaluation de programmes]]
- [[MOC Ingénierie des exigences]]
- Algorithmes sur les graphes et combinatoire (planning provisoire, en attente du plan du cours)
- [[MOC Anglais]]

## Priorités
Chaque bloc a une priorité : **1 Essentiel**, **2 Important**, **3 Si tu as le temps**. Une journée est réussie quand ses Essentiels sont cochés. Les cases cochées sont enregistrées dans la page, et Claude peut les lire pour voir ce qui est en retard.

## Sources
Le dossier `planning-partiels/` contient :
- `gen_plan.py` : les séances jour par jour ;
- `template.html` : la page.

Régénérer : `python3 -I gen_plan.py > plan.json`, remplacer `__PLAN__` dans `template.html` par le JSON (avec `<` échappé en `<`), puis republier sur la même URL.

Retour à [[Accueil]].
