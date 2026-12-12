---
type: methode
matiere: Architectures logicielles à objets
theme: Examen
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "3 h sans document, 6 parties : QCM 3, cours 3, UML 4, refactoring 3, conception avec patterns 5, architecture 2 ; QCM à points négatifs, pattern non nommé = 0"
liens: ["[[Pièges de l'examen d'ALO]]", "[[Choisir le bon design pattern]]"]
tags: [alo, methode, hors-cours, revision]
---
**Format** : 3 heures, documents et machines interdits, noté sur 20.

| Partie | Points | Ce qui est demandé |
| --- | --- | --- |
| 1. QCM | 3 | 6 questions à 0,5. Une ou plusieurs réponses (le nombre est indiqué). Mauvaise réponse ou réponse incomplète : **−0,25** ; pas de réponse : 0 ; la partie ne descend pas sous 0 |
| 2. Questions de cours | 3 | Expliquer deux lettres de SOLID avec un exemple de violation, définir pattern et anti-pattern, comparer deux patterns proches |
| 3. Modélisation UML | 4 | Diagramme de classes à partir d'un énoncé : composition, héritage, multiplicités, classe d'association |
| 4. Refactoring | 3 | Relever les problèmes d'un code (principes violés, code smells), puis écrire le code corrigé |
| 5. Conception avec patterns | 5 | Diagramme de classes qui utilise un pattern par point d'attention de l'énoncé |
| 6. Architecture | 2 | Client-serveur ou pair à pair, injection de dépendances |

**Règles qui coûtent cher**
- Au QCM, **ne pas répondre** quand on hésite : une réponse fausse ou incomplète enlève 0,25.
- En conception, **chaque pattern doit être nommé sur le schéma** : un pattern non nommé ne rapporte aucun point. Toute explication écrite est lue et compte.
- En refactoring, la correction ne porte que sur les problèmes **relevés** : relever d'abord au moins trois problèmes en nommant le principe violé (DIP, OCP, SRP) ou le smell (nombres magiques, switch sur un type).
- En conception, des points vont aux **notions objet** (interfaces, héritage, composition) et à la **cohérence globale**, pas seulement aux patterns.
