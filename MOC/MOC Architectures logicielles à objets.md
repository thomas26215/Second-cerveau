---
type: moc
matiere: Architectures logicielles à objets
tags: [moc, alo]
aliases: [MOC ALO, ALO, Architectures logicielles à objets]
---
# MOC Architectures logicielles à objets

Fiche : [[Fiche de révision - Architectures logicielles à objets]]
Examen : **27 janvier 2027**, 3 h, sans document

## Examen
| Note | En une ligne |
| --- | --- |
| [[Réussir l'examen d'ALO]] | 6 parties, barème, règles |
| [[Pièges de l'examen d'ALO]] | Ce qui coûte des points |

## Concepts objet et UML
| Note | En une ligne |
| --- | --- |
| [[Encapsulation, héritage et polymorphisme]] | Les trois principes, liaison dynamique |
| [[Représenter une classe en UML]] | Compartiments, visibilités |
| [[Relations entre classes en UML]] | Les six relations et leur notation |
| [[Multiplicités en UML]] | Se lisent du côté opposé |
| [[Agrégation ou composition]] | Losange vide ou plein |
| [[Classe d'association]] | Une association qui porte une donnée |
| [[Construire un diagramme de classes à partir d'un énoncé]] | Noms, verbes, expressions clés |
| [[Diagramme de séquence]] | Messages et fragments |

## Principes de conception
| Note | En une ligne |
| --- | --- |
| [[Principes SOLID]] | Récapitulatif |
| [[Principe de responsabilité unique]] | Une seule raison de changer |
| [[Principe ouvert-fermé]] | Étendre sans modifier |
| [[Principe de substitution de Liskov]] | Carré et rectangle |
| [[Principe de ségrégation des interfaces]] | Robot qui ne mange pas |
| [[Principe d'inversion des dépendances]] | Dépendre d'interfaces |
| [[Principes des patrons GoF]] | 3 familles, 4 principes |
| [[Privilégier la composition à l'héritage]] | Mare aux canards |
| [[Code smell]] | Catalogue des smells |
| [[Refactoring]] | Petits pas, tests, catalogue |
| [[Des code smells vers les patterns]] | Quel smell appelle quel pattern |

## Design patterns
| Note | En une ligne |
| --- | --- |
| [[Design pattern et anti-pattern]] | Définitions |
| [[Choisir le bon design pattern]] | Indices d'énoncé |
| [[Confusions fréquentes entre design patterns]] | Les paires à distinguer |
| [[Pattern Singleton]] | Une seule instance |
| [[Pattern Builder]] | Construction étape par étape |
| [[Pattern Fabrique]] | Les sous-classes choisissent la classe |
| [[Pattern Fabrique abstraite]] | Familles cohérentes |
| [[Pattern Composite]] | Arborescence uniforme |
| [[Pattern Décorateur]] | Responsabilités empilées |
| [[Pattern Adaptateur]] | Convertir une interface |
| [[Pattern Façade]] | Interface simple d'un sous-système |
| [[Pattern Stratégie]] | Algorithmes interchangeables |
| [[Pattern État]] | Comportement selon l'état |
| [[Pattern Observateur]] | Notification des abonnés |
| [[Pattern Visiteur]] | Opérations hors des classes |
| [[Pattern Commande]] | Requête en objet, annulation |
| [[Pattern Patron de méthode]] | Squelette fixe, étapes variables |

## Architecture
| Note | En une ligne |
| --- | --- |
| [[Architecture logicielle]] | Échelle globale, exigences de qualité |
| [[Architecture en couches]] | Présentation, métier, données |
| [[Client-serveur et pair à pair]] | Avantages et inconvénients |
| [[Monolithe et microservices]] | Déploiement d'un bloc ou par service |
| [[Modèle MVC]] | Observateur + Stratégie + Composite |
| [[Injection de dépendances]] | Constructeur, mutateur, interface |

## Toutes les notes (Architectures logicielles à objets)
```base
filters:
  and:
    - 'matiere == "Architectures logicielles à objets"'
views:
  - type: table
    name: Notes ALO
    order:
      - file.name
      - type
      - theme
      - resume
```
