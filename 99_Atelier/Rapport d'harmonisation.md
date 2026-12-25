---
type: convention
statut: pret
---
# Rapport d'harmonisation du vault

*État au 22 décembre 2026, branche `development`. Aucun fichier existant n'a été modifié.*

## En bref

La matière est riche et la base est bonne : arborescence claire, contenu abondant, et déjà de bons modèles (`Template Scenario`, `Template PNJ`, fiches de magie en tableau). Ce qui empêche l'ensemble de former un tout :

1. **Les liens** : noms de fichiers à emoji, doublons vides, liens posés automatiquement.
2. **Les règles** : au moins deux contradictions qui changent le jeu à la table.
3. **L'absence de convention écrite unique** : plusieurs formats coexistent pour un même type de fiche.

**Portée de l'analyse.** Les liens, fichiers vides et métadonnées ont été contrôlés par script sur tout le vault. Le contenu a été lu par échantillons (surtout les règles, puis quelques fiches de chaque famille) : il reste probablement des incohérences non repérées. Les règles n'ont pas été comparées au livre de base, qui n'est pas dans le vault.

## État actuel

| Mesure | Valeur |
|---|---:|
| Notes `.md` | 554 |
| Mots (environ) | 244 000 |
| Liens `[[…]]` / liens `[…](…)` | 5 452 / 268 |
| Liens cassés (hors exemples et templates) | environ 210 |
| Liens menant à une note **vide** | 186 |
| Notes vides | 12 |
| Notes sans aucun lien entrant | 36 |
| Notes avec des propriétés (frontmatter) | 44 |

## Problèmes, par priorité

### 1. Liens

**Emojis dans les noms de fichiers.** C'est la cause principale : environ 146 liens cassés visent une note qui existe, mais sous un nom avec emoji ou préfixe différent. `[[Chagok]]`, `[[Cheng Jiao]]`, `[[Fu Hao]]` ou `[[Hua Mingyue]]` ne mènent nulle part, car les fichiers s'appellent `👑Chagok`, `🎭Hua Mingyue`, etc. Les propriétés `aliases` ne suffisent pas à résoudre un lien écrit avec l'alias seul.

**Doublons vides.** `👤Djarga`, `👤Fan Yuqi` et `👤Jin Hang` sont vides, à côté de `Djarga`, `Fan Yuqi` et `Jin Hang` qui contiennent le texte. Des liens pointent vers la version vide : en cliquant sur Djarga depuis la fiche de Chagok, on ouvre une page blanche.

