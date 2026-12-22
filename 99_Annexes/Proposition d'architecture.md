---
type: proposition
statut: a-valider
public: mj
---
# Proposition d'architecture

## Le principe
Une règle de tri : **si la note reste vraie dans une autre aventure, elle est commune ; sinon elle appartient à une aventure.**

## L'arborescence
```
00_Système/              règles et capacités (tests, combat, XP, talents, manœuvres, Taos, magies)
01_Encyclopédie/         contenu réutilisable tiré du livre ou générique
    Bestiaire/  Équipement/  Archétypes PNJ/
10_Univers/              le Zhongguo, hors de toute partie
    Histoire/  Factions/  Lieux/  Personnages/  Artefacts/
20_Aventures/
    Préquelle - La libération de Sun WuKong/
    Campagne - Les Cinq Légendes/
        _Accueil.md  Scénario/  PJ/  PNJ/  Lieux/  Créatures/  Objets/  Aides de jeu/  Journal/
    _Modèle d'aventure/
99_Atelier/              conventions, modèles, scripts, rapports, decks
```
Une nouvelle campagne ou un one-shot = une copie de `_Modèle d'aventure`. Les sous-dossiers inutiles se suppriment.

## Les personnages à plusieurs époques
Une note pour l'identité, une note par version jouée ou rencontrée. Les noms doivent être différents, car les liens passent par le nom du fichier.

| Note | Emplacement | Contenu |
|---|---|---|
| `☄️Fu Hao` | `10_Univers/Personnages` | ce qui reste vrai : origine, place dans la légende, liste des versions |
| `☄️Fu Hao — Préquelle` | préquelle, `PJ` | histoire à ce moment-là, caractéristiques jouables |
| `☄️Fu Hao — Démone` | campagne, `PNJ` | état deux siècles plus tard, caractéristiques adverses |

Même principe pour les armes légendaires, qui ont déjà deux jeux de caractéristiques.

Aujourd'hui `☄️Fu Hao` et `☄️ Fu Hao` ne diffèrent que par une espace : un lien peut viser la mauvaise sans que cela se voie.

## Trois niveaux de vérité
À séparer dans la campagne, puisque les PJ redécouvrent leur histoire :
1. **ce qui s'est passé** (MJ), y compris ce que les joueurs ont réellement fait dans la préquelle, noté dans son `Journal/` ;
2. **ce que la légende raconte** (le monde, parfois à tort) ;
3. **ce que les PJ ont découvert** (suivi dans le `Journal/` de la campagne).

## Propriétés
Chaque note porte `aventure: commun | prequelle | cinq-legendes`, pour filtrer et pour que les agents ne mélangent pas les versions.

## Migration, par lots que vous validez
1. Committer les corrections de liens.
2. Déplacer le commun : système, encyclopédie, atelier.
3. Déplacer l'univers, puis créer les deux aventures.
4. Scinder et renommer les personnages à versions, puis vérifier les liens de chaque scénario.
5. Mettre à jour `AGENTS.md`, les conventions, les modèles et le script de vérification.

Les déplacements ne cassent pas les liens par nom de fichier. Les renommages de l'étape 4 demandent de mettre les liens à jour.
