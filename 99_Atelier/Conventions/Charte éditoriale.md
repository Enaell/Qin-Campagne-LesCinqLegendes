---
type: convention
statut: actif
public: mj
---
# Charte éditoriale

Pour les scénarios, le détail se trouve dans [[Template Scenario]]. Ce qui suit vaut pour toutes les notes.

## Voix

- Règles : présent, phrases courtes, « le MJ », « le joueur ».
- Textes à lire à table : deuxième personne du pluriel, sensoriels, moins d'une minute.
- Lore : ton de chronique, en distinguant le fait, la légende et la rumeur.

## Structure

- Propriétés en tête, puis **un seul** titre `#`.
- `##` pour les grandes parties, `###` pour les détails.
- Résumé de deux ou trois phrases avant tout le reste.
- Secrets en fin de note, dans `> [!danger] 🔒 MJ uniquement`.

## Callouts

| Callout | Usage |
|---|---|
| `> [!abstract]` | Résumé |
| `> [!danger]` | Secret MJ |
| `> [!note]` | Proposition, précision |
| `> [!info]` | Indice, contexte |
| `> [!tip]` | Conseil de maîtrise |
| `> [!question]` | À trancher |

## Propriétés

| Propriété | Valeurs |
|---|---|
| `type` | pj, pnj, stat-bloc, lieu, faction, creature, arme-legendaire, regle, scenario, acte, chronologie, index, convention, aide-de-jeu, accueil |
| `statut` | brouillon, a-relire, relu, pret, actif |
| `public` | mj, joueurs |
| `aliases`, `tags` | listes ; `tags` sans crochets |
| `source` | « LdB p. N » si la note en dérive |

Clés sans accent (`region`, pas `région`).

## Statuts

| Statut | Sens |
|---|---|
| `brouillon` | En cours d'écriture |
| `a-relire` | Écrit ou modifié, pas encore validé par l'auteur |
| `relu` | Validé, mais il reste des points à trancher ou à écrire |
| `pret` | Validé et assez complet à ce jour |
| `actif` | Convention ou règle de travail en vigueur |

La situation d'un lieu ou d'un personnage dans la fiction (« maudit », « vivant ») va dans `etat`, pas dans `statut`.

Une note `relu` passe à `pret` quand ses points ouverts sont réglés. Une modification de fond non validée la repasse à `a-relire`.
