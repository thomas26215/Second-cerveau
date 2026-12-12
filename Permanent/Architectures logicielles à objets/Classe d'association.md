---
type: concept
matiere: Architectures logicielles à objets
theme: UML
chapitre: 2
cours: "[[Fiche de révision - Architectures logicielles à objets]]"
resume: "Quand une association porte elle-même une information (note, présence) : une classe reliée à l'association par un trait pointillé ; en Java, une classe qui référence les deux classes"
liens: ["[[Relations entre classes en UML]]", "[[Construire un diagramme de classes à partir d'un énoncé]]"]
tags: [alo, concept, hors-cours, revision]
---
Quand une **association porte elle-même des informations**, on utilise une **classe d'association**, reliée à l'association par un **trait pointillé**.

**Exemple** : la note d'un étudiant à un cours n'appartient ni à l'étudiant (il a plusieurs notes) ni au cours (il a plusieurs étudiants) : elle appartient **au lien** entre les deux. De même, la **présence** d'un membre à une séance.

En Java, la classe d'association devient une **classe ordinaire** qui référence les deux classes associées :

```java
public class Inscription {
    private final Etudiant etudiant;
    private final Cours cours;
    private LocalDate date;
    private double note;
}
```

À l'examen, on accepte aussi une classe ordinaire associée aux deux classes, **à condition d'expliquer** qu'une association simple ne peut pas porter l'attribut.
