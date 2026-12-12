---
type: concept
matiere: Architectures logicielles à objets
theme: Design patterns
chapitre: 5
famille: Comportement
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Notifier automatiquement des objets dépendants lors d'un changement : le sujet garde une liste d'observateurs abonnés et les prévient sans connaître leurs classes concrètes"
liens: ["[[Choisir le bon design pattern]]", "[[Modèle MVC]]"]
tags: [alo, concept, design-pattern, hors-cours, revision]
---
**Famille** : comportement.

**Intention** : quand un objet (le **sujet**) change, **prévenir automatiquement** tous les objets qui en dépendent (les **observateurs**), sans que le sujet connaisse leurs classes concrètes.

**Participants**
- `Sujet` : mémorise la **liste des observateurs** ; `abonner(o)`, `desabonner(o)`, et une notification qui appelle chaque observateur après un changement.
- `Observateur` : interface avec une méthode de mise à jour (`statutModifie(colis)`, `update()`).
- `ObservateurConcret` : réagit au changement ; il garde souvent une référence vers le sujet pour le consulter.

**Quand l'utiliser** : des données affichées sous plusieurs formes (feuille de calcul et graphique d'un tableur) ; plusieurs contrôles d'une interface sur les mêmes données.

**Indices dans un énoncé** : des objets à prévenir automatiquement, un suivi en temps réel, une communication découplée.

**Exemple corrigé** : un `Colis` qui instancie lui-même `EmailService`, `SmsService` et `TableauDeBord` et les appelle dans `changerStatut()` viole le DIP, l'OCP (ajouter l'application mobile oblige à modifier `Colis`) et le SRP. Avec Observateur, `Colis` est le sujet et chaque canal est un `ObservateurColis` abonné.

Les classes `java.util.Observable` et `Observer` sont dépréciées depuis Java 9 : on définit sa propre interface.
