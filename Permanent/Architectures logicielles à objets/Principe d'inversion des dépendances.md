---
type: concept
matiere: Architectures logicielles à objets
theme: Principes de conception
chapitre: 4
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Haut et bas niveau dépendent d'abstractions ; dépendre d'interfaces, pas d'implémentations ; on fournit la dépendance de l'extérieur (injection)"
liens: ["[[Principes SOLID]]", "[[Injection de dépendances]]", "[[Architecture en couches]]"]
tags: [alo, concept, hors-cours, revision, piege-qcm]
---
**D de SOLID — Dependency Inversion Principle (DIP)** : les modules de haut niveau ne doivent pas dépendre des modules de bas niveau ; **les deux dépendent d'abstractions**. Autrement dit : **dépendre d'interfaces, pas d'implémentations concrètes**.

**Pourquoi** : on peut changer d'implémentation (passer de MySQL à PostgreSQL, de l'e-mail au SMS) et **tester** en injectant des objets simulés (mocks).

**Violation** : `ServiceNotification` contient `private EmailSender emailSender = new EmailSender();`. Impossible de tester sans envoyer de vrais e-mails, impossible de passer aux SMS sans modifier la classe.

**Correction** : une interface `Notificateur`, des classes `EmailNotificateur` et `SMSNotificateur`, et un `ServiceNotification` qui reçoit son `Notificateur` **par le constructeur**. Fournir la dépendance de l'extérieur au lieu de faire `new` à l'intérieur s'appelle l'**injection de dépendances**.

**Signe à repérer dans un code** : un `new ClasseConcrete()` d'une dépendance technique (envoi, base de données) dans un service métier.
