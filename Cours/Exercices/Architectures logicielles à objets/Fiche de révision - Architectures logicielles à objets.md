---
type: fiche
matiere: Architectures logicielles à objets
titre: "L'essentiel d'ALO pour l'examen"
moc: "[[MOC Architectures logicielles à objets]]"
examen: 2027-01-27
resume: "UML (classes, relations, multiplicités), SOLID, code smells et refactoring, 14 design patterns et leurs confusions, architectures en couches, client-serveur, MVC, injection de dépendances"
liens: ["[[Réussir l'examen d'ALO]]", "[[Pièges de l'examen d'ALO]]", "[[MOC Architectures logicielles à objets]]"]
tags: [alo, fiche, revision]
---
> [!summary] L'essentiel
> L'examen dure 3 h, sans document, en six parties fixes : QCM (points négatifs), questions de cours (SOLID, pattern / anti-pattern, deux patterns à distinguer), **diagramme de classes**, **refactoring** d'un code, **conception avec un pattern par point d'attention** (chacun nommé sur le schéma) et architecture (client-serveur ou P2P, injection de dépendances). Les points se gagnent avec les relations UML exactes, les principes SOLID nommés, et le bon pattern justifié en une phrase.

## L'examen

![[Réussir l'examen d'ALO]]

## 1. Concepts objet

![[Encapsulation, héritage et polymorphisme]]

## 2. UML

### Classes

![[Représenter une classe en UML]]

### Relations

![[Relations entre classes en UML]]

![[Multiplicités en UML]]

![[Agrégation ou composition]]

![[Classe d'association]]

### Méthode

![[Construire un diagramme de classes à partir d'un énoncé]]

### Diagramme de séquence

![[Diagramme de séquence]]

## 3. Principes de conception

![[Principes SOLID]]

### S — Responsabilité unique

![[Principe de responsabilité unique]]

### O — Ouvert/fermé

![[Principe ouvert-fermé]]

### L — Substitution de Liskov

![[Principe de substitution de Liskov]]

### I — Ségrégation des interfaces

![[Principe de ségrégation des interfaces]]

### D — Inversion des dépendances

![[Principe d'inversion des dépendances]]

### Principes des patrons

![[Principes des patrons GoF]]

![[Privilégier la composition à l'héritage]]

## 4. Code smells et refactoring

![[Code smell]]

![[Refactoring]]

![[Des code smells vers les patterns]]

## 5. Design patterns

![[Design pattern et anti-pattern]]

### Choisir

![[Choisir le bon design pattern]]

![[Confusions fréquentes entre design patterns]]

### Création

![[Pattern Singleton]]

![[Pattern Builder]]

![[Pattern Fabrique]]

![[Pattern Fabrique abstraite]]

### Structure

![[Pattern Composite]]

![[Pattern Décorateur]]

![[Pattern Adaptateur]]

![[Pattern Façade]]

### Comportement

![[Pattern Stratégie]]

![[Pattern État]]

![[Pattern Observateur]]

![[Pattern Visiteur]]

![[Pattern Commande]]

![[Pattern Patron de méthode]]

## 6. Architecture

![[Architecture logicielle]]

![[Architecture en couches]]

![[Client-serveur et pair à pair]]

![[Monolithe et microservices]]

![[Modèle MVC]]

![[Injection de dépendances]]

## Pièges classiques

![[Pièges de l'examen d'ALO]]

## S'entraîner

| Sujet | Contenu | Corrigé |
| --- | --- | --- |
| Examen (`ArchiObjet - examen3_sujet(1).pdf`) | QCM, SOLID, club de sport en UML, ServiceAlerte, festival, architecture | `ArchiObjet - examen3_corrige(1).pdf` |
| Devoir 1 (`ArchiObjet - anneeA_devoir1_sujet.pdf`) | agrégation et composition, multiplicités, SOLID, smells de GestionParc | `ArchiObjet - anneeA_devoir1_corrige_.pdf` |
| Cours (`ArchiObjet - alo - V14.pdf`) | exercices 2.4, 4.5, 5.3.4, 6.6 | solutions 4.6, 5.3.5, 6.7 |
