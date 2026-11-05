---
type: moc
matiere: Mathématiques
tags: [moc, maths]
aliases: [MOC Maths, Maths]
---
# MOC Mathématiques

Plan : [[Cours/Apprentissage/Maths 2026-2027/README|Plan du cours de maths]]
Cours : [[01-Arithmetique]] · [[02-Algebre]] · [[03-Geometrie]]

## Arithmétique
| Note | En une ligne |
| --- | --- |
| [[Opérations de base]] | Addition, soustraction, multiplication, division |
| [[Priorités de calcul]] | Parenthèses, puissances, × ÷, + − |
| [[Nombres entiers et décimaux]] | Avec ou sans virgule |

## Algèbre
| Note | En une ligne |
| --- | --- |
| [[Expression algébrique]] | Nombres, lettres et opérations |
| [[Résolution d'équations]] | Isoler l'inconnue |
| [[Développement simple]] | Distribuer la multiplication |

## Géométrie
| Note | En une ligne |
| --- | --- |
| [[Figures planes]] | Carré, rectangle, triangle, cercle |
| [[Périmètre]] | Mesure du contour |
| [[Aire]] | Mesure de la surface |
| [[Angles]] | Droit, aigu, obtus |

## Toutes les notes (Mathématiques)
```base
filters:
  and:
    - 'matiere == "Mathématiques"'
views:
  - type: table
    name: Notes
    order:
      - file.name
      - type
      - theme
      - chapitre
      - resume
```
