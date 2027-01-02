---
type: convention
statut: actif
public: mj
---
# Charte éditoriale

Ce qui suit vaut pour toutes les notes. La manière de rédiger est dans [[Charte d'écriture]], le détail d'un scénario dans [[Template Scenario]].

## Structure

- Propriétés en tête, puis **un seul** titre `#`. Exception : un scénario en prend un par grande partie.
- `##` pour les grandes parties, `###` pour les détails.
- Résumé de deux ou trois phrases avant tout le reste ; un scénario peut prendre quelques paragraphes.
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
| `> [!warning]` | Complication |
| `> [!caution]` | À éviter |
| `> [!example]` | Variante |

## Propriétés

| Propriété | Valeurs |
|---|---|
| `type` | pj, pnj, personnage, heritage, stat-bloc, lieu, faction, creature, arme-legendaire, pouvoir, regle, regle-de-campagne, scenario, acte, chronologie, index, convention, aide-de-jeu, accueil |
| `statut` | brouillon, a-relire, relu, pret, actif |
| `public` | mj, joueurs |
| `aventure` | `prequelle` ou `cinq-legendes` pour les notes d’une aventure ; `commun` ou absente ailleurs |
| `aliases`, `tags` | listes ; `tags` sans crochets |
| `importance` | majeur, mineur, simple ; pour les PNJ ([[Nommage et liens#Personnages]]) |
| `source` | « LdB p. N » si la note en dérive |

Clés sans accent (`region`, pas `région`).

### Notes MJ et notes joueurs

- `public: joueurs` : le contenu peut être montré aux joueurs tel quel, sans secret du MJ. `public: mj` : tout le reste.
- Les joueurs n’ouvrent pas le vault. Les liens d’une note joueurs vers une note MJ sont voulus : ils servent au MJ, ne pas les retirer.
- Une autre interface destinée aux joueurs ne devra publier que les notes `joueurs` et afficher en simple texte les liens vers des notes MJ.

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
