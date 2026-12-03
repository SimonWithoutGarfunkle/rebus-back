# Catalogue d'illustrations

- `catalogue.csv` : une ligne par mot, avec son image, ce qu'elle représente et sa source.
- `images/` : les illustrations, nommées d'après le mot sans accents (`nœud` → `noeud.png`).
- `accents.csv` et `corrections.csv` : les tables de correction des mots tapés sans accents ou mal écrits (voir [Tables de correction](#tables-de-correction)).

## Format de `catalogue.csv`

Fichier texte en UTF-8 (un BOM est accepté), champs séparés par des virgules, une première ligne d'en-tête avec cinq colonnes, dans n'importe quel ordre :

| Colonne | Obligatoire | Contenu |
| --- | --- | --- |
| `mot` | oui | le mot illustré (`chat`) |
| `image` | oui | chemin de l'image, relatif à ce dossier (`images/chat.png`) |
| `illustration` | non | ce que montre l'image, pour information |
| `source` | non | provenance de l'image, pour information |
| `prononciation` | non | prononciation à utiliser à la place de celle d'eSpeak |

Les espaces au début et à la fin d'un champ sont ignorés. Une ligne peut omettre ses derniers champs, qui valent alors vide, mais pas en avoir plus que l'en-tête.

### Prononciation

Sans `prononciation`, les unités sonores du mot sont calculées par eSpeak, comme pour une phrase. Quand eSpeak se trompe sur un mot, la colonne `prononciation` le remplace : les phonèmes en API, séparés par des espaces, comme la ligne « Phonèmes » de `uv run rebus explain` (`s ɛ ʁ` pour « serre »).

Seuls ces phonèmes sont acceptés :

- voyelles : `a ɑ e ɛ i o ɔ u y ø œ ə ɑ̃ ɛ̃ ɔ̃ œ̃` ;
- consonnes et semi-voyelles : `p b t d k ɡ f v s z ʃ ʒ m n ɲ ŋ l ʁ j w ɥ tʃ dʒ`.

Attention au `ɡ` de l'API, qui n'est pas le `g` du clavier, et au `ʁ`, qui n'est pas un `r`.

#### Prononciation forcée

La colonne sert aussi à rattacher une image à un son proche, faute de mot dessinable. Le moteur compte alors la correspondance comme exacte : c'est au catalogue de rester déchiffrable. Deux cas :

- **Forçage léger, accepté** : on ignore une consonne finale (`sac` lu `s a`, `dard` lu `d a`) ou on rapproche une voyelle (`zen` lu `z ɑ̃`).
- **Forçage lourd, refusé** : syllabe entière ignorée (`zéro` lu `z e`), voyelle changée en plus (`zombie` lu `z œ̃`) ou mot sans rapport avec le son (`zzz` lu `z a`). Ces entrées ont été retirées le 26 novembre 2026 : les testeurs n'arrivaient pas à les déchiffrer.

Exception : un forçage lourd peut être gardé volontairement (private joke, mot propre au groupe) s'il figure dans la liste ci-dessous, avec sa raison.

Forçages lourds assumés : aucun pour l'instant.

### Règles de validation

- `mot` et `image` ne sont pas vides.
- L'image est en PNG ou en WebP, d'après son extension, et le fichier existe.
- Chaque entrée fait une ou deux unités sonores : `éléphant` (trois unités) ou une prononciation sans voyelle sont refusés.
- Un même mot ou un même son peut figurer sur plusieurs lignes, avec des images différentes (`ver`, `verre`).

Une seule ligne invalide fait refuser tout le catalogue. L'erreur liste tous les problèmes, chacun avec son numéro de ligne (l'en-tête est la ligne 1), le mot et la cause.

### Vérifier le catalogue

```
uv run rebus catalogue
```

La commande affiche le nombre d'entrées, ou la liste des erreurs avec le code de sortie 1. La suite de tests (`uv run pytest`) charge aussi le catalogue et échoue s'il est invalide.

## Premier lot

201 entrées en PNG 256 × 256 px sur fond transparent : 151 mots d'une unité sonore et 50 de deux unités.

- 200 emojis [Noto Emoji 3D](https://github.com/googlefonts/noto-emoji) de Google. Licence du dépôt d'origine : SIL Open Font License 1.1 (`LICENSE-noto-emoji.txt`). Son README indique encore Apache 2.0 pour les images. Les deux licences autorisent la réutilisation.
- `geai` : planche de J. G. Keulemans (1869, domaine public) trouvée sur Wikimedia Commons, détourée. Lien dans la colonne `source`.

## Ajouts

Mêmes dimensions que le premier lot. Les liens sont dans la colonne `source`.

- `vu` : emoji Noto Emoji 3D « yeux » (👀), mêmes licences que le premier lot.
- `sim` : icône « sim card » du pack Flat Color Icons d'Icons8, sous licence MIT, sans attribution requise.
- `tiers` : « PieChartFractionOneThirdSplit » de Iago One, sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), redimensionnée. La version du catalogue reste sous cette licence.
- `faon` : gravure de Pearson Scott Foresman (domaine public), détourée.
- `claude` : symbole de Claude d'Anthropic, rendu PNG du SVG de Wikimedia Commons versé sous CC0. Le logo reste une marque d'Anthropic : l'usage ici est privé.
- `mare` : composition maison des emojis Noto Emoji 3D `poisson` et `leurre` (canne à pêche) sur un plan d'eau dessiné avec Pillow, mêmes licences que le premier lot.
- `marche` : composition maison des emojis Noto Emoji 3D « personne qui marche » (🚶, retourné) et « montagne » (⛰️), mêmes licences que le premier lot.
- `pli` : feuille pliée en accordéon, dessinée avec Pillow pour le catalogue, dans les tons des emojis papier de Noto.
- `tare` (balance ⚖️), `soir` (voie lactée 🌌), `monde` (globe 🌎) : emojis Noto Emoji 3D, mêmes licences que le premier lot.
- `jour` (calendrier 📅 avec le jour entouré en rouge) et `trot` (cheval au galop 🐎 avec des traits de vitesse) : emojis Noto Emoji 3D retouchés avec Pillow, mêmes licences.
- `bon` : affiche de western dessinée avec Pillow, « ?, la Brute et le Truand », avec deux cactus Noto Emoji 3D. Clin d'œil au titre du film, sans reprendre son affiche, qui est protégée.
- `malle` : « Treasure chest » de Jomar Abordo, sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), détourée et redimensionnée. La version du catalogue reste sous cette licence.
- `do`, `ré`, `mi`, `fa`, `sol`, `la`, `si` : composition maison de l'emoji Noto Emoji 3D « partition » (🎼, sans son crochet gauche et avec des lignes allongées) et d'une croche tirée de « notes de musique » (🎶), posée à sa place en clé de sol, du do sur sa ligne supplémentaire au si sur la 3e ligne, mêmes licences que le premier lot. Les emojis seuls ne permettaient pas de savoir quelle note était représentée. `do` porte la prononciation `d o` : seul, eSpeak le lit « dou ». Pour la même raison, `corrections.csv` réécrit « do » tapé dans une phrase en « dô ».
- `pou` : « A head louse (Pediculus humanus) », dessin en couleur d'Amedeo John Engel Terzi, Wellcome Collection, sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), détouré et redimensionné. Il remplace l'emoji scarabée, qu'on ne reconnaissait pas comme un pou.
- `thon` : illustration de thon rouge (*Thunnus thynnus*), domaine public, centrée sans redimensionnement. Elle remplace l'emoji boîte de conserve, qu'on lisait « tomate ».
- `lance` : lance de tournoi dessinée avec Pillow pour le catalogue, rattachée au son « lan » (`l ɑ̃`, coda ignorée).
- `bu` : emoji Noto Emoji 3D « verre à whisky » (🥃) vidé de son liquide avec Pillow, mêmes licences que le premier lot.

