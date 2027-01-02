# 📚 Charte de rédaction et template de scénario — Qin / Obsidian

> [!abstract] But du document
> La manière de rédiger est dans [[Charte d'écriture]], la mise en forme générale dans [[Charte éditoriale]].
>
> Cette fiche sert de **charte de mise en page** et de **squelette réutilisable** pour les scénarios.
>
> L'objectif est de fournir au MJ une base **complète, lisible et directement exploitable en jeu**, sans transformer le scénario en déroulé rigide.
>
> Le principe général :
> - ce que le MJ **doit savoir** doit être visible rapidement ;
> - ce que les PJ **peuvent percevoir** doit être clairement séparé ;
> - les **secrets** ne doivent jamais être confondus avec les informations publiques ;
> - les scènes doivent proposer des **situations, réactions et conséquences**, pas imposer une seule solution ;
> - les descriptions complexes déjà présentes dans le Vault doivent être appelées par des liens `[[...]]` plutôt que recopiées inutilement.

---

# 1. 🧱 Hiérarchie générale d'un fichier de scénario

## Niveau 1 — Grandes parties

Utiliser `#` pour les grandes divisions structurelles du scénario.

Exemples :

```md
# 🎬 Introduction
# 🛤️ Partie I — Sur la route
# 🏯 Partie II — Yanshan
# 🌫️ Partie III — La forêt
# ⚔️ Partie IV — L'embuscade
# ➡️ Fin du scénario
```

Un titre de niveau 1 doit correspondre à une **grande phase de jeu**, à un changement de lieu important ou à une rupture narrative claire.

---

## Niveau 2 — Scènes

Utiliser `##` pour les scènes jouables.

```md
## 1. Arrivée au village
## 2. Les brigands
## 3. La nuit à l'auberge
```

Une scène doit autant que possible pouvoir être comprise rapidement grâce à :

- son **objectif** ;
- la **situation de départ** ;
- ce que les PJ peuvent voir ou apprendre ;
- les réactions probables des PNJ ;
- les choix possibles ;
- les conséquences.

---

## Niveau 3 — Sous-sections de scène

Utiliser `###` pour les éléments pratiques d'une scène.

Exemples :

```md
### 📖 À lire aux PJ
### 🔎 Ce que les PJ peuvent remarquer
### 🎭 Réactions des PNJ
### 🎲 Tests possibles
### ⚔️ Si un combat éclate
### 🧭 Interprétation MJ proposée
### 🔀 Si les PJ...
### ➡️ Conséquences
```

---

# 2. 🎨 Charte des éléments visuels

## 📌 Résumé

À placer au début d'un scénario ou d'une grande partie.

```md
## 📌 Résumé

Résumé très court de la situation, des enjeux et de ce qui devrait normalement se produire.
```

**Usage :** permettre au MJ de comprendre le scénario en moins d'une minute.

---

## 🎯 Objectifs

```md
## 🎯 Objectifs du scénario

Ce scénario doit permettre de :

- ...
- ...
- ...
```

**Usage :** rappeler le rôle narratif de la scène ou du scénario.

Les objectifs décrivent **ce que la séquence doit accomplir dans la campagne**, et non ce que les PJ sont obligés de faire.

---

## ⏮️ Situation initiale

```md
## ⏮️ Situation initiale

Au début du scénario :

- ...
- ...
```

**Usage :** état du monde avant l'intervention des PJ.

---

## 📖 À lire aux PJ

```md
### 📖 À lire aux PJ

> Description ou dialogue directement utilisable à la table.
```

**Usage :**
- arrivée dans un lieu ;
- apparition marquante d'un PNJ ;
- événement important ;
- discours préparé ;
- transition forte.

**Écriture :** 60 à 150 mots, 250 au plus, comme dans un roman, en images, sans jouer à la place des joueurs. Détail dans [[Charte d'écriture]].

---

## 👁️ Description visible

```md
### 👁️ Ce que les PJ voient

- ...
- ...
```

**Usage :** informations immédiatement perceptibles, sans test.

Pour les lieux ou PNJ complexes, préférer :

```md
[[Nom du lieu#👁️ Première impression]]
[[Nom du PNJ#👁️ Apparence et comportement visible]]
```

---

## 🔎 Informations / indices

```md
### 🔎 Informations accessibles

- ...
- ...
```

Pour un indice important mais discret :

```md
> [!info] 🔎 Indice
> ...
```

Pour un élément qui ne doit pas bloquer le scénario, éviter de le cacher derrière un unique test.

---

## 🎲 Tests possibles

```md
### 🎲 Tests possibles

| Action | Test | Difficulté | Réussite |
|---|---|---:|---|
| Examiner ... | ... | ... | ... |
| Interroger ... | ... | ... | ... |
```

**Usage :** uniquement lorsque les règles apportent une vraie incertitude.

**Format :** `Aspect + Talent`, puis la difficulté par son nom (Facile, Moyen, Difficile…). La carte MJ s'ajoute toujours. Quand une grandeur sert à juger le test (hauteur d'une chute, distance), l'indiquer avec son unité.

Ne pas demander de test pour une information nécessaire à la compréhension de la scène.

---

## 🧭 Interprétation MJ proposée

```md
### 🧭 Interprétation MJ proposée

> [!note] Proposition d'interprétation
> Conseils de jeu qui ne sont pas explicitement établis par le matériau de campagne.
```

**Usage :**
- ton d'un PNJ ;
- rythme conseillé ;
- manière de présenter une information ;
- suggestion d'ambiance ;
- conseil de négociation ou de mise en scène.

Il s'agit d'une **proposition**, jamais d'une obligation.

---

## 🎭 Interprétation d'un PNJ

```md
### 🎭 Interprétation de [[Nom du PNJ]]

- **Attitude :** ...
- **Objectif immédiat :** ...
- **Ce qu'il veut cacher :** ...
- **Ce qui peut le faire changer d'avis :** ...
```

**Usage :** PNJ importants dans la scène.

---

## 💬 Réponses probables

```md
### 💬 Si les PJ interrogent [[Nom du PNJ]]

**Sur [[Sujet A]] :**
...

**Sur [[Sujet B]] :**
...
```

**Usage :** scènes sociales ou d'enquête.

Ce bloc doit aider le MJ sans écrire toutes les conversations possibles.

---

## ⚠️ Points à trancher

```md
## ⚠️ Points à trancher

> [!question]
> Décision encore non fixée dans la préparation.
```

**Usage :**
- choix de conception encore ouvert ;
- incohérence à résoudre ;
- variante de scénario à choisir avant la séance.

À supprimer ou résoudre autant que possible avant la version finale du scénario.

---

## 🔒 Secrets

```md
### 🔒 Secrets

> [!danger] 🔒 MJ uniquement
> Information que les joueurs ne doivent pas connaître directement.
```

**Usage :**
- motivation réelle d'un PNJ ;
- traître ;
- identité cachée ;
- manipulation ;
- véritable cause surnaturelle ;
- événements se déroulant hors champ.

---

## 🕸️ Ce qui se passe réellement

Pour les secrets structurants d'une scène ou d'un scénario :

```md
## 🕸️ Ce qui se passe réellement

> [!danger] 🔒 MJ uniquement
>
> - ...
> - ...
```

**Usage :** expliquer au MJ la logique profonde de l'intrigue.

---

## 🔀 Si les PJ...

```md
### 🔀 Si les PJ refusent
...

### 🔀 S'ils enquêtent
...

### 🔀 S'ils attaquent
...

### 🔀 S'ils contournent la scène
...
```

**Usage :** embranchements réellement importants.

Ne pas essayer de prévoir toutes les actions possibles : ne noter que les décisions susceptibles de modifier sensiblement le scénario.

---

## 🧩 Options / variantes

```md
> [!example] Variante
> Cette scène peut être jouée différemment si...
```

**Usage :**
- adapter au temps disponible ;
- modifier la difficulté ;
- tenir compte d'une décision précédente ;
- proposer une alternative au MJ.

---

## ⏱️ Rythme

```md
### ⏱️ Rythme conseillé

Cette scène doit être :
- courte et tendue ;
- lente et inquiétante ;
- libre et centrée sur le rôleplay ;
- etc.
```

**Usage :** lorsqu'une mauvaise gestion du rythme pourrait nuire à la scène.

---

## 🌫️ Ambiance

```md
### 🌫️ Ambiance

- **Sons :** ...
- **Odeurs :** ...
- **Lumière :** ...
- **Impression dominante :** ...
```

**Usage :** lieux importants, scènes horrifiques, surnaturelles ou contemplatives.

---

## ⚔️ Combat

```md
### ⚔️ Si un combat éclate

**Adversaires :**
- [[PNJ / Créature]]
- ...

**Terrain :**
- ...

**Comportement :**
- ...

**Fuite / reddition :**
- ...

**Évolution du combat :**
- ...
```

**Usage :** donner au MJ une logique de combat, pas seulement une liste d'ennemis.

---

## 🧨 Complication

```md
> [!warning] 🧨 Complication
> ...
```

**Usage :** événement pouvant rendre une scène plus difficile sans constituer nécessairement un nouvel embranchement.

---

## 💡 Aide au MJ

```md
> [!tip] 💡 Aide au MJ
> ...
```

**Usage :**
- rappel pratique ;
- raccourci ;
- solution pour relancer la scène ;
- conseil si les joueurs bloquent.

---

## 🚫 À éviter

```md
> [!caution] 🚫 À éviter
> ...
```

**Usage :** comportement de mise en scène susceptible de casser un mystère, révéler trop tôt un secret ou rendre la scène injuste.

---

## 🎁 Récompenses / gains

```md
### 🎁 Récompenses

- ...
```

Peut inclure :
- argent ;
- équipement ;
- renommée ;
- informations ;
- contacts ;
- faveurs ;
- objets narratifs.

---

## 🔗 Ressources utiles

```md
## 🔗 Ressources utiles

- [[Lieu]]
- [[PNJ]]
- [[Faction]]
- [[Créature]]
- [[Règle utile]]
```

**Usage :** centraliser les liens nécessaires pendant la séance.

---

## ➡️ État à la fin de la scène / du scénario

```md
## ➡️ État à la fin du scénario

Normalement :

- ...
- ...
```

**Usage :** définir les conséquences attendues **sans imposer la manière dont les PJ les obtiennent**.

Si plusieurs issues existent :

```md
### ✅ Si ...
...

### ⚠️ Si ...
...

### ❌ Si ...
...
```

---

## ➡️ Suite

```md
## ➡️ Suite

[[Scénario suivant]]
```

---

# 3. 🧭 Icônes recommandées

| Icône | Usage                             |
| ----- | --------------------------------- |
| 📌    | résumé                            |
| 🎯    | objectif                          |
| ⏮️    | situation initiale / rappel       |
| 🎬    | scène / ouverture                 |
| 📖    | texte à lire                      |
| 👁️   | description visible               |
| 🔎    | indice / recherche                |
| 🎲    | test                              |
| 🧭    | conseil ou interprétation MJ      |
| 🎭    | PNJ / rôleplay                    |
| 💬    | dialogue ou réponses possibles    |
| 🔒    | secret MJ                         |
| 🕸️   | intrigue cachée / vérité profonde |
| ⚠️    | point à trancher                  |
| 🔀    | embranchement                     |
| 🧩    | variante                          |
| 🌫️   | ambiance / surnaturel             |
| ⚔️    | combat                            |
| 🧨    | complication                      |
| 💡    | aide au MJ                        |
| 🚫    | chose à éviter                    |
| 🏹    | danger                            |
| 🎁    | récompense                        |
| 🧾    | ressources / logistique           |
| 🤝    | négociation / diplomatie          |
| 🗺️   | itinéraire / voyage               |
| ⏱️    | rythme / temporalité              |
| 🔗    | liens utiles                      |
| ➡️    | transition / suite                |

---

# 4. 🧰 Template type de scénario

Copier la partie ci-dessous pour créer un nouveau scénario.

---

```md
---
type: scenario
statut: brouillon
public: mj
aventure: 
---
# 🎬 [Numéro] — Nom du scénario

## 📌 Résumé

[Résumé en quelques paragraphes maximum.]

---

## 🎯 Objectifs du scénario

Ce scénario doit permettre de :

- ...
- ...
- ...

---

## ⏮️ Situation initiale

Au début du scénario :

- ...
- ...
- ...

---

## 🔗 Ressources utiles

### Lieux
- [[...]]

### PNJ
- [[...]]

### Factions / créatures / règles
- [[...]]

---

## 🕸️ Ce qui se passe réellement

> [!danger] 🔒 MJ uniquement
>
> - ...
> - ...
> - ...

---

# 🎬 Déroulement

## 1. [Nom de la scène]

### 🎯 Fonction de la scène

Cette scène doit permettre de :

- ...
- ...

### ⏮️ Situation

...

### 👁️ Ce que les PJ voient

[[Lieu#👁️ Première impression]]

ou :

- ...
- ...

### 📖 À lire aux PJ

> ...

### 🎭 PNJ présents

- [[PNJ 1]] — rôle dans la scène.
- [[PNJ 2]] — rôle dans la scène.

### 🎭 Interprétation de [[PNJ principal]]

- **Attitude :** ...
- **Objectif :** ...
- **Ce qu'il sait :** ...
- **Ce qu'il ignore :** ...
- **Ce qu'il cache :** ...

### 🔎 Informations accessibles

- ...
- ...

### 🎲 Tests possibles

| Action | Test | Difficulté | Résultat |
|---|---|---:|---|
| ... | ... | ... | ... |

### 💬 Questions probables

**Si les PJ demandent ...**
...

**Si les PJ évoquent ...**
...

### 🧭 Interprétation MJ proposée

> [!note] Proposition d'interprétation
> ...

### 🔀 Si les PJ...

#### ... choisissent de ...
...

#### ... refusent de ...
...

#### ... enquêtent sur ...
...

### ⚔️ Si un combat éclate

**Adversaires :**
- [[...]]

**Terrain :**
...

**Tactique :**
...

**Moral / fuite :**
...

### 🧨 Complication éventuelle

> [!warning] 🧨 Complication
> ...

### 🔒 Secrets de la scène

> [!danger] 🔒 MJ uniquement
> ...

### ➡️ Sorties de scène

La scène peut se terminer lorsque :

- ...
- ...

Elle mène normalement vers :

[[Scène / lieu / scénario suivant]]

---

## 2. [Nom de la scène]

[Reprendre la structure précédente uniquement avec les rubriques utiles.]

---

# 🔎 Enquête et actions libres

## Pistes disponibles

- ...
- ...

## Informations obtenues automatiquement

- ...

## Informations nécessitant une démarche particulière

- ...

## Fausses pistes éventuelles

- ...

> [!tip] 💡 Aide au MJ
> Si les PJ bloquent complètement, ...

---

# ⚔️ Confrontation principale

## Terrain

...

## Forces présentes

...

## Objectifs des adversaires

...

## Évolution possible

### Phase 1
...

### Phase 2
...

### Phase 3
...

## 🔀 Résolutions alternatives

Le combat n'est pas nécessairement obligatoire.

Les PJ peuvent également :

- ...
- ...
- ...

---

# 🎁 Récompenses et conséquences

## Récompenses matérielles

- ...

## Informations obtenues

- ...

## Relations / réputation

- ...

## Conséquences à long terme

- ...

---

# ➡️ État à la fin du scénario

À la fin du scénario :

- ...
- ...
- ...

### ✅ Issue favorable

...

### ⚠️ Issue intermédiaire

...

### ❌ Issue défavorable

...

---

# ➡️ Suite

[[Nom du scénario suivant]]
```

---

# 5. ✍️ Principes de rédaction

## Décrire des situations, pas des solutions

Préférer :

> Les brigands veulent éviter un affrontement qu'ils pensent perdu. Ils tentent de gagner du temps, puis de rejoindre les archers cachés sur la route.

à :

> Les PJ combattent les brigands puis les poursuivent.

Le premier décrit **les intentions du monde**.  
Le second impose **les décisions des joueurs**.

---

## Séparer clairement trois niveaux d'information

### 1. Ce que les PJ perçoivent

```md
### 👁️ Ce que les PJ voient
```

### 2. Ce qu'ils peuvent découvrir

```md
### 🔎 Informations accessibles
```

### 3. Ce que seul le MJ sait

```md
> [!danger] 🔒 MJ uniquement
```

Cette séparation est l'un des principes les plus importants de la charte.

---

## Ne pas multiplier les tests

Un test est intéressant lorsqu'il détermine :

- la qualité d'une information ;
- le temps nécessaire ;
- un avantage ;
- un danger ;
- une conséquence.

Une information indispensable à la progression devrait généralement être obtenue autrement.

---

## Prévoir les motivations plutôt que tous les dialogues

Pour un PNJ important, connaître :

- ce qu'il veut ;
- ce qu'il craint ;
- ce qu'il sait ;
- ce qu'il ignore ;
- ce qu'il cache ;

est plus utile que préparer dix pages de répliques.

---

## Écrire les conséquences, pas uniquement les événements

Chaque scène importante devrait indiquer :

```md
### ➡️ Conséquences
```

afin que le MJ sache comment les décisions des PJ modifient la suite.

---

## Utiliser les fichiers dédiés

Une information complexe ou réutilisable ne devrait pas être dupliquée.

Préférer :

```md
[[Yanshan#👁️ Première impression]]
[[👤Mok Shi Min#👁️ Apparence et comportement visible]]
[[Clan de la Griffe Brisée]]
```

Le fichier scénario doit surtout contenir **la manière dont ces éléments interviennent ici**.

---

# 6. 🧪 Version allégée pour une petite scène

Toutes les scènes n'ont pas besoin du template complet.

Pour une scène simple :

```md
## [Nom de la scène]

### 🎯 Objectif
...

### 👁️ Situation
...

### 🎭 PNJ
...

### 🔎 Ce que les PJ peuvent apprendre
...

### 🔀 Réactions possibles
...

### ➡️ Conséquence
...
```

Le template complet sert de **boîte à outils**, pas de formulaire obligatoire.
