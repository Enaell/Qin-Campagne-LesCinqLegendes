# Consignes pour les agents IA

Vault Obsidian d'une campagne du jeu de rôle **Qin** : règles adaptées, lore, personnages et scénarios. Tout est en français, en `.md`. L'objectif est un ensemble cohérent, avec une seule direction artistique.

## À lire avant d'agir

| Pour | Lire |
|---|---|
| Nommer un fichier, poser un lien | `99_Annexes/Conventions/Nommage et liens.md` |
| Rédiger ou mettre en forme | `99_Annexes/Conventions/Charte éditoriale.md` |
| Parler du monde, des personnages, des dates | `99_Annexes/Conventions/Canon.md` |
| Toucher à une règle ou à des chiffres | `99_Annexes/Conventions/Sources des règles.md` |
| Créer une fiche | le gabarit adapté dans `99_Annexes/Utils/Templates/` |

## Priorités en cas de conflit

1. La demande de l'auteur.
2. Les règles maison du vault.
3. Le canon de la campagne.
4. Le livre de base (p. ex. pour ce que le vault ne modifie pas).

## Toujours

- **Ne rien inventer en silence.** Ce qui manque va dans une section « Points à trancher ». Une proposition est marquée « Proposition ».
- **Une information, une seule note.** Ailleurs, on lie au lieu de recopier.
- **Vérifier avant de rendre** : `python3 "99_Annexes/Utils/Scripts/verifier_vault.py"`, et ne pas ajouter d'erreur.
- **Travailler par petits lots** (un dossier ou un sujet), pour que le diff git reste lisible.
- **Laisser l'auteur valider** : pas de commit ni de push sans demande.

## Jamais

- Lancer les scripts de `99_Annexes/Utils/Commandes liens Obsidian.md` : ils posent des liens sur des mots ordinaires et abîment le texte.
- Supprimer ou renommer une note sans accord. Un renommage impose de mettre à jour tous les liens.
- Recopier des passages du livre de base ou ajouter son PDF au dépôt. On reformule et on cite la page.
- Placer un secret de MJ dans une note destinée aux joueurs.

## Créer une fiche à partir du livre de base

1. Vérifier qu'elle n'existe pas déjà, même sous un autre emoji ou une autre orthographe.
2. Partir du gabarit, puis appliquer les règles maison par-dessus le livre.
3. Indiquer la page dans la propriété `source`.
4. Sans accès au livre, le dire et laisser les valeurs « à trancher ».