### Sons fréquents (17 novembre 2026)

96 emojis Noto Emoji 3D, mêmes licences que le premier lot, pour couvrir les sons du top 100 de `docs/sons-frequents.md` qui n'avaient pas d'image :

- les lettres A à Z sauf W (trois unités sonores), sous les mots `A`… `Z`, fichiers `lettre-a.png`… ;
- un emoji par son manquant. Faute de nom dessinable, beaucoup sont des approximations assumées, rattachées au son par la colonne `prononciation` : `vous` (index pointé), `sac` lu `s a` (sac à dos), `seuil` lu `s œ` (porte), `zen` lu `z ɑ̃`… Les forçages lourds de ce lot (`zzz`, `zéro`, `nana`, `pourri`, `kiwi`, `micro`, `jaguar`, `zombie`) ont été retirés le 26 novembre 2026 (voir [Prononciation forcée](#prononciation-forcée)).

## Remplacer ou ajouter une image

- Format PNG ou WebP, carré, autour de 256 px, sur fond transparent ou uni.
- Remplacer : écraser le fichier, puis mettre à jour `illustration` et `source` (et `image` si l'extension change).
- Ajouter : une image dans `images/` et une ligne dans `catalogue.csv`, puis lancer `uv run rebus catalogue`. Le mot doit faire une ou deux unités sonores. Si eSpeak se trompe sur sa prononciation, renseigner `prononciation`.

## Tables de correction

Avant la phonétisation, le moteur remplace chaque mot de la phrase (une suite de lettres, sans tenir compte de la casse) qui figure dans une des deux tables par sa correction : « ca va » est lu « ça va », « cest pas » est lu « c'est pas ». Les mots du catalogue ne sont pas corrigés.

- `accents.csv` : générée depuis Lexique 3.83, à ne pas modifier à la main.
- `corrections.csv` : écrite à la main, pour ce que Lexique ne couvre pas. Quand une faute figure dans les deux tables, c'est `corrections.csv` qui l'emporte. Une ligne dont la correction est identique à la faute protège donc un mot de la table générée : avec `the,the`, « the », absent de Lexique, n'est pas lu « thé ».

### Format

Fichiers texte en UTF-8 (un BOM est accepté), champs séparés par des virgules, une première ligne d'en-tête avec deux colonnes, dans n'importe quel ordre :

| Colonne | Contenu |
| --- | --- |
| `faute` | le mot tel qu'il est tapé, en lettres seulement (`cest`) |
| `correction` | ce que le moteur lit à la place ; elle peut contenir une apostrophe ou plusieurs mots (`c'est`) |

Les espaces au début et à la fin d'un champ sont ignorés.

### Règles de validation

- `faute` et `correction` ne sont pas vides.
- `faute` ne contient que des lettres : ni apostrophe, ni espace, ni chiffre.
- Une même faute ne figure qu'une fois dans un fichier, sans tenir compte de la casse (`ca` et `CA` sont la même faute).

Une seule ligne invalide fait refuser la table, et le moteur refuse alors toute phrase. L'erreur liste tous les problèmes, chacun avec le fichier, son numéro de ligne (l'en-tête est la ligne 1), la faute et la cause. Une table absente donne une erreur qui nomme le fichier. La suite de tests charge les deux tables et échoue si l'une est invalide.

### Régénérer `accents.csv`

Une forme de Lexique qui porte un accent ou une cédille donne une entrée, de sa forme sans accents vers elle, seulement si cette forme sans accents n'est pas elle-même dans Lexique : « ca » → « ça », mais rien pour « mange », qui est un mot. Ne sont retenues que les formes faites de lettres (pas `aide-mémoire`) et d'au moins une occurrence par million. La fréquence d'une forme est la somme, sur ses lignes de Lexique, de `freqfilms2 + freqlivres`. Quand plusieurs formes ont la même forme sans accents, c'est la plus fréquente qui l'emporte (`ça` plutôt que `çà`).

1. Télécharger <http://www.lexique.org/databases/Lexique383/Lexique383.zip> et en extraire `Lexique383.tsv`, hors du dépôt : ce fichier de 25 Mo n'est pas versionné.
2. Lancer :

   ```
   uv run rebus accents chemin/vers/Lexique383.tsv
   ```

La commande réécrit `accents.csv` et affiche son nombre d'entrées. Si le fichier est introuvable ou qu'il lui manque une des colonnes `ortho`, `freqfilms2` ou `freqlivres`, elle affiche l'erreur, sort avec le code 1 et laisse `accents.csv` intact.

### Attribution

`accents.csv` est tiré de [Lexique 3.83](http://www.lexique.org/), de Boris New, Christophe Pallier et al., sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Le fichier généré reste sous cette licence, comme l'image `tiers`.

- New, B., Pallier, C., Brysbaert, M., Ferrand, L. (2004). Lexique 2 : A New French Lexical Database. *Behavior Research Methods, Instruments, & Computers*, 36 (3), 516-524.
