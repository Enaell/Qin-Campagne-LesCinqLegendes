
_Test
```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
s{_Tests(*SKIP)(*F)|\b(?:Test|Tests)\b}{_Tests}g;
'
```

_Combat
```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e ' s{_Combat(*SKIP)(*F)|\b(?:Combat|Combats)\b}{_Combat}g; '
```

## Remplacer _🪷Aspects par leur liens

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
s{
    \[\[_🪷Aspects\]\](*SKIP)(*F)
    |
    \[\[(?:Aspect|Aspects)\]\]
    |
    \[\[[^\]\n]+\]\](*SKIP)(*F)
    |
    (?<![\p{L}\p{N}_])(?:Aspects|Aspect|_🪷Aspects)(?![\p{L}\p{N}_])
}{[[_🪷Aspects]]}gx;
'
```

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
s{\[\[(?:⚙️Métal|💧Eau|🪨Terre|🌳Bois|🔥Feu)\]\](*SKIP)(*F)|\bMétal\b}{[[⚙️Métal]]}g;
s{\[\[(?:⚙️Métal|💧Eau|🪨Terre|🌳Bois|🔥Feu)\]\](*SKIP)(*F)|\bEau\b}{[[💧Eau]]}g;
s{\[\[(?:⚙️Métal|💧Eau|🪨Terre|🌳Bois|🔥Feu)\]\](*SKIP)(*F)|\bTerre\b}{[[🪨Terre]]}g;
s{\[\[(?:⚙️Métal|💧Eau|🪨Terre|🌳Bois|🔥Feu)\]\](*SKIP)(*F)|\bBois\b}{[[🌳Bois]]}g;
s{\[\[(?:⚙️Métal|💧Eau|🪨Terre|🌳Bois|🔥Feu)\]\](*SKIP)(*F)|\bFeu\b}{[[🔥Feu]]}g;
'
```

## Remplacer _📚Talents par leur liens

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
s{_📚Talents(*SKIP)(*F)|\b(?:_📚Talents|_📚Talents)\b}{_📚Talents}g;
'
```

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
my %icon = (
    "Architecture" => "🌳",
    "Bureaucratie" => "🌳",
    "Calligraphie" => "🌳",
    "Herboristerie" => "🌳",
    "Histoire" => "🌳",
    "Investigation" => "🌳",
    "Littérature" => "🌳",
    "Loi" => "🌳",
    "Médecine" => "🌳",
    "Navigation" => "🌳",
    "Perception" => "🌳",
    "Savoir" => "🌳",
    "Sciences" => "🌳",

    "Arts" => "🔥",
    "Comédie" => "🔥",
    "Commerce" => "🔥",
    "Commandement" => "🔥",
    "Danse" => "🔥",
    "Diplomatie" => "🔥",
    "Éloquence" => "🔥",
    "Etiquette" => "🔥",
    "Héraldique" => "🔥",
    "Intimidation" => "🔥",
    "Jeux" => "🔥",
    "Langues" => "🔥",
    "Musique" => "🔥",
    "Séduction" => "🔥",

    "Alchimie externe" => "🪨",
    "Alchimie interne" => "🪨",
    "Divination" => "🪨",
    "Empathie" => "🪨",
    "Exorcisme" => "🪨",
    "Légendes" => "🪨",
    "Méditation" => "🪨",
    "Taoïsme" => "🪨",
    "Théologie" => "🪨",

    "Armes improvisées" => "⚙️",
    "Art de la Guerre" => "⚙️",
    "Bàngshù (Bâton)" => "⚙️",
    "Boxe" => "⚙️",
    "ChuiShù (Masse d'\''arme)" => "⚙️",
    "Daoshù (Poignard)" => "⚙️",
    "Dùnshù (Bouclier)" => "⚙️",
    "Gongshù (tir à l’arc)" => "⚙️",
    "Jiànshù (Escrime)" => "⚙️",
    "Lancer" => "⚙️",
    "Nushù (Arbalète)" => "⚙️",
    "Qiangshù (Armes d’hast)" => "⚙️",

    "Acrobaties" => "💧",
    "Artisanat" => "💧",
    "Discrétion" => "💧",
    "Escalade" => "💧",
    "Équitation" => "💧",
    "Esquive" => "💧",
    "Forge" => "💧",
    "Larcins" => "💧",
    "Natation" => "💧",
    "Survie" => "💧"
);

my $re = join "|",
    map { quotemeta($_) }
    sort { length($b) <=> length($a) }
    keys %icon;

s{
    \[\[[^\]\n]+\]\](*SKIP)(*F)
    |
    (?<![\p{L}\p{N}_])($re)(?![\p{L}\p{N}_])
}{"[[" . $icon{$1} . $1 . "]]"}gex;
'
```

