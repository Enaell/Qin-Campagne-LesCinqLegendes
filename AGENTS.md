# Consignes pour les agents IA

Vault Obsidian d'une campagne du jeu de rôle **Qin** : règles adaptées, lore, personnages et scénarios. Tout est en français, en `.md`. L'objectif est un ensemble cohérent, avec une seule direction artistique.

## À lire avant d'agir

| Pour | Lire |
|---|---|
| Savoir où en est le travail et ce qui vient ensuite | `99_Atelier/Feuille de route.md` (à mettre à jour après chaque étape) |
| Écrire l'acte II de la campagne | `20_Aventures/Campagne - Les Cinq Légendes/Scénario/Acte_2/Cadrage de l'acte II.md`, qui dit quoi lire ensuite |
| Nommer un fichier, poser un lien | `99_Atelier/Conventions/Nommage et liens.md` |
| Mettre en forme une note | `99_Atelier/Conventions/Charte éditoriale.md` |
| Écrire un scénario, une description, un PNJ | `99_Atelier/Conventions/Charte d'écriture.md` |
| Parler du monde, des personnages, des dates | `99_Atelier/Conventions/Canon.md` |
| Toucher à une règle ou à des chiffres | `99_Atelier/Conventions/Sources des règles.md` |
| Créer une fiche | le gabarit adapté dans `99_Atelier/Utils/Templates/` |

La porte d’entrée du vault est `_Accueil.md`. Ajouter à la page d’accueil concernée toute nouvelle note importante.

## Organisation

| Dossier | Contenu |
|---|---|
| `00_Système` | règles et capacités |
| `01_Encyclopédie` | bestiaire, équipement, archétypes réutilisables |
| `10_Univers` | le monde, hors de toute partie |
| `20_Aventures/<aventure>` | tout ce qui est propre à une préquelle, campagne ou one-shot |
| `90_Annexes` | fichiers non utilisés mais conservés (anciennes versions, images écartées) ; ne pas s'en servir comme source |
| `99_Atelier` | conventions, gabarits, scripts, rapports |

- **Tri** : si la note reste vraie dans une autre aventure, elle est commune ; sinon elle appartient à une aventure.
- **Versions** : `☄️Fu Hao` porte l'identité, `☄️Fu Hao — Préquelle` et `☄️Fu Hao — Démone` portent l'histoire et les stats d'une époque. Une aventure lie vers sa version.
- **Trois niveaux à ne pas confondre** : ce qui s'est passé (MJ), ce que la légende raconte, ce que les PJ ont découvert.
- Nouvelle aventure : copier `20_Aventures/_Modèle d'aventure`.

## Où chercher

| Je cherche | Emplacement |
|---|---|
| Tests, cartes, combat | `00_Système/Règles de Tests`, `00_Système/Règles de Combat` |
| Blessures, soins, Chi, expérience | les deux autres dossiers de règles dans `00_Système` |
| Talents, Taos, manœuvres, styles, magie, dons, faiblesses | `00_Système/Aspects, Capacités, Pouvoirs/<famille>` ; l’index est la note `_…` |
| Créatures et PNJ génériques | `01_Encyclopédie/Bestiaire`, `01_Encyclopédie/Archétypes PNJ` |
| Armes légendaires et objets célestes | `10_Univers/Artefacts` |
| PJ, PNJ, scénario d’une aventure | `20_Aventures/<aventure>/PJ`, `PNJ`, `Scénario` ; commencer par son `_Accueil` |
| Chiffres d’un personnage | la note `… - Stat Bloc` ou `📊…`, séparée de sa fiche narrative |

Pour le reste, chercher par nom de fichier : il est identique au nom affiché dans les liens.

## Priorités en cas de conflit

1. La demande de l'auteur.
2. Les règles maison du vault.
3. Le canon de la campagne.
4. Le livre de base (p. ex. pour ce que le vault ne modifie pas).

## Travailler avec l'auteur

- **Répondre en français, en le tutoyant.**
- **Contester une idée** quand quelque chose de plus pertinent apparaît, et dire pourquoi.
- **Les décisions prises avec lui priment** sur les brouillons et les premiers jets.
- **Passer les notes modifiées en `a-relire`** : l'auteur relit, puis commite lui-même.
- **Finir en proposant l'étape suivante**, sous forme de question.

Choix déjà faits :

- [[Combat_Fu_Hao]] et les statistiques qui s'y rattachent seront refaits : ne pas les mettre à jour sans demande.
- [[👤 Exorciste]] recevra plus tard une refonte, avec des règles propres.
- Pas de règles de création de Yao ni de personnage à ajouter.
- Les PNJ ne reçoivent que des Dons et des Faiblesses qui existent, les créatures que des pouvoirs qui existent.
- Les joueurs n'ouvrent jamais le vault : un lien vers une note de MJ dans une note pour les joueurs ne pose pas de problème.

## Toujours

- **Ne rien inventer en silence.** Ce qui manque va dans une section « Points à trancher ». Une proposition est marquée « Proposition ».
- **Tenir la liste des points ouverts à jour** : dès qu'un point est fixé ou ajouté dans une note, mettre à jour `99_Atelier/Points à trancher.md`.
- **Une information, une seule note.** Ailleurs, on lie au lieu de recopier.
- **Vérifier avant de rendre** : `python3 "99_Atelier/Utils/Scripts/verifier_vault.py"`, et ne pas ajouter d'erreur.
- **Travailler par petits lots** (un dossier ou un sujet), pour que le diff git reste lisible.
- **Laisser l'auteur valider** : pas de commit ni de push sans demande.

## Jamais

- Lancer les scripts de `99_Atelier/Utils/Commandes liens Obsidian.md` : ils posent des liens sur des mots ordinaires et abîment le texte.
- Supprimer ou renommer une note sans accord. Un renommage impose de mettre à jour tous les liens.
- Recopier des passages du livre de base ou ajouter son PDF au dépôt. On reformule et on cite la page.
- Placer un secret de MJ dans une note destinée aux joueurs.

## Créer une fiche à partir du livre de base

1. Vérifier qu'elle n'existe pas déjà, même sous un autre emoji ou une autre orthographe.
2. Partir du gabarit, puis appliquer les règles maison par-dessus le livre.
3. Indiquer la page dans la propriété `source`.
4. Sans accès au livre, le dire et laisser les valeurs « à trancher ».
