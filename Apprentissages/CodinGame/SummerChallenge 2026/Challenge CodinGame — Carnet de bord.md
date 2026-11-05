## Jour 1 — Première partie

Aujourd'hui, je me lance dans mon **premier challenge CodinGame**.

Je découvre rapidement un fonctionnement que je ne connaissais pas : les **ligues**. Plutôt que de devoir résoudre directement un problème complexe, le challenge commence avec une version simplifiée avant d'ajouter progressivement de nouvelles difficultés.

Ça me plaît bien : je décide de commencer simplement et de voir jusqu'où cette première approche peut m'emmener.

### Comprendre le challenge

Le principe est finalement assez simple pour cette première ligue : **relier deux villes entre elles grâce à une liaison ferroviaire**.

Si la liaison est correctement construite, **je gagne immédiatement la partie**.

Le jeu se déroule sur une grille, avec différentes cases de terrain et un nombre limité de points de construction à chaque tour. Mais à ce stade, je comprends surtout une chose : **mon objectif est de réussir à relier les deux villes demandées**.

### Première étape : comprendre les données

Je commence par lire le protocole et le code fourni. Le programme reçoit énormément d'informations sur la carte, mais pour cette première ligue, je n'ai pas besoin de tout exploiter.

Je remarque surtout que les villes sont fournies sous forme de plusieurs informations séparées : un identifiant, des coordonnées et les connexions qu'elles souhaitent établir.

Plutôt que de manipuler toutes ces informations séparément, je décide de créer une classe `City`.

L'idée est de **regrouper dans un même objet tout ce qui décrit une ville**. Je peux ainsi créer une ville avec son `townId`, ses coordonnées `x` et `y`, ainsi que sa liste de `desiredConnections`.

Cela rend ensuite le code beaucoup plus lisible : au lieu de jongler avec plusieurs variables, je peux simplement manipuler un objet `City` et accéder à ses propriétés.

Je rencontre rapidement ma première erreur avec `desiredConnections`. Les connexions arrivent sous forme de texte (`"1,2,4"`), que je dois transformer en liste d'entiersx.

Puis je découvre le cas particulier `"x"` : une ville sans connexion souhaitée. Une petite erreur de parsing plus tard, je comprends qu'il faut traiter ce cas avant d'utiliser `int.parse`.

### Comment stocker mes villes ?

Maintenant que j'ai mes objets `City`, il faut les stocker quelque part.

Je commence naturellement avec une `List<City>`. C'est simple et suffisant pour parcourir toutes mes villes.

Mais je rencontre rapidement un problème : les villes sont identifiées par un `townId`, et je dois régulièrement retrouver une ville à partir de cet identifiant.

Avec une `List`, je dois parcourir les éléments pour trouver la bonne ville. Ce n'est pas très pratique, surtout que l'identifiant de la ville n'est pas forcément son index dans la liste.

Je passe donc à une `Map<int, City>`.

La clé correspond au `townId` et la valeur à l'objet `City`. Je peux ainsi retrouver directement une ville grâce à son identifiant.

Cette étape me fait comprendre quelque chose d'important : **le choix d'une structure de données dépend de la manière dont on va utiliser les données**.

### Premier `AUTOPLACE`

Une fois les villes correctement récupérées et organisées, je cherche une première connexion à construire.

Je découvre alors `AUTOPLACE`, qui permet de laisser le jeu chercher automatiquement le chemin le moins coûteux entre deux villes.

Premier test :

```text
AUTOPLACE 26 18 15 1
```

Ça fonctionne... jusqu'à ce que le jeu m'annonce :

```text
Autobuild interrupted: not enough track points
```

Le chemin est donc trop long pour être construit en un seul tour.

Pour l'instant, je décide de **ne pas chercher immédiatement à résoudre ce problème**. Je veux d'abord comprendre comment le jeu fonctionne et voir si cette gestion sera réellement nécessaire pour la première ligue.

### Un peu d'aide, mais pas la solution

J'utilise ChatGPT dans un autre terminal, mais uniquement comme **support technique**.

Je m'en sers pour comprendre Dart, mes erreurs et certaines notions que je ne maîtrise pas encore complètement. Je ne lui demande pas de résoudre le challenge.

