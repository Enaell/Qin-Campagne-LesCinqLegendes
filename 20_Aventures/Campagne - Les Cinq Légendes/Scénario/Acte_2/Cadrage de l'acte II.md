---
type: scenario
statut: relu
public: mj
aventure: cinq-legendes
---
# 🧭 Cadrage de l'acte II

> [!danger] 🔒 MJ uniquement

> [!abstract] Résumé
> La base pour écrire l'acte II : quoi lire, ce qui est décidé, le découpage, la matière de chaque partie, ce qui manque et ce que l'acte III attend. La traque est en cours d'écriture ([[01 - La traque]]). Les lignes marquées ✳ sont des propositions non validées.

## 📚 Avant d'écrire

Lire dans cet ordre :

1. `AGENTS.md`, à la racine du vault : consignes et méthode de travail.
2. [[Canon]], [[Charte d'écriture]] et [[Template Scenario]].
3. [[Synopsis_Global]], [[Sceaux et fins de campagne]] et [[_ 🔒Révélations Histoires et Secrets PJs]].
4. Cette note, puis [[Suivi des indices]].
5. L'état d'où part l'acte : [[02 - L'avant-poste et les Faucons du Désert#➡️ Fin de l'Acte I]].
6. Le brouillon `Acte_II - brouillon.docx`, dans ce dossier. Il ne se modifie pas.

En cas de conflit : la demande de l'auteur, puis les décisions consignées (Canon, Sceaux, cette note), puis le brouillon Word, puis le premier jet de l'acte III.

Pour lire le brouillon, avec la numérotation de paragraphes utilisée plus bas :

```python
import zipfile, re, html
x = zipfile.ZipFile("Acte_II - brouillon.docx").read("word/document.xml").decode()
P = [html.unescape("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p)))
     for p in re.split(r"</w:p>", x)]
P = [p for p in P if p.strip()]
for i, p in enumerate(P):
    print(i, p)
```

## 🎯 L'acte II en bref

- **Départ :** [[👑Chagok]] confie aux PJ leur mission : pacifier la forêt, retrouver tous les responsables de la mort de Djarga pour leur appliquer la vengeance des Xiongnu, ramener mort ou vif celui qui est à leur tête.
- **Enjeux :** les sceaux de [[👑Cheng Jiao]] et de Fu Hao, les armes légendaires, les premiers liens avec la guilde.
- **Fin :** au camp des Faucons, avec le sort du prince, le pacte et les récompenses.

## ✅ Décisions actées

- **La source :** Sung manipule Cheng Jiao contre les Xiongnu, sachant qu'ils réclameront la tête du commanditaire. Le prince croit avoir eu l'idée seul.
- **Le poison :** les échanges entre Sung et Cheng Jiao ont commencé bien avant le convoi, et les alchimistes de Quzhi ont fourni le poison du roi du Zhao. Le prince sait que des hauts placés de la guilde l'ont commandé. Il soupçonne fortement que la maladie du roi y est liée, et c'est aussi pour cela qu'il le fournit. Aucun document ne mentionne ce but.
- **La guilde :** de forts soupçons pèsent sur elle, sans que la trahison de Sung soit flagrante.
- **Deux enquêtes :** la mort de Djarga et le passé de l'Espionne restent indépendantes.
- **Cheng Jiao :** mort, livré ou vivant. Sun WuKong peut transmettre un rituel qui brise son sceau sans le tuer, et n'agit jamais contre lui hors champ.
- **Fu Hao :** vaincue, apaisée ou exorcisée, elle disparaît et laisse sa masse. Sans Cheng Jiao, mort ou vivant, la réussite est extrêmement difficile sans être impossible.
- **Les armes :** toutes accessibles avant la fin de l'acte, et les PJ sont libres d'en manquer ([[Sceaux et fins de campagne#Armes manquées ou refusées]]).
- **Le découpage** ci-dessous, avec Fu Hao après Quzhi.
- **Les plans de secours de Sung :** les assassins du convoi frappent si les PJ échouent, et l'invitation du coffre reste une piste pour l'acte III.
- **Ce que sait le prince :** Shen Tai, fondateur de la cité, est son ancêtre et repose sous le palais. Il ignore qu'il fut l'un des cinq et que sa vie est un sceau.
- **Les intermédiaires :** les échanges avec Sung passent par Qiao Wen, que le prince prend pour un courtier à son compte, sans lien direct avec la guilde, et par d'autres. Capturé, il peut désigner ces intermédiaires et la guilde, sans pouvoir prouver que Sung y est mêlé.
- **Le convoi et l'invitation :** parce qu'il traite déjà avec des hauts placés de la guilde, le prince les accepte comme légitimes.
- **Le jeune dragon :** né de l'ambition du prince, il somnole tant qu'on ne le dérange pas et se dissipe quand le sceau se brise.
- **La fillette enlevée :** c'est Xiao Mei, et le mendiant un vieux voisin qui veillait sur elle.
- **Le pacte :** signé à l'épilogue, une fois les responsables remis.
- **Qiao Wen :** l'acte II n'en donne que la trace, vers les haras. Les PJ le trouvent à l'acte III.
- **Le livre des cinq légendes :** incomplet à la bibliothèque de la ville, complet dans les archives du palais.
- **La traque :** le camp de la Griffe est le passage obligé avant le pont, la forêt un détour facultatif (section 1).
- **Le chef de la Griffe :** il s'appelle Ma Kui.
- **L'intendant de la guilde :** ancien témoin contre Han Ru, il est retenu au palais jusqu'après la visite de [[👤Lü Buwei]] (section 2).
- **Les prisonniers :** Chagok ne veut revoir que les commanditaires : Ma Kui, les intermédiaires et Cheng Jiao, eux ou leur tête. Pas d'autres prisonniers, sauf pour un interrogatoire, et aucun n'est exigé.
- **Le fuyard de la Griffe :** Ma Kui, ou un messager qu'il dépêche, gagne Quzhi et attend l'officier qui lui donnera accès au prince. D'ici là, les PJ peuvent le rattraper (section 2).
- **Les éclaireurs du prince :** cet officier est parti voir ce que devient la Griffe. Il rentre au soir du sixième jour après la chute du camp.
- **Le temps :** le monde avance sans les PJ. Traîner ou faire un détour après la chute du camp leur coûte leur avance.

## 🗺️ Découpage

| Partie | Contenu | Armes et fils |
|---|---|---|
| **1. La traque** | mission de Chagok, camp de la Griffe s'il n'est pas fait, forêt, première exploration possible du mausolée, pont | Qiao Wen ; premier signe du convoi |
| **2. La cité rebelle** | entrer, trouver des alliés, préparer l'infiltration, intercepter ou non le convoi | cape ; fils des PJ |
| **3. Le palais** | infiltration, coffre, capture du prince, tombeau de Shen Tai, fuite | éventails, cape |
| **4. La vengeance** | retour dans la forêt avec ou sans le prince, affrontement | masse |
| **Épilogue** | retour au camp : sort du prince, pacte, récompenses | arc, bâton, rituel de Wukong |

### Le nœud de l'acte : à qui revient le prince ?

Cheng Jiao vivant est réclamé de plusieurs côtés à la fois :

- **Chagok**, au titre de la vengeance xiongnu ;
- **Fu Hao**, pour se venger ou lui pardonner ;
- **[[🐒Sun WuKong]]**, qui veut le sceau brisé, par sa mort ou par le rituel ;
- **[[🎭Fan Yuqi]] et [[👤Bruine de Printemps]]**, qui veulent le sauver.

C'est le choix le plus fort de l'acte. Les PJ voyagent avec leur prisonnier vers la forêt et ont le temps d'hésiter.

### La pression du temps

Deux échéances du brouillon rythment la cité : l'arrivée du convoi de la guilde, puis la visite du premier ministre du Qin, après laquelle la sécurité se resserre. Une troisième s'y ajoute : [[#L'alerte à Quzhi|le retour des éclaireurs]], le sixième jour après la chute du camp.

## 1. La traque

- **Fonction :** lancer la mission, solder le camp, atteindre Quzhi.
- **Matière :** [[Mission - Le camp de la Griffe Brisée]] ; [[Mission - Le Mausolée de Fu Hao#🎯 Objectifs de la mission]], première exploration ; brouillon § 10 à 22, la garnison du pont sur le fleuve Jaune.
- **À écrire :** le départ, l'embranchement vers la forêt et le pont. Le camp et le mausolée ont leurs propres notes. Rien n'est encore joué : prévoir le camp déjà fait ou à faire.

### Les parcours

| Situation au départ | Étapes | Durée |
|---|---|---|
| Griffe déjà réglée : lettre obtenue, ni le chef ni les siens en fuite | départ, pont | moins d'une séance |
| Camp à faire | départ, camp, pont | une séance |
| Forêt et mausolée choisis | détour avant le pont, dès le départ ou après le camp | une séance de plus |

- La forêt reste facultative : seule une visite après Cheng Jiao règle le sort de Fu Hao.
- Le détour ne coûte rien tant que le camp n'a pas été attaqué. Ensuite, il en coûte quatre, et les PJ arrivent après l'alerte. Le convoi, lui, reste toujours derrière eux.
- Personne n'a besoin de fuir : les documents du camp suffisent à mener à Cheng Jiao et à Quzhi.

### La mission sans nom

Tant que ni la lettre ni un aveu ne désignent Cheng Jiao, ni [[👑Chagok]] ni les PJ ne savent qu'il a donné l'ordre. Chagok réclame alors celui qui a tout ordonné, quel que soit son rang, et le camp devient indispensable.

### L'escorte

- **Jusqu'au camp :** une vingtaine d'archers montés, à la manière des steppes. Harcèlement et replis font diversion, sans risquer de pertes xiongnu.
- **Après le camp :** le gros de la troupe rentre avec le nom du commanditaire et les rares captifs que Chagok accepte.
- **Jusqu'au pont :** 4 ou 5 cavaliers, qui s'arrêtent à distance pour ne pas alerter la garde.
- **[[🎭Sargaï]],** encore blessé, ne part pas ; il désigne [[👤Qadak]], un de ses officiers et ancien mentor.
- **Au départ :** un bref serment au nom de Djarga, devant la chamane.
- **Avant le pont :** Qadak leur remet un petit faucon sculpté dans l'os, avec le nom de L'Hospitalité des Steppes, et remarque que leurs tenues attireront l'œil. [[👤Chanua]] reconnaît le faucon et leur fait confiance d'emblée ; trouvé au pont, il prouve leur lien avec les Xiongnu.

### Le pont

- **La garnison :** 50 [[Soldat du Qin - Stat Bloc|soldats]] en tout. [[Du Shen - Officier du pont|L'officier]] reconnaît un PJ lié à l'armée du Zhao.
- **La question :** il demande où en est le convoi du Zhao destiné au prince, n'insiste pas si les PJ démentent et les laisse passer, car il en a l'ordre. Son second laisse filtrer la rumeur d'un présent très rare.
- **Le but :** annoncer le convoi, qui porte la [[🔱Cape des Brumes|Cape des Brumes]], et amener les joueurs à se demander pourquoi le Qin attend un convoi du Zhao, avec qui il est en guerre. Rester léger.
- **Han Ru** n'est pas évoqué ici.

Les soldats et les moyens d'alerte sont là pour dissuader la violence, sans l'interdire :

| Attitude des PJ | Réaction |
|---|---|
| explications crédibles | ils passent |
| explications confuses, faucon découvert ou tenues suspectes (ni paysans ni marchands, par exemple les tenues de l'escorte) | ils passent, mais un cavalier part les signaler à Quzhi |
| violence | le tambour prévient l'autre rive, un feu de signal alerte la ville |

Si la ville est déjà en alerte, l'accueil change ([[#L'alerte à Quzhi|tableau]]).

- **Fils :** Soldat (l'officier le reconnaît), Espionne (le nom de Qiao Wen au camp).

## 2. La cité rebelle

- **Fonction :** découvrir la ville, choisir ses alliés, préparer l'infiltration, intercepter ou non le convoi.
- **Matière :** brouillon § 23 à 274, la partie la plus détaillée ; [[🏰Quzhi]] ; [[🏮Cheng Jiao et Quzhi]].
- **À écrire :** l'interception du convoi (route, escorte, assassins), que le brouillon évoque sans la détailler. Elle est facultative : les PJ n'ont pas de raison d'attaquer.
- **La cape :** trois occasions de la récupérer ([[🔱Cape des Brumes#📍 Localisation]]).
- **Contraintes à garder :** muraille de plus de 10 mètres et murs de quartier de 5 mètres ; droit d'entrée de 5 pièces ; armes interdites en ville sous peine de mort ; couvre-feu à la tombée de la nuit.
- **Fils :** Soldat (l'intendant de la guilde, ci-dessous), Espionne (Lao Li ; la trace de Qiao Wen vers les haras), Exorciste (le prince malade ou maudit, selon Bruine), Archer (✳ la marque des haras de Sung sur les chevaux du convoi), Alchimiste (✳ des ingrédients déjà vus dans les remèdes du roi).

### L'intendant de la guilde

Il conduit le convoi. Ancien témoin à charge contre Han Ru, enrichi depuis, il donne au Soldat une raison personnelle de soupçonner la guilde et Sung.

- **Au palais :** les présents livrés, il attend la réponse du prince à l'invitation du coffre. Cheng Jiao le fait patienter jusqu'après la visite de [[👤Lü Buwei]], faute de savoir s'il devra rompre ouvertement, et le loge sous l'identité d'un simple négociant. C'est l'allié puissant qu'il garde dans sa manche.
- **La rencontre :** le palais recrute artisans, artistes et gardes avant la visite (§ 225). À une réception, l'intendant reconnaît le Soldat et le provoque, sur ce modèle : « Vous ne savez pas à qui vous avez affaire. Tu as sûrement entendu parler de Changping : demande donc au grand général Han Ru ce que ça fait de s'opposer aux mauvaises personnes. » Le Soldat doit encaisser sans trahir sa couverture.
- **Ensuite :** l'homme ne le dénonce pas tout de suite, sûr de pouvoir le faire quand il voudra.
- **Les assassins de Sung** peuvent entrer au palais dans sa suite.
- ✳ **Capturé,** il ne connaît qu'un intermédiaire, pas Sung.

### Le fuyard de la Griffe

Ne concerne que la partie où un homme de la Griffe a échappé aux PJ et peut les décrire.

- **Qui s'enfuit :**
  - Ma Kui lui-même, s'il échappe aux PJ ;
  - ou un de ses lieutenants. Si les PJ ont été très peu discrets, Ma Kui voit venir l'attaque de loin et dépêche un messager au galop, puis reste se battre à la tête de ses hommes, avant de comprendre qu'il n'a aucune chance.
- **Où il va :** à Quzhi. Il n'a pas accès au prince et doit attendre l'homme de confiance qui a apporté l'argent au camp, un officier du prince alors absent de la ville.
- **Ce qui l'arrête :** les PJ peuvent le rejoindre sur la route ([[01 - La traque#3. Après le camp|la poursuite]]) ou le retrouver en ville avant le retour de l'officier.
- ✳ **Sa cachette :** chez Lao Li, qui sait comment joindre le commanditaire (§ 108). Chanua, qui connaît la pègre, peut mettre les PJ sur sa piste.

### Les éclaireurs du prince

Sans nouvelles de la Griffe, Cheng Jiao envoie l'homme de confiance et quelques cavaliers au camp. Ils rentrent le sixième soir et rapportent que le camp est tombé et que la lettre a disparu, sans pouvoir décrire personne. Si le fuyard les attend, tout se recoupe et les PJ sont décrits.

✳ Les PJ peuvent croiser ces cavaliers sur la route du sud, les éviter, les suivre ou les arrêter. S'ils ne rentrent pas, le fuyard attend en vain et le prince reste sans nouvelles.

### L'alerte à Quzhi

Le monde avance sans les PJ. Noter la nuit où le camp tombe : c'est le jour 0, à l'acte I comme à l'acte II. L'officier rentre **au soir du jour 6** ; dès l'aube du jour 7, l'alerte est partout.

| Parcours des PJ | Ils passent le pont et entrent en ville | Temps pour trouver le fuyard |
|---|---|---|
| camp pris à l'acte II, puis le pont | au matin du jour 3 | près de quatre jours |
| camp pris à l'acte I, puis les Xiongnu, puis le pont | au matin du jour 6 | un jour |
| camp pris à l'acte II, puis la forêt, puis le pont | au matin du jour 7 | trop tard |
| tout autre détour ou repos prolongé | un jour de retard par jour perdu | à déduire |

- **Camp à l'acte I :** chevauchée vers les Faucons (jour 1), audience (jour 2), départ à l'aube et retour au fortin (jour 3), route du pont (jours 4 et 5).
- **Forêt :** deux jours de route, un sous les tertres, un pour se remettre. Un groupe qui repart sans se reposer gagne un jour.
- Ces durées suivent [[01 - La traque]], encore à valider.

| Lieu | Le camp est tombé, coupables inconnus | Le fuyard a parlé, les PJ sont décrits |
|---|---|---|
| Le pont | bagages fouillés, questions sur ce qu'ils ont vu au nord | ✳ l'officier les laisse passer sans rien laisser paraître et un cavalier les devance |
| Les portes de la ville | voyageurs venus du nord interrogés plus longuement | leur signalement circule : il leur faut d'autres tenues et une couverture solide, ou entrer séparément |
| L'auberge de Chanua | une visite de la garde, sans cible précise | surveillée |
| Le palais | garde renforcée autour du prince | ceux qu'il recrute avant la visite sont examinés de près |

L'alerte rend la mission plus difficile sans la fermer : chaque lieu garde au moins un passage. Le fuyard ne décrit que ceux qu'il a vus.

### Les lieux (plan du brouillon)

| Quartier | Lieux, avec leur numéro sur le plan |
|---|---|
| Central | 1 palais · 2 bureau de Fen Shudi |
| Artisans | 3 bureau de Pinceau Perspicace · 4 bibliothèque · 5 entrée des égouts |
| Pauvre et étranger | 6 auberge l'Hospitalité des Steppes · 7 le chat Fripouille |
| Nobles | 8 le Phénix Blanc · 9 jardin des cerisiers · 10 domaine de Fen Shudi |
| Populaire | 11 marché · 12 concours de nouilles · 13 jeu des allumettes |
| Militaire, au nord | la caserne |

### Les contacts

| PNJ | Ce qu'il apporte | À savoir | Brouillon |
|---|---|---|---|
| [[👤Fen Shudi]] | plans du palais, organisation de la garde, annonce du convoi et de la visite | craint pour sa vie et promet peu ; teste les PJ par un débat de quatre écoles | § 60-61, 218-226, 252-268 |
| Pinceau Perspicace | rumeurs, plans du quartier, armes introduites au palais | espion du Zhao : ce qu'on lui confie remonte au censorat, donc au roi et à Sung | § 62, 194-200 |
| Chanua | gîte, caches, chevaux, sortie par les égouts | demande en échange de porter son rapport aux Xiongnu | § 63, 109-181 |
| Bruine de Printemps | accès au palais, projets du prince | l'aime, et n'aide que pour le sauver | § 233-251 |
| Lao Li | moyen de joindre le commanditaire des brigands | marchand d'esclaves, qui retient Xiao Mei et deux autres filles | § 105-108 |

### Les à-côtés

- **Marché** (§ 73-84) : objets prétendus magiques, à tirer au dé.
- **Jeu des allumettes** (§ 85-92) : une arnaque, avec sa règle.
- **Concours de nouilles** (§ 93-102).
- **Le chat Fripouille** (§ 105-108) : il mène à Lao Li et à Xiao Mei ; le vieux voisin offre ensuite une barge qui évite le pont au retour.
- **Égouts** (§ 116-181, 187-193) : 20 directions à retenir, grisou, grille au bout, poursuite par la montée des eaux.
- **Bibliothèque** (§ 201-217) : exemplaire incomplet de *La chute des cinq légendes*, sur Wei Song, Fu Hao, Shen Tai et Sima Zian.

## 3. Le palais

- **Fonction :** atteindre le prince, ouvrir le coffre, descendre au tombeau, ressortir avec lui.
- **Matière :** brouillon § 64 à 66 (habitudes du prince), 227 à 230 et 275 à 321 ; [[🛕Palais de Quzhi]] ; [[📊Cheng Jiao]] ; [[📊Fan Yuqi]].
- **La garde :** 200 soldats, dont une centaine dehors, et 30 à l'intérieur au premier étage ; six tours. Au deuxième étage, la nuit, Fan Yuqi, cinq gardes d'élite et un alchimiste ; au troisième, le prince, deux maîtres assassins, deux guerriers et un maître alchimiste. En cas d'alerte, voir la section 2.
- **Accès discret :** un passage secret mène d'une tour à la caserne, connu du prince, du magistrat et du général.
- **Le coffre :** serrure à combinaison qui se bloque après trop d'essais ; le forcer détruit les documents, pas l'artefact.
- **Sous le palais :** fresque des cinq éléments, couloir qui bascule, dalles du zodiaque, cercueil de Shen Tai, bassin de lave, éventails sur un pilier, jeune dragon en dessous.
- **Fils :** Soldat (le coffre, l'intendant), Espionne ([[🔱Ailes Ecarlates|Ailes Écarlates]]), Exorciste (le Qi perturbé), Archer (✳ le sceau des chevaux sur le convoi), Alchimiste (le poison, chez les alchimistes).
- **Les archives :** leur exemplaire complet du livre nomme Shen Tai parmi les cinq. ✳ Le prince ne l'a pas lu, ou n'y voit qu'une légende.
- **Armes :** Ailes Écarlates, et la [[🔱Cape des Brumes|Cape des Brumes]] dans le coffre.

## 4. La vengeance

- **Fonction :** ramener ou non le prince à travers la forêt, et en finir avec Fu Hao.
- **Matière :** [[Mission - Le Mausolée de Fu Hao#🧠 Les deux états de connaissance]], après Quzhi ; [[📊Fu Hao — Démone]] ; [[Épouse de Fu Hao - Revenante nuptiale]]. La fiche [[Combat_Fu_Hao]] sera refaite : ne pas la modifier sans demande.
- **À écrire :** tout le voyage, que le brouillon ne contient pas : qui tente de reprendre le prisonnier (Fan Yuqi, les assassins), ce que Wukong dit aux PJ.
- **Fils :** Exorciste (la nature de Fu Hao), Archer (Wei Song sur les fresques), Espionne (✳ Shen Tai et la Montagne du Tambour).
- **Arme :** [[🔱Cœur-de-Montagne]].

## Épilogue

- Le sort du prince et la vengeance xiongnu, la preuve que la forêt est purifiée, la signature du pacte.
- L'arc [[🔱Brasier des Steppes|Brasier des Steppes]], s'il n'a pas été négocié avant ; le [[🔱Bâton aux Dix Mille Formes|bâton]], si l'Alchimiste est joué ; le rituel de Wukong.
- La première scène du [[Acte III - Les héritiers du Serpent|premier jet de l'acte III]] se joue ici ; l'acte III commencerait alors avec l'envoyé de la guilde.

## ⚠️ Ce qui doit changer dans le brouillon

| Le brouillon dit | Ce qui vaut aujourd'hui |
|---|---|
| le sceau de Cheng Jiao est « mineur » | c'est l'une des cinq parts |
| Fu Hao est un « Fang Shi » | un jiang shi |
| « Yan Fuqi », « Sung Cho Kuang » | Fan Yuqi, Sung Cho-Kuan |
| le coffre prouve la trahison de Sung | de forts soupçons sur la guilde, sans preuve contre lui |
| le chef de la guilde invite le prince dans son domaine | ✳ une invitation sans nom, au sceau de la guilde |
| la fillette est cherchée par son grand-père | c'est Xiao Mei, cherchée par un vieux voisin |
| le marché vend une « cape de brume » fumigène | ✳ la renommer, pour ne pas la confondre avec la Cape des Brumes |
| « Pjs », « Chine », « mongols », « checkpoint » | « PJ », Zhongguo, nomades, poste de contrôle |
| des pigeons voyageurs avertissent Quzhi (§ 16) | pas de pigeons, leur usage n'étant pas attesté : un cavalier, ou un feu de signal |
| des cors avertissent l'autre rive (§ 16) | un tambour |
| Chanua envoie ses rapports par un faucon messager (§ 114) | ✳ pas d'oiseau messager, comme pour les pigeons |
| tests notés « SR 7 » ou « (9) » | `Aspect + Talent — difficulté` |
| objets du marché payés en pièces d'or | le barème des pièces et du tael |
| Fen Shudi, Pinceau et Chanua décrits deux ou trois fois | une fiche par PNJ, à laquelle le scénario renvoie |

Deux textes sont inachevés : le quartier des artisans (§ 186) et la liste des courtisanes (§ 241).

## 🧩 Ce qui manque pour écrire

| À créer | Détail |
|---|---|
| Fiches de PNJ | Pinceau Perspicace, Lao Li, le vieux voisin de Xiao Mei, l'intendant de la guilde |
| Statistiques | gardes d'élite, maîtres assassins, alchimistes, assassins du convoi, brigands de la ville, jeune dragon. Existent déjà : prince, général, Fu Hao, revenantes, brigands de la Griffe, [[Guerrier xiongnu - Stat Bloc]], soldats et officiers du Qin |
| Énigmes | fresque des cinq éléments, coffre, dalles du zodiaque, accès aux éventails : le brouillon les nomme, aucune n'est écrite |
| Plans | le palais n'a qu'une image d'inspiration (un château aux légendes en anglais, § 275), à adapter |
| Contexte | le brouillon annonce un « nouveau dragon » et un « roi illégitime » (§ 8-9) sans les développer |

### Carte du brouillon

| § | Contenu |
|---|---|
| 0-9 | personnages et contexte |
| 10-22 | la route et le pont |
| 23-56 | la cité, puis l'entrée en ville, avec un texte à lire |
| 57-66 | la mission, les contacts en résumé, les habitudes du prince |
| 67-104 | plan de la ville, quartiers populaire et pauvre, jeux |
| 105-181 | Fripouille et Lao Li, l'auberge, les égouts |
| 182-217 | artisans, entrée des égouts, Pinceau, bibliothèque |
| 218-274 | quartier central, nobles, Phénix Blanc, jardin, caserne |
| 275-310 | le palais, sa garde, le coffre |
| 311-321 | sous le palais |

Trois images : une vue de la ville (avant le § 32), le plan des quartiers (avant le § 68), le château (avant le § 276).

## 🔭 Ce que l'acte II laisse à l'acte III

À relever à la fin de l'acte, car l'acte III en dépend :

- Cheng Jiao : mort, livré ou vivant ; sceau brisé ou non, et comment.
- Fu Hao : disparue ou laissée.
- Armes obtenues ou manquées ; dette envers Wukong.
- Documents du coffre gardés ou détruits ; invitation.
- Ce que l'Alchimiste a du poison : échantillon, recette, témoin.
- La trace de Qiao Wen.
- L'intendant de la guilde : libre, capturé ou mort.
- Fan Yuqi : vivant ou mort, allié ou ennemi.
- L'alliance : pacte signé ou non, humeur de Chagok.
- Le nombre de sceaux brisés.

## 💬 Pour ouvrir une nouvelle conversation

> Tu travailles sur mon vault Obsidian de la campagne Qin « Les Cinq Légendes ». Lis `AGENTS.md` à la racine, puis « Cadrage de l'acte II » et ce qu'il demande de lire. Nous écrivons l'acte II partie par partie, en commençant par la traque. Avant d'écrire, pose-moi les questions ouvertes qui la concernent.

## Points à trancher

> [!question]
> 1. **Le prince pris vivant :** livre-t-il ce qu'il soupçonne sur la maladie du roi ? ✳ Il se tait de lui-même, car parler serait avouer un régicide. Les PJ peuvent le faire céder au prix d'une épreuve difficile, ce qui leur donne une avance pour sauver le roi à l'acte III.
> 2. **L'invitation :** porte-t-elle un nom ? ✳ Non, seulement le sceau de la guilde : le prince sait d'où elle vient, les PJ ne peuvent que soupçonner.
> 3. **Nom à donner :** l'intendant de la guilde.
> 4. **Le fuyard de la Griffe :** sa cachette à Quzhi (✳ chez Lao Li) et le nom de l'officier qu'il attend.
