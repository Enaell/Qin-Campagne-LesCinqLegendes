---
tags:
  - qin
  - règles
  - test
statut: actif
type: regle
public: joueurs
---

# Difficulté et résolution des tests

Cette note décrit la procédure générale de résolution des [[_Tests]].

Notes liées :

- [[02 - Matériel et decks Yi Jing]]
- [[03 - Main des joueurs récupération et mulligan]]
- [[05 - Critiques et deck de Risque]]
- [[06 - Chi Taos techniques alchimie et magie]]
- [[07 - Tests en opposition]]

---

## Difficulté apparente

Lorsqu'un [[_Tests]] est nécessaire, le MJ annonce d'abord la difficulté apparente de l'action.

Cette difficulté correspond à ce que le personnage peut raisonnablement estimer avant d'agir.

| Difficulté apparente | Base |
| -------------------- | ---: |
| Immanquable          |    0 |
| Facile               |    2 |
| Moyen                |    4 |
| Difficile            |    6 |
| Très difficile       |    8 |
| Héroïque             |   10 |
| Légendaire           |   12 |

Le MJ peut adapter cette échelle si nécessaire, mais elle doit rester simple et visible pour les joueurs.

La difficulté annoncée n'est pas encore la difficulté finale. Elle représente seulement l'estimation initiale de l'obstacle.

La difficulté finale sera obtenue en ajoutant la carte MJ à cette base.

---

## Difficulté cachée

Dans certaines situations rares, le personnage peut n'avoir aucune idée fiable de la difficulté réelle de l'action.

Dans ce cas, le MJ peut choisir de ne pas annoncer la difficulté apparente avant que le joueur choisisse sa carte.

La séquence devient alors :

1. Le MJ annonce qu'il s'agit d'un [[_Tests]] à difficulté cachée.
2. Le joueur choisit une carte de sa main, ou décide de ne pas jouer de carte.
3. Le MJ révèle la difficulté apparente.
4. Le MJ révèle ensuite une carte du deck MJ.
5. On résout le [[_Tests]] normalement.

Cette mécanique est optionnelle.

Elle ne doit être utilisée que dans de rares occasions, lorsque l'incertitude est légitime et apporte quelque chose à la narration.

Exemples de situations adaptées :

- évaluer la sincérité d'un ministre manipulateur ;
- traverser un pont dont la fragilité est invisible ;
- accomplir un rituel dont le personnage ne comprend pas encore les forces en présence ;
- affronter une créature inconnue ;
- tenter de déchiffrer un présage ambigu ;
- s'introduire dans un lieu dont les défenses sont dissimulées ;
- négocier avec un esprit, un démon ou une puissance surnaturelle.

La difficulté cachée ne doit pas être utilisée pour piéger les joueurs gratuitement.

Elle sert à traduire une ignorance réelle du personnage, pas à retirer aux joueurs la possibilité de faire des choix intéressants.

---

## Résolution d'un test

La résolution d'un [[_Tests]] suit toujours cette séquence :

1. Le MJ annonce la difficulté apparente.
2. Le joueur choisit une carte de sa main, ou décide de ne pas jouer de carte.
3. Le MJ révèle une carte du deck MJ.
4. La valeur de la carte MJ est ajoutée à la difficulté apparente.
5. Le joueur calcule son score.
6. On compare le score du joueur à la difficulté finale.
7. Le joueur peut ensuite, s'il le souhaite, tirer une carte Risque.

Formules :

```text
Score du PJ = [[_🪷Aspects]] + Compétence + carte PJ
Difficulté finale = difficulté apparente + carte MJ
```

Si le score du PJ est supérieur ou égal à la difficulté finale, l'action réussit.

Si le score du PJ est inférieur à la difficulté finale, l'action échoue.

Après le résultat initial, le joueur peut choisir de tirer une carte Risque. Voir [[05 - Critiques et deck de Risque]].

---

## Exemple de test

Un personnage tente d'escalader un mur.

Le MJ estime que le mur est difficile à franchir et annonce :

```text
Difficulté difficile : base 6
```

Le personnage utilise :

```text
[[💧Eau]] 3 + Acrobatie 2
```

Son score de base est donc de 5.

Le joueur choisit de jouer une carte de valeur 3.

Son score devient :

```text
3 + 2 + 3 = 8
```

Le MJ révèle ensuite une carte MJ de valeur 2.

La difficulté finale est donc :

```text
6 + 2 = 8
```

Le score du personnage atteint la difficulté finale. L'action réussit.

Le personnage escalade le mur.

---

## Refaire un test

Certains dons et pouvoirs permettent de refaire un test et de garder le résultat préféré. Avec les cartes :

1. le joueur pioche une nouvelle carte ;
2. il joue la carte de son choix (déjà en main ou nouvellement piochée), dont le résultat remplace le précédent ;
3. ou il défausse une carte et garde le score précédent.

La taille de la main ne change donc pas.

---

## Réussite automatique

Si le score fixe d'un personnage est déjà supérieur ou égal à la difficulté maximale possible, il réussit automatiquement sans jouer de carte.

Le score fixe correspond à :

```text
[[_🪷Aspects]] + Compétence
```

Comme la carte MJ peut aller de 1 à 6, les seuils d'auto-réussite sont les suivants :

| Difficulté apparente | Base | Difficulté maximale possible | Auto-réussite si [[_🪷Aspects]] + Compétence atteint |
| -------------------- | ---: | ---------------------------: | ---------------------------------------------------: |
| Immanquable          |    0 |                            6 |                                                    6 |
| Facile               |    2 |                            8 |                                                    8 |
| Moyen                |    4 |                           10 |                                                   10 |
| Difficile            |    6 |                           12 |                                                   12 |
| Très Difficile       |    8 |                           14 |                                                   14 |
| Héroïque             |   10 |                           16 |                                                   16 |
| Légendaire           |   12 |                           18 |                                                   18 |

> Exemple : un personnage avec [[⚙️Métal]] 4 et Sabre 4 possède un score fixe de 8. Il réussit automatiquement les [[_Tests]] faciles liés au sabre, car même la difficulté maximale d'un [[_Tests]] facile est de 8.

Cette règle permet de préserver l'héroïsme des personnages : un expert ne doit pas risquer l'échec sur une action ordinaire.

---

## Ne pas jouer de carte

Un joueur peut décider de ne pas jouer de carte lors d'un [[_Tests]].

Dans ce cas, son score est simplement :

```text
[[_🪷Aspects]] + Compétence
```

Cette option permet d'économiser ses cartes pour des moments plus importants.

Elle représente le fait que le personnage accomplit l'action sans mobiliser d'effort particulier.

> Exemple : un maître guerrier peut vaincre un garde médiocre sans dépenser de carte, mais devra engager davantage de concentration face à un champion, un démon ou une situation dangereuse.