L'objectif reste que **la réflexion et la stratégie viennent de moi**.

### Bilan

Pour une première journée, j'ai surtout découvert une nouvelle manière de programmer.

Je dois non seulement écrire du code, mais aussi **observer le comportement du jeu, tester des hypothèses et adapter progressivement ma stratégie**.

Je termine cette première session avec une première version fonctionnelle et surtout beaucoup de questions pour la suite.

> 	**À suivre : réussir à faire fonctionner cette première approche et découvrir ce que la prochaine ligue va réellement me demander.**


## Jour 2 — Détruire, puis construire

Deuxième session. J'ai réussi la ligue 1 hier, et le jeu m'a ouvert la ligue 2.

Première surprise : **on garde son code d'une ligue à l'autre**. Je pensais repartir de zéro, mais non, je reprends exactement le programme que j'avais laissé. C'est pratique, mais mon code de la veille était un peu bricolé, avec des restes qui ne servaient plus. Je décide donc de commencer par **un petit nettoyage**, pour repartir sur une base propre et sans erreur.

### Le nettoyage

En relançant mon programme, je tombe sur un plantage. En cherchant, je comprends que le code de base essayait de lire une information qui n'existe pas dans les données reçues. Chaque case de la carte n'est décrite que par deux valeurs, et le code en demandait une troisième. Le programme s'arrêtait avant même de commencer à jouer.

J'en profite pour ranger mes données proprement. Je sépare :