## Remplacer _☯️Taos par leur liens

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
s{
    \[\[[^\]\n]+\]\](*SKIP)(*F)
    |
    \[_☯️Taos\]\(_☯️Taos\)(*SKIP)(*F)
    |
    \b(?:Tao|Taos)\b(?!\s+(?:de|des|du)\b)
}{[_☯️Taos](_☯️Taos)}gx;
'
```

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
my @taos = (
    "Tao de l'\''Esprit clair",
    "Tao de l'\''Ombre dissimulée",
    "Tao de l'\''Œil intérieur",
    "Tao de la Création inspirée",
    "Tao de la Force insufflée",
    "Tao de la Foudre soudaine",
    "Tao de la Présence sereine",
    "Tao des Dix Mille Mains",
    "Tao des Mille Abeilles",
    "Tao des Six Directions",
    "Tao du Bouclier invisible",
    "Tao du Corps renforcé",
    "Tao du Pas léger",
    "Tao du Souffle destructeur",
    "Tao du Yin et du Yang"
);

my $re = join "|",
    map { quotemeta($_) }
    sort { length($b) <=> length($a) }
    @taos;

s{
    \[\[[^\]\n]+\]\](*SKIP)(*F)
    |
    (?<![\p{L}\p{N}_])($re)(?![\p{L}\p{N}_])
}{"[[☯️" . $1 . "]]"}gex;
'
```

## Remplacer _✨Magie par leur liens

### _✨Alchimie externe

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
my @sorts = (
    "Purifier le Champ de Cinabre",
    "Le Silence du Lac",
    "Réconcilier Tigre et Dragon",
    "La Fourrure du Lièvre",
    "Repousser la Vermine",
    "Garder la Rivière pure",

    "Du Bourgeon à la Fleur",
    "Faire se lever les Vents de la Terre et du Ciel",
    "Geler la Rivière",
    "Nourrir le Guerrier d\x{27}Argile",
    "Supplice des Mille Aiguilles de Fer",
    "Le Cuir du Bœuf",
    "Maîtriser le Chien sauvage",
    "Réparer le Seau percé",

    "Dissoudre le Venin",
    "Rendre sa Sève à l\x{27}Arbre mort",
    "L\x{27}Eau dévorante",
    "Corrompre le Vent",
    "Élixir",
    "Le Parfum du Lotus",
    "La Peau de la Fiancée",

    "De la Fleur à la Graine",
    "Renouveler le Souffle",
    "Poudre de Tonnerre",
    "Fleur d\x{27}Élixir",
    "La Chair de la Montagne",
    "Apaiser la Fureur du Monde",
    "Respirer l\x{27}Haleine du Dragon"
);

my $re = join "|",
    map { quotemeta($_) }
    sort { length($b) <=> length($a) }
    @sorts;

