---
type: methode
matiere: Évaluation de programmes
theme: Indécidabilité
chapitre: 3
cours: "[[Chapitre 3 - Décidabilité et indécidabilité]]"
resume: "La machine D appliquée à son propre code rend toute réponse de M_HALT fausse"
liens: ["[[Problème de l'arrêt]]", "[[Preuve de l'indécidabilité du langage diagonal]]", "[[Un programme est une donnée]]"]
tags: [evalprog, methode, preuve]
---
La preuve par [[Réduction|réduction]] ramène le [[Problème de l'arrêt|problème de l'arrêt]] au [[Problème de l'acceptation|problème de l'acceptation]]. Il existe une preuve plus directe qui construit explicitement une **contradiction par diagonalisation**.

> [!important] À retenir
> **Preuve directe de l'indécidabilité de l'arrêt :**
> **Hypothèse :** supposons qu'il existe une machine $M_{\mathsf{HALT}}$ qui décide le problème de l'arrêt :
>
> $$M_{\mathsf{HALT}}(\langle M, \omega \rangle) = \begin{cases} \text{accepte} & \text{si } M \text{ s'arrête sur } \omega \\ \text{rejette} & \text{si } M \text{ boucle sur } \omega \end{cases}$$
>
> **Construction de la machine diagonale $D$ :** On construit une machine $D$ qui, sur l'entrée $\langle M \rangle$ (le code d'une machine), procède ainsi :
> 1. Appelle $M_{\mathsf{HALT}}(\langle M, \langle M \rangle \rangle)$ demande si $M$ s'arrête sur *son propre code.*
> 2. Si la réponse est “s'arrête” : $D$ **boucle indéfiniment**.
> 3. Si la réponse est “ne s'arrête pas” : $D$ **s'arrête**.

En pseudocode :

```
Machine D(code_M):
    si M_HALT(code_M, code_M) = "s'arrete":
        boucle infinie
    sinon:
        s'arrete
```

**La contradiction :** Que se passe-t-il quand on exécute $D(\langle D \rangle)$ ; on donne à $D$ son *propre code* ?

- **Si $D$ s'arrête sur $\langle D \rangle$** : alors $M_{\mathsf{HALT}}$ répond “s'arrête”, donc $D$ entre en boucle infinie à l'étape 2. **Contradiction** : $D$ s'arrêterait et ne s'arrêterait pas simultanément.
- **Si $D$ boucle sur $\langle D \rangle$** : alors $M_{\mathsf{HALT}}$ répond “ne s'arrête pas”, donc $D$ s'arrête à l'étape 3. **Contradiction** : $D$ bouclerait et s'arrêterait simultanément.

Dans les deux cas, contradiction. Donc $M_{\mathsf{HALT}}$ n'existe pas. $\square$

> [!question] Quiz rapide
> Quel est le rôle de la machine $D$ dans la preuve directe ?
> - a) Elle prouve que $M_{\mathsf{HALT}}$ s'arrête toujours.
> - b) Elle exhibe une entrée sur laquelle $M_{\mathsf{HALT}}$ donnerait une réponse incorrecte quelle que soit la réponse.
> - c) Elle calcule le langage de l'arrêt.
> - d) Elle montre que toute machine de Turing boucle sur son propre code.

> [!success]- Réponse
> **Réponse : b)**. La machine $D$, appliquée à son propre code, crée un cas où la supposée machine $M_{\mathsf{HALT}}$ ne peut donner aucune réponse correcte : quoi qu'elle réponde, on aboutit à une contradiction.