- ce qui ne change jamais (la carte, les terrains, les villes), lu une seule fois au début ;
- ce qui change à chaque tour (les rails posés, l'état des régions).

Une fois cette base saine en place, je peux enfin réfléchir à la ligue 2.

### La ligue 2 : détruire un rail

Le but change complètement. En ligue 1, je gagnais en construisant. En ligue 2, je gagne en **détruisant un rail du boss**.

Pour ça, une nouvelle action : `DISRUPT`. Elle rend une région instable. Quand une région devient trop instable, elle est effacée, et tous les rails qu'elle contient disparaissent.

Je remarque vite un point qui simplifie tout : **je ne pose aucun rail moi-même**. Donc tous les rails de la carte sont au boss. Il me suffit de repérer une région qui contient un rail, et de la perturber jusqu'à ce qu'elle soit effacée.

Ma stratégie tient en trois idées : **trouver une région avec un rail, la garder comme cible, la perturber à chaque tour**.

Le point important, c'est de **garder la même cible**. Je n'ai qu'une perturbation par tour. Si je change de région à chaque fois, je rends plein de régions un peu instables sans jamais en détruire aucune. Il faut donc taper toujours au même endroit jusqu'au bout. Pour ça, je déclare ma cible **avant** la boucle de jeu, pour qu'elle reste en mémoire d'un tour à l'autre.

### Les petites erreurs

La logique est simple, mais je passe pas mal de temps sur des erreurs bêtes.

Un caractère oublié en fin de ligne casse tout mon programme d'un coup. Une variable que j'avais oublié d'initialiser. Et surtout, un test mal écrit qui repérait les cases **vides** au lieu des cases avec un rail : mon programme ciblait donc une région où il n'y avait rien.

Je bute aussi sur une règle du jeu que j'avais mal comprise : **le programme ne doit écrire qu'une seule ligne par tour**. J'en écrivais deux (mon action, plus un message de debug), et ça déréglait tout. Une fois ces points corrigés, ma soumission bat le boss sans problème. **Ligue 2 validée.**

### La ligue 3 : marquer des points

Le jeu m'ouvre la ligue 3, et là encore l'objectif change. Fini de gagner d'un seul coup : maintenant, il faut **marquer plus de points que le boss sur 100 tours**.

Je prends le temps de bien comprendre comment on gagne des points, parce que tout va découler de là :

- Chaque ville veut se relier à certaines autres villes.
- Si je construis un chemin de rails entre deux villes qui veulent se connecter, ce chemin devient « actif ».
- À chaque tour, chaque rail que je possède sur un chemin actif me rapporte **1 point**.

Le mot clé, c'est **à chaque tour**. Un chemin terminé tôt rapporte des points pendant tout le reste de la partie. Donc plus je relie des villes tôt, plus je marque.

De là, je tire ma stratégie de départ : **relier en priorité les villes les plus proches**. Elles demandent moins de rails, donc je les termine plus vite, et je commence à marquer plus tôt. Pour trier mes paires de villes de la plus proche à la plus lointaine, je compte simplement la distance entre elles (l'écart horizontal plus l'écart vertical). C'est une approximation, mais elle suffit pour commencer.

Côté construction, je compte m'appuyer sur `AUTOPLACE`, une action qui trouve toute seule le chemin le moins cher entre deux villes. Ça m'évite d'écrire tout de suite mon propre calcul de chemin. Deux limites à garder en tête : je n'ai que **3 points de construction par tour**, donc un long chemin se fait en plusieurs tours ; et je ne peux lancer **qu'un seul `AUTOPLACE` par tour**.

### Construire les paires de villes

Je passe à la pratique. D'abord, une petite fonction pour calculer la distance entre deux villes (l'écart en X plus l'écart en Y). Ensuite, je crée une classe `Connection` : elle représente **une paire de villes à relier**, avec une ville de départ, une ville d'arrivée, et le coût (la distance).

Je parcours ensuite toutes mes villes. Pour chacune, je regarde ses connexions souhaitées, et je crée une `Connection` pour chaque paire. Petit piège rencontré : les connexions souhaitées sont stockées sous forme d'identifiants, pas d'objets ville. Je dois donc retrouver la ville correspondante dans ma liste avant de créer la paire.

Une fois ma liste de paires prête, je la **trie par coût croissant**. Comme ça, la paire la plus proche est toujours en tête, et je n'ai jamais à re-chercher la moins coûteuse : je lis simplement dans l'ordre.

### Savoir ce qui est déjà relié

Il me manque une chose essentielle : **savoir quand une paire est terminée**, pour passer à la suivante. Sinon, mon programme resterait bloqué à construire la première paire toute la partie.

Le jeu me donne l'information, mais éparpillée : chaque case me dit à quelles connexions actives elle appartient. Je décide donc de tout rassembler dans un **ensemble** (un `Set`), une structure qui garde des valeurs uniques sans doublons. À chaque tour, en lisant les cases, je récupère toutes les paires reliées et je les mets dedans.

Ensuite, j'écris une fonction qui parcourt ma liste triée et me renvoie **la première paire pas encore reliée**. Comme la liste est triée par coût, c'est automatiquement la moins coûteuse qu'il me reste à faire. Petit détail auquel je fais attention : une paire peut être écrite dans les deux sens (« 0-1 » ou « 1-0 »), donc je teste les deux pour ne pas croire à tort qu'une connexion n'est pas faite.

Enfin, je change mon action de tour : au lieu du `DISRUPT` de la ligue 2, je lance un `AUTOPLACE` vers la première paire non reliée. Et s'il n'y a plus rien à faire, j'attends.

### Premier affrontement : la défaite

Je lance ma soumission contre le boss. Résultat : **je perds nettement, environ 9000 points contre 14000 pour lui.**

Bonne nouvelle : mon programme marque bien des points, donc la construction fonctionne. Mauvaise nouvelle : je marque beaucoup moins vite que le boss.

### Comprendre pourquoi je perds

Je regarde la partie dans le visualiseur, et l'image est parlante. Le boss a **quadrillé toute la carte** de longues lignes, alors que moi je n'ai que quelques petits bouts éparpillés. Et surtout, une grande partie de la carte est devenue **noire** : ce sont les régions effacées.

Je comprends alors ce qui se passe : **le boss ne fait pas que construire, il m'attaque.** Il perturbe et efface les régions par lesquelles passent mes chemins. Je construis patiemment une connexion sur plusieurs tours, et il la casse. Pire : une région effacée devient **définitivement impraticable**. Mon chemin doit alors la contourner, ce qui le rend plus long et plus cher. Je passe la partie à reconstruire ce qu'il détruit.

### Les prises de conscience

Cette défaite me fait comprendre plusieurs choses importantes que j'avais loupées.

**Construire et perturber sont deux actions séparées.** Je connaissais déjà la perturbation, je m'en étais servi pour gagner la ligue 2. Mais je réalise seulement maintenant qu'elle est **indépendante de la construction** : j'ai 3 points de construction **et** 1 point de perturbation par tour, et les deux ne se prennent pas sur le même budget. Je peux donc construire **et** perturber dans le même tour, sur la même ligne. Or depuis le début de la ligue 3, je n'utilise plus du tout ma perturbation : je la jette à la poubelle à chaque tour. C'est une ressource gratuite que je gaspille.

**Mes points doivent être répartis, pas concentrés.** Le boss ne peut effacer qu'une région à la fois, et ça lui coûte plusieurs tours. Si tous mes points dépendent d'une seule grande ligne, il me ruine en la cassant. Mais si j'ai plusieurs petites connexions dans des régions différentes, il ne peut en casser qu'une pendant que les autres continuent de rapporter. Répartir, c'est devenir résistant.

**Fuir ne sert à rien.** Je me suis demandé s'il valait mieux reconstruire au même endroit ou aller ailleurs quand le boss casse une ligne. Mais s'il me suit, changer d'endroit ne change rien : il cassera aussi le nouveau. Le problème n'est pas _où_ je construis, c'est que le boss a l'initiative. La vraie réponse, c'est de lui **riposter** pour qu'il ait lui aussi ses lignes à défendre.

**Reconstruire ou contourner, c'est un vrai calcul.** Comme je gagne un point par rail sur un chemin, un chemin plus long avec plus de mes rails rapporte **plus par tour**. Contourner une zone morte peut donc rapporter davantage. Mais un chemin plus long met plus de tours à se construire, pendant lesquels il ne rapporte rien, et offre plus de régions à attaquer au boss. C'est un arbitrage entre « court et rapide » et « long et rentable », qui dépend du nombre de tours restants. Limite importante : `AUTOPLACE` choisit toujours le chemin le moins cher, donc je ne contrôle pas vraiment ce tracé. Pour l'exploiter, il me faudrait un jour écrire mon propre calcul de chemin.

**Éviter les zones fragiles.** Autre idée notée pour plus tard : ne pas construire dans une région déjà instable, car le boss peut l'effacer facilement et détruire mon travail. Mais là encore, `AUTOPLACE` ne me laisse pas choisir mon tracé, donc cette idée attendra mon propre calcul de chemin.

### Bilan

Grosse journée. J'ai fini la ligue 2 en gagnant en rigueur, puis attaqué la ligue 3 en construisant une vraie logique : liste de paires, tri par coût, détection des connexions terminées, construction automatique.

Ma première version perd, mais la défaite est riche d'enseignements. J'ai compris que ce jeu n'est pas qu'une course à la construction : c'est un rapport de forces. Je peux construire **et** attaquer en même temps, et c'est justement cette attaque — la riposte — que j'ai complètement négligée jusqu'ici.

> **À suivre : ajouter la riposte. Utiliser mon point de perturbation à chaque tour pour effacer les grandes lignes du boss, et reprendre l'initiative au lieu de la subir.**


## Jour 3 — Préparer la riposte

Après la défaite d'hier, le plan est clair : je dois **riposter**. Jusqu'ici je construisais sagement mes lignes pendant que le boss les détruisait, sans jamais me défendre. Or j'ai réalisé une chose importante à la fin du Jour 2 : **construire et perturber sont deux actions indépendantes**. J'ai 3 points de construction **et** 1 point de perturbation par tour, et les deux ne se prennent pas sur le même budget. Concrètement, ça veut dire que je peux émettre les deux sur la même ligne :

```
AUTOPLACE 5 3 8 7;DISRUPT 12
```

Mon point de perturbation, que je jetais chaque tour, va enfin servir à effacer les grandes lignes du boss. Mais avant de choisir intelligemment **quelle** région effacer, il me faut de l'information. Toute la journée sert à la construire.

### Compter les rails de chaque camp

L'idée de base : effacer une région ne vaut le coup que si le boss y perd **plus** de points que moi. Or, dans ce jeu, chaque rail que je possède sur un chemin actif me rapporte 1 point par tour. Il me faut donc savoir, pour chaque connexion, combien de rails m'appartiennent et combien appartiennent au boss.

J'ajoute deux compteurs à ma classe `Connection` :

```dart
class Connection {
  City from;
  City to;
  int cost;
  int playerRails = 0;   // mes rails sur ce chemin
  int foeRails = 0;      // ceux du boss
  Connection(this.from, this.to, this.cost);
}
```

Point important : contrairement à `cost` (fixe, calculé une fois), ces deux compteurs sont **dynamiques** — les rails se posent au fil de la partie. Je dois donc les remettre à zéro au début de chaque tour, avant de relire la carte :

```dart
for (Connection connection in connections) {
  connection.playerRails = 0;
  connection.foeRails = 0;
}
```

### L'annuaire : retrouver une connexion sans tout parcourir

Là, je rencontre un vrai apprentissage. Quand je lis une case, le jeu me donne le champ `partOfActiveConnections`, par exemple la chaîne `"0-1"`. Je veux ajouter un rail au compteur de cette connexion. Mais mes connexions sont dans une **liste** : pour retrouver « la connexion 0-1 », je devrais parcourir toute la liste à chaque case. Sur des centaines de cases, c'est lourd et inutile.

La solution, c'est une **map utilisée comme un annuaire** : une correspondance directe entre une clé texte et un objet.

```dart
Map<String, Connection> connectionsByKey = {};
for (Connection connection in connections) {
  connectionsByKey["${connection.from.townId}-${connection.to.townId}"] = connection;
  connectionsByKey["${connection.to.townId}-${connection.from.townId}"] = connection;
}
```

Ensuite, `connectionsByKey["0-1"]` me rend **directement** l'objet `Connection`, sans aucune boucle. C'est comme un répertoire téléphonique : au lieu de lire tous les noms un par un, je vais droit à la bonne entrée.

Deux détails que je note :

- j'enregistre chaque connexion sous ses **deux sens** (`"0-1"` et `"1-0"`), parce que je ne sais pas d'avance dans quel ordre le jeu écrira la paire. Les deux clés pointent vers le **même** objet, donc peu importe par laquelle je passe pour incrémenter.
- je construis cet annuaire **une seule fois**, juste après avoir trié mes connexions : les objets ne changent pas, seuls leurs compteurs évolueront.

Cette idée — _choisir la structure selon la façon dont on va s'en servir_ — commence vraiment à rentrer. Une **liste** pour parcourir dans l'ordre (mes paires triées par coût), un **annuaire** pour retrouver d'un coup (clé → connexion).

### Remplir les compteurs pendant la lecture

Une fois l'annuaire prêt, je complète ma lecture des cases. Pour chaque case qui appartient à une connexion active, je récupère la connexion via l'annuaire, puis j'incrémente le bon compteur selon le propriétaire du rail :

```dart
if (tokens[3] != "x") {
  for (String key in tokens[3].split(',')) {
    activeKeys.add(key);

    Connection? c = connectionsByKey[key];
    if (c != null) {
      if (trackOwner[y][x] == myId)  c.playerRails += 1;
      if (trackOwner[y][x] == foeId) c.foeRails += 1;
    }
  }
}
```

Le test `c != null` est nécessaire : une case peut porter une connexion que le boss cherche mais que moi je ne vise pas — elle n'est alors pas dans mon annuaire. Le rail neutre (propriétaire `2`) n'est compté pour personne, ce qui est correct.

### Regrouper par région

Dernier morceau de la journée, et le plus subtil. Ce que j'efface, ce n'est pas une connexion, c'est une **région**. Et effacer une région casse **toutes** les connexions qui la traversent, pas seulement les rails qu'elle contient. Un raisonnement « rails dans la région » sous-estimerait donc l'impact : il faut raisonner « connexions qui passent par la région ».

Il me faut, pour chaque région, l'ensemble des connexions qui la traversent. Je construis cette structure pendant la même lecture :

```dart
Map<int, Set<String>> regionConnections = {};
// ... dans la boucle, pour chaque case active :
int regionId = regionGrid[y][x];
regionConnections.putIfAbsent(regionId, () => {});
regionConnections[regionId]!.add(key);
```

`putIfAbsent` crée un `Set` vide la première fois qu'on rencontre une région, puis on y ajoute la connexion. Le `Set` gère les doublons tout seul : si une connexion traverse 5 cases de la même région, elle n'y figure qu'une fois.

### Deux fonctions pour choisir

Je décide de séparer proprement le travail en deux fonctions plutôt qu'un gros bloc.

La première calcule, pour **une** région (donnée sous forme de ses connexions), le gain de l'effacer : les rails du boss perdus, moins les miens.

```dart
int getRegionDisruptGain(Set<String> keys, Map<String, Connection> connectionsByKey) {
  int playerScore = 0;
  int foeScore = 0;
  for (String key in keys) {
    playerScore += connectionsByKey[key]!.playerRails;
    foeScore    += connectionsByKey[key]!.foeRails;
  }
  return foeScore - playerScore;   // positif = intéressant à effacer
}
```

La seconde parcourt **toutes** les régions, appelle la première pour chacune, et garde celle au meilleur gain :

```dart
int? getBestRegionToDisrupt(...) {
  int? bestRegion;
  int bestScore = 0;
  regionConnections.forEach((regionId, keys) {
    int gain = getRegionDisruptGain(keys, connectionsByKey);
    if (gain > bestScore) {
      bestScore = gain;
      bestRegion = regionId;
    }
  });
  return bestRegion;   // null si aucune région n'a un gain positif
}
```

Ce découpage me plaît : la fonction principale se lit d'un coup d'œil (« pour chaque région, calcule le gain, garde le meilleur »), et tout le détail est isolé dans la première. Si je veux changer ma façon de calculer, je ne touche qu'à un seul endroit.

### Bilan

Grosse journée de préparation, sans encore voir le résultat en jeu. Je n'ai pas touché à mon action de tour : j'ai construit tous les outils qui me permettront, demain, de décider **quelle région effacer**. Compteurs de rails par connexion, annuaire clé → connexion, regroupement région → connexions, et les deux fonctions de choix : tout est en place.

> **À suivre : brancher tout ça dans mon action de tour, et enfin tester la riposte contre le boss.**

## Jour 4 — La riposte à l'épreuve

Aujourd'hui, je branche tout ce que j'ai préparé hier. L'action d'un tour combine désormais construction **et** perturbation sur une seule ligne. Je compose la chaîne au fur et à mesure :

```dart
Connection? target = getFirstNonActiveConnection(connections, activeKeys);
int? regionToDisrupt = getBestRegionToDisrupt(...);

String action = "";
if (target != null) {
  action = "AUTOPLACE ${target.from.x} ${target.from.y} ${target.to.x} ${target.to.y}";
}
if (regionToDisrupt != null) {
  if (action != "") action += ";";
  action += "DISRUPT $regionToDisrupt";
}
if (action == "") action = "WAIT";
print(action);
```

### Les premiers refus

Premier test, première surprise : le jeu répond « impossible d'effacer cette région, elle contient une ville ». J'avais raté une règle : **les régions qui contiennent une ville ne peuvent pas être perturbées**. Ma fonction proposait donc des cibles interdites.

Je corrige en repérant, dès l'initialisation, toutes les régions qui abritent une ville :

```dart
Set<int> townRegions = {};
for (City city in cities.values) {
  townRegions.add(regionGrid[city.y][city.x]);
}
```

Puis je passe cet ensemble à ma fonction de choix, qui saute ces régions (`if (townRegions.contains(regionId)) return;`). J'en profite pour exclure aussi les régions **déjà effacées**, qu'on ne peut pas perturber non plus.

### Le vrai problème : je change de cible tout le temps

En regardant tourner le bot, je comprends une erreur plus profonde — la même qu'en ligue 2, en fait. Effacer une région demande **4 perturbations sur la même région** (instabilité 0 → 4). Or ma fonction recalculait la meilleure cible **à chaque tour**, et cette cible changeait sans arrêt. Résultat : je montais plein de régions à 1 ou 2, sans jamais en finir aucune.

La solution est la même qu'en ligue 2 : **verrouiller une cible** et la marteler jusqu'à l'effacement. Je déclare donc une cible de perturbation **avant** la boucle, pour qu'elle survive d'un tour à l'autre :

```dart
int disruptTarget = -1;   // avant la game loop
```

Et chaque tour, je ne change de cible que si l'actuelle n'est plus valable (effacée, ou devenue inutile) :

```dart
bool targetStillValid = disruptTarget != -1
    && !inkedRegions.contains(disruptTarget)
    && regionConnections.containsKey(disruptTarget)
    && getRegionDisruptGain(regionConnections[disruptTarget]!, connectionsByKey) > 0;

if (!targetStillValid) {
  disruptTarget = getBestRegionToDisrupt(...) ?? -1;
}
```

J'ajoute aussi une règle dans le choix : à gain égal, je préfère une région déjà bien instable, car elle sera plus rapide à effacer. Une région à instabilité 3 se termine en 1 tour au lieu de 4.

### Le mode debug

Pour comprendre ce que fait vraiment mon bot, j'ajoute un `MESSAGE` affiché dans le visualiseur à chaque tour : mon score, celui du boss, la paire que je construis, la région que je perturbe.

```dart
action += ";MESSAGE moi=$myScore boss=$foeScore "
    "build=${target != null ? "${target.from.townId}-${target.to.townId}" : "-"} "
    "disrupt=$disruptTarget";
```

C'est un réflexe que je garde de la ligue 2 : plutôt que de deviner, je fais parler mon programme.

### L'analyse des logs : une victoire… bancale

Le verdict tombe : **je gagne, 2430 à 2037 !** Première victoire de la ligue 3. Mais en lisant les logs de près, je déchante, parce que cette victoire tient surtout à un coup de chance.

Je trace l'évolution du score grâce à mon message de debug :

- tour 8 : moi 92, boss 67
- tour 13 : moi 151, boss 134
- tour 14 : moi 174, boss 254 — le boss passe devant
- tour 38 : moi 2094, boss 1849 — je repasse devant et je creuse l'écart
- tour 53 → 100 : moi **2430**, boss qui grimpe encore un peu puis stagne

Deux problèmes sautent aux yeux :

**Mon bot se fige.** À partir du tour 53 environ, `moi=2430` ne bouge plus jusqu'à la fin, et le message affiche en boucle `build=4-3` avec la même commande `AUTOPLACE 19 7 16 6`. Je suis **bloqué sur la paire 4-3**, dont le chemin est barré (sans doute par des régions effacées), et que je n'arrive jamais à terminer. Comme `getFirstNonActiveConnection` renvoie toujours la **première** paire non reliée, je m'acharne dessus à l'infini sans jamais essayer les autres. Pendant près de 47 tours, je ne marque presque plus rien. Ce qui me sauve, c'est l'avance prise plus tôt : le boss n'a pas eu le temps de me rattraper.

**Ma riposte ne se déclenche presque jamais.** Sur la grande majorité des tours, le message affiche `disrupt=-1` : ma fonction ne trouve pas de région rentable. Tout le travail d'hier ne sert donc quasiment pas dans cette partie — c'est ma construction du début qui a tout fait. Il faudra comprendre pourquoi : soit ma condition `gain > 0` est trop stricte, soit mes connexions et celles du boss se croisent trop rarement pour qu'une région commune soit rentable à effacer.

### Prise de conscience

Le gros défaut, c'est **l'acharnement**. Quand une paire est infaisable (chemin bloqué), mon bot s'entête et gâche des dizaines de tours. La logique « toujours la première paire non reliée » est trop rigide : il faudrait détecter qu'une paire n'avance plus et passer à la suivante. C'est clairement la prochaine amélioration, et la plus rentable — récupérer ces tours morts changerait complètement mes parties.

### Bilan

Première victoire en ligue 3, mais je ne me fais pas d'illusions : elle est fragile. J'ai gagné grâce à un bon début, pas grâce à une stratégie solide. Mon bot a deux gros trous : il se bloque sur les paires impossibles, et sa riposte se déclenche trop rarement.

La bonne nouvelle, c'est que je sais exactement quoi regarder, parce que mon mode debug me montre tout : le score tour par tour, la paire en construction, la cible de perturbation. Je ne devine plus, je lis.

> **À suivre : empêcher mon bot de s'acharner sur une paire infaisable (passer à la suivante quand une construction n'avance plus), et comprendre pourquoi ma riposte reste si souvent silencieuse.**