s{
    \[\[[^\]\n]+\]\](*SKIP)(*F)
    |
    (?<![\p{L}\p{N}_])($re)(?![\p{L}\p{N}_])
}{"[[✨" . $1 . "]]"}gex;
'
```

### _✨Alchimie interne

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
my @sorts = (
    "Sommeil éveillé",
    "Le Chi est le Souffle de la Vie",
    "Élixir de guérison",
    "Nourriture spirituelle",
    "Union du Yin et du Yang",

    "Couper le Souffle",
    "Respiration intérieure",
    "Transmettre le Souffle",
    "Ranimer la Flamme de la Vie",
    "Auscultation par les Souffles",
    "Souplesse du Bois",
    "Inamovibilité du Métal",

    "Sceller l\x{27}Énergie interne",
    "Explorer les Univers",
    "Voyager au-delà du Corps",
    "Transparence de l\x{27}Eau",
    "Harmonie avec les Éléments",

    "Évanescence du Feu",
    "Fusion avec la Terre",
    "Canaliser la Fureur des Éléments",
    "Se placer sous la Protection des Éléments",
    "Synthétiser le Principe de Vie"
);

my $re = join "|",
    map { quotemeta($_) }
    sort { length($b) <=> length($a) }
    @sorts;

s{
    \[\[[^\]\n]+\]\](*SKIP)(*F)
    |
    (?<![\p{L}\p{N}_])($re)(?![\p{L}\p{N}_])
}{"[[✨" . $1 . "]]"}gex;
'
```

### _✨Divination

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
my @sorts = (
    "Funestes Présages",
    "Lecture astrale",
    "Rythme du Taiji",
    "Sentir le Monde",
    "À l\x{27}Écoute de la Nature",

    "Divine Craquelure",
    "Thème astral",
    "Sentir les Remous du Fleuve",
    "Protection des Cinq Gardiens",
    "Sur le Chemin des Sources jaunes",
    "Demeure des Ancêtres",

    "Oracle des Mutations",
    "La Voix des Songes",
    "Les Yeux du Ciel et de la Terre",
    "Parler aux Divinités intermédiaires",

    "Miroir de l\x{27}Eau",
    "Miroir du Sang",
    "Sur la Piste du Dragon",
    "Organiser les Flux",
    "Communier avec les Êtres célestes",
    "Ouvrir les Portes de son Corps"
);

my $re = join "|",
    map { quotemeta($_) }
    sort { length($b) <=> length($a) }
    @sorts;

s{
    \[\[[^\]\n]+\]\](*SKIP)(*F)
    |
    (?<![\p{L}\p{N}_])($re)(?![\p{L}\p{N}_])
}{"[[✨" . $1 . "]]"}gex;
'
```

### _✨Exorcisme

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
my @sorts = (
    "Bénédiction du Bois",
    "Tenir le Soleil dans sa Main",
    "Boussole à Esprits",
    "Reflet de la Vérité",
    "Sens du Yin",

    "Voir au-delà du Voile",
    "Musique céleste",
    "Protéger l\x{27}Âme et le Corps",
    "Talisman de contrôle des Esprits égarés",
    "Dissiper les Âmes spectrales",

    "L\x{27}Eau qui devient Feu",
    "Courroux des Dieux vengeurs",
    "Malédiction abjecte",
    "Amulette de Préservation",
    "Talisman de protection contre les Âmes pécheresses",

    "Enfermer les Mauvais Esprits",
    "Combattre les Mauvais Sorts",
    "Sceau entre la Terre et le Ciel",
    "Questionner l\x{27}Au-delà",
    "Rituel d\x{27}Exorcisme"
);

my $re = join "|",
    map { quotemeta($_) }
    sort { length($b) <=> length($a) }
    @sorts;

s{
    \[\[[^\]\n]+\]\](*SKIP)(*F)
    |
    (?<![\p{L}\p{N}_])($re)(?![\p{L}\p{N}_])
}{"[[✨" . $1 . "]]"}gex;
'
```

## Remplacer _🌑Pouvoirs occultes par leur liens

```
find . -type f -name '*.md' -print0 | xargs -0 -r perl -Mutf8 -CSDA -pi -e '
my @pouvoirs = (
    "Arme naturelle",
    "Armure naturelle",
    "Change-forme",
    "Illusion",
    "Immatérialité",
    "Invisibilité",
    "Invulnérabilité",
    "Possession",
    "Terreur",
    "Vampirisme",
    "Vol"
);

my $re = join "|",
    map { quotemeta($_) }
    sort { length($b) <=> length($a) }
    @pouvoirs;

s{
    \[\[[^\]\n]+\]\](*SKIP)(*F)
    |
    (?<![\p{L}\p{N}_])($re)(?![\p{L}\p{N}_])
}{"[[🌑" . $1 . "]]"}gex;
'
```