**Notes vides très citées.** `🐍Huò shé` (101 liens, l'antagoniste principal), `🏰Quzhi` (24), `🌏Zhongguo` (16), `👤Lü Buwei` (8). Sont aussi vides : `🦊Daji`, `🏰Handan`, `🛕Palais de Quzhi`, `👤Bruine de Printemps`, `👤Fen Shudi`.

**Liens posés automatiquement.** `99_Annexes/Utils/Commandes liens Obsidian.md` contient des scripts qui remplacent un mot par un lien partout. Les dégâts visibles leur ressemblent fortement :

- titre abîmé dans la chronologie condensée : `###[[☄️Fu Hao]]: Rébellion de Cheng Jiao`, là où l'on attend une date ;
- verbes et noms communs liés : « Le personnage `[[💧Escalade]]` le mur », « bloquer l'`[[🌳Histoire]]` », « les Cinq `[[🪨Légendes]]` » (le talent, pas le groupe) ;
- liens dans des propriétés ou des titres : `- [[☯️Taos]]` dans des `tags`, `[_☯️Taos](_☯️Taos)` au milieu d'un titre.

Ces scripts ne doivent plus être relancés, et les agents doivent en être avertis.

**Autres cibles inexistantes** (environ 60 liens) : `Qiao Wen`, `Gardien du Refuge`, `Monastère de la Montagne du Tambour`, `Dépôts célestes`, `Défense active`, entre autres.

### 2. Règles contradictoires

| Sujet | Version A | Version B |
|---|---|---|
| Difficultés | `_Tests`, « Résolution courante » : Facile 0, Moyen 3, Difficile 6, Héroïque 9 | Tableau de la même note et `04` : Facile 2, Moyen 4, Difficile 6, Héroïque 10 |
| PJ attaquant un PNJ | `07 - Attaque et défense` : contre la Défense passive | `14 - Résumé rapide du combat` : contre Défense passive − 3 + carte d'Adversité |
| Assaut concentré | Absent des règles détaillées | Présent uniquement dans `14` |
| Récupérer 1 carte | `_Tests` : courte pause | `03` : dépense de 5 Chi |

Il reste aussi des traces du système à dés : la manœuvre `⚔️Harcèlement` parle encore de « Dés Yin/Yang », et la fiche `👤 Archer` écrit « 8 + Dés » alors que son bloc de stats écrit « 8 + Carte ».

### 3. Cohérence du contenu

- **Fu Hao** est dite « Fang Shi (zombie) » dans sa fiche de héros et « Jiang shi » ailleurs. Un *fangshi* est un magicien ou alchimiste : c'est très probablement une erreur.
- **Orthographes** : Sun WuKong (82), Sun Wu Kong (29), Sun Wukong (11) ; Huò shé (128), Huò Shé (74) ; Jiang shi avec trois casses différentes.
- **Stats** : `📊 Archer` annonce un Souffle vital de 19, mais ses cases totalisent 18. La ligne de Souffle vital de `🧌 Yóu nü` est mélangée avec la ligne des Talents.
- **Manœuvres hors liste** : le bloc de `📊Chagok` cite « tir monté », « charge montée », « écrasement », etc., qui n'ont pas de fiche.
- **Note de continuité périmée** : l'Acte I signale une ambiguïté sur le commandant de Yanshan, que la fiche de `Mok Shi Min` semble avoir résolue.
- **Trous narratifs** : le synopsis, la timeline et les arcs tiennent en quelques lignes, les Actes II et III en trois lignes. Le chef actuel de la Griffe Brisée reste à définir.

### 4. Forme et direction artistique

- Deux modèles de fiche PNJ (avec propriétés d'un côté, format « Dirigeant » sans propriétés de l'autre).
- Au moins trois formats de bloc de stats (PNJ, bestiaire compact, armes légendaires).
- Liens `[[…]]` et `[…](…)` mélangés.
- 25 notes avec plusieurs titres de niveau 1.
- Les propriétés varient : `region` et `région`, `acte` et `actes`, `scenario` et `scénario`.

## Autres remarques

- **Dépôt GitHub** : le vault contient une réécriture importante du livre de base. Vérifiez que `Enaell/Qin-Campagne-LesCinqLegendes` est bien **privé** ; je ne l'ai pas contrôlé.
- **Secrets et joueurs** : certaines notes sont faites pour les joueurs, d'autres contiennent des secrets, sans marquage systématique. Une propriété `public: mj` ou `public: joueurs` réglerait cela.
- **Fichiers de travail à la racine** : `Sans titre.md` (en réalité l'ordre de mission de Shen Tai, à renommer et ranger), `Manoeuvre Taos.md`, `PNJs.docx`, `arborescence.md` (liste à régénérer plutôt qu'à maintenir).
- **Git** : `.obsidian/workspace.json` est versionné et brouillera vos diffs. Un `.gitignore` et un `.gitattributes` (fins de ligne) sont à ajouter.
- **Instruction IA orpheline** : `Template Faction` contient une « instruction GPT ». Elle a sa place dans les consignes aux agents.
- **Histoire réelle** : Fu Hao est aussi le nom d'une reine et générale de la dynastie Shang (vers −1200). Si l'homonymie n'est pas voulue, mieux vaut le savoir.

## Cible proposée

```text
AGENTS.md                      court : mission, priorités, interdits, où chercher
CLAUDE.md                      renvoie vers AGENTS.md
99_Annexes/Conventions/
  Nommage et liens.md
  Charte éditoriale.md         ton, structure, callouts, icônes (issue de Template Scenario)
  Canon.md                     orthographes, chronologie, faits fixés, points ouverts
  Sources des règles.md        quelle note fait foi pour chaque règle
99_Annexes/Utils/Templates/    un gabarit par type de fiche
99_Annexes/Utils/Scripts/      vérification : liens, notes vides, propriétés, totaux de stats
```

Principes à inscrire dans ces fichiers :

- **Une information, une seule note.** Les résumés renvoient à la règle détaillée, qui fait foi.
- **Emoji conservé dans le nom de fichier**, un par type de note (voir `Nommage et liens`).
- **Un lien par notion et par note**, à la première mention utile, jamais dans un titre ni dans une propriété.
- **Propriétés communes** : `type`, `statut`, `public`, `aliases`, `tags`.
- **Un agent n'invente rien** : ce qui manque est marqué « à trancher ».

## Plan

Chaque étape donne un ou plusieurs lots que vous relisez dans git avant de passer à la suite.

| Étape | Contenu | Ce que vous validez |
|---|---|---|
| 0. Décisions | Les questions ci-dessous, `.gitignore` | Les choix |
| 1. Cadre | `AGENTS.md`, conventions, gabarits, script de vérification | Les règles du jeu pour les agents |
| 2. Liens | Renommage, réécriture des liens, doublons vides, nettoyage des liens automatiques | Script : zéro lien cassé non voulu |
| 3. Règles | Corriger les contradictions, faire dériver les résumés des règles détaillées | La relecture des règles |
| 4. Mise au format | Un dossier à la fois : propriétés, structure, blocs de stats | Un diff par dossier |
| 5. Canon et continuité | Lecture complète, orthographes, index, liste des fiches manquantes | La liste des écarts avant correction |
| 6. Finitions | Racine, séparation MJ / joueurs, sommaire général | Le résultat final |

La rédaction des contenus manquants (Actes II et III, Huò shé, Daji) est un travail de création à part, à mener après l'harmonisation.

## Décisions prises (22 décembre)

1. **Emojis** : conservés dans les noms de fichiers. Les liens seront corrigés au format `[[👑Chagok]]`. Cela remplace la recommandation et le principe « sans emoji » ci-dessus.
2. **Combat** : la note 14 (carte d'Adversité, Assaut concentré) est la version actuelle.
3. **Difficultés** : 0 / 2 / 4 / 6 / 8 / 10 / 12.
4. **Livre de base** : fourni, conservé hors du dépôt.

L'étape 1 est en place : voir `AGENTS.md` et `99_Annexes/Conventions/`.
