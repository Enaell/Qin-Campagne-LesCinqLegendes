---
type: convention
statut: actif
public: mj
---
# Nommage et liens

## Noms de fichiers

Les emojis **restent dans les noms** : ils indiquent la nature d'une note dès qu'on voit le lien. Un nouveau fichier prend l'emoji de son type ; on ne renomme pas l'existant sans accord.

| Type | Emoji |
|---|---|
| Personnage joueur, PNJ mineur | 👤 |
| PNJ majeur | 🎭 |
| PNJ simple | aucun |
| Souverain, chef de faction | 👑 |
| Bloc de stats propre à un personnage | 📊 |
| Royaume | 🏯 |
| Clan, guilde | 🏮 |
| Ville | 🏰 |
| Temple, sanctuaire, montagne sacrée | 🛕 |
| Arme légendaire | 🔱 |
| Équipement, talent martial | ⚙️ |
| Talents Bois / Eau / Feu / Terre | 🌳 💧 🔥 🪨 |
| Manœuvre | ⚔️ |
| Tao | ☯️ |
| Technique magique | ✨ |
| Pouvoir occulte | 🌑 |
| Démon, fantôme, esprit, jiang shi | 👹 👻 🕯️ 🧟 |
| Index d'un dossier | `_` devant l'emoji |

- **Espace après l'emoji** : oui dans `01_Encyclopédie/Bestiaire` et pour les PJ de la campagne, non ailleurs. C'est l'usage actuel.
- Toujours la forme emoji complète (`⚔️`, pas `⚔`), sinon le lien casse.
- Un héros légendaire garde son emoji propre : ☄️ Fu Hao, 🦋 Shen Tai, 🏹 Wei Song, 🍶 Sima Zian, 🐒 Sun WuKong.
- Jamais deux notes pour le même sujet (une avec emoji, une sans).

## Personnages

Trois niveaux de PNJ, notés dans la propriété `importance`. C'est l'importance dans l'histoire qui décide, pas la présence d'un bloc de stats.

| Niveau | Ce qui le définit | Fiche | Bloc de stats |
|---|---|---|---|
| `majeur` 🎭 | incontournable, au cœur de l'histoire ou de la quête principale | propre | propre : `📊Nom` |
| `mineur` 👤 | il compte au-delà d'une seule scène | propre, plus ou moins détaillée | propre de préférence, seulement s'il peut combattre |
| `simple`, sans emoji | il sert à jouer une scène et ne sort pas du lot | courte, avec un nom et de quoi jouer la scène | partagé avec ceux du même rôle : `Rôle - Stat Bloc`, dans les archétypes |

- Les emojis de nature priment sur ceux d'importance : 👑 pour un souverain ou un chef de faction, 🐍, 🦊, et ceux des héros légendaires. `importance` dit alors le niveau.
- **Un PNJ qui a un nom le porte dans le nom du fichier**, suivi de son rôle si c'est utile : `👤Ma Kui - Chef de la Griffe Brisée`. Le rôle est toujours indiqué pour un PNJ simple (`Du Shen - Officier du pont`). On l'omet quand le nom suffit : `🎭Hua Mingyue`.
- **Deux séparateurs :** « - » devant un rôle, « — » devant une version du même personnage (`☄️Fu Hao — Démone`, `☄️Fu Hao — Préquelle`).
- Ce qui distingue un PNJ simple de son archétype, une Faiblesse par exemple, s'écrit dans sa fiche et non dans le bloc partagé.
- Un profil générique sans nom (`Soldat du Qin`) reste un archétype : pas d'emoji, pas d'`importance`.
- Dans le Bestiaire, 🎭 signale un Yao nommé et n'indique pas un PNJ majeur.

## Liens

- Format `[[Nom exact du fichier]]`, emoji compris : `[[👑Chagok]]`.
- Pour changer le texte affiché : `[[👑Chagok|le Chanyu]]`. Dans un tableau : `[[👑Chagok\|le Chanyu]]`.
- Pas de liens `[texte](fichier)` entre notes ; ce format est réservé au web.
- `aliases` sert à la recherche : `[[Chagok]]` ne mène pas à `👑Chagok`.
- **Un lien par notion et par note**, à la première mention utile.
- Pas de lien dans un titre, une propriété, ni sur un mot employé dans son sens courant (« il escalade le mur » n'est pas le talent).
- Ne pas lier vers une note vide ou inexistante, sauf si elle est listée dans « Points à trancher ».
