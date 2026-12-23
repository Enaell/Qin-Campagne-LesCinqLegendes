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
| Souverain, chef de faction | 👑 |
| Bloc de stats | 📊 |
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
- Version d'un personnage : `emoji Nom — Version`, par exemple `☄️Fu Hao — Préquelle`.
- Un héros légendaire garde son emoji propre : ☄️ Fu Hao, 🦋 Shen Tai, 🏹 Wei Song, 🍶 Sima Zian, 🐒 Sun WuKong.
- Jamais deux notes pour le même sujet (une avec emoji, une sans).

## Liens

- Format `[[Nom exact du fichier]]`, emoji compris : `[[👑Chagok]]`.
- Pour changer le texte affiché : `[[👑Chagok|le Chanyu]]`. Dans un tableau : `[[👑Chagok\|le Chanyu]]`.
- Pas de liens `[texte](fichier)` entre notes ; ce format est réservé au web.
- `aliases` sert à la recherche : `[[Chagok]]` ne mène pas à `👑Chagok`.
- **Un lien par notion et par note**, à la première mention utile.
- Pas de lien dans un titre, une propriété, ni sur un mot employé dans son sens courant (« il escalade le mur » n'est pas le talent).
- Ne pas lier vers une note vide ou inexistante, sauf si elle est listée dans « Points à trancher ».
