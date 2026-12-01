# Sons fréquents et couverture du catalogue

Mesure du 7 novembre 2026, avant l'intégration Slack (F9) : quels sons le catalogue doit-il illustrer en priorité ? Elle vient d'un script jetable, hors du dépôt, comme les prototypes de `decisions.md`.

## En bref

- **Aujourd'hui, 30 % des unités sonores finissent en image.** Mesure faite sur 199 994 répliques de films, avec le moteur complet (images simples et doubles, approximations de F6b). Tatoeba donne 32 %. C'est du même ordre que les 38 % de la planche F5.
- **Peu de sons font l'essentiel.** Le corpus contient 6 550 sons distincts, mais les 100 plus fréquents font 67 % de tout ce qui se prononce, et les 500 premiers 91 %.
- **Couverture par le catalogue actuel (image exacte) :** 22 sons du top 100, qui pèsent 31 % de ses occurrences, et 71 sons du top 500 (27 % de ses occurrences).
- **Les lettres de C3 font passer à 40 %**, et 28 images faciles en plus (liste plus bas) à 55 %.
- **Le reste bute sur des syllabes grammaticales qu'aucun nom ne permet de dessiner :** `vu` (vous), `ty` (tu), `lə` (le), `sa` (ça), `sə` (ce), `mɑ̃` (comment, -ment), `kɔ` (comme), `di` (dit), et les liaisons `za`, `ze`, `zɑ̃` (vous avez, vous êtes, vous en). Même avec une image pour chacun des 100 sons manquants les plus fréquents, la couverture plafonnerait à 90 %.

## Couverture

### Par son

Un son est couvert quand une image d'une seule unité du catalogue se prononce exactement pareil, après neutralisation (S0 §4). Les images doubles ne comptent pas ici, puisqu'elles ne couvrent un son que s'il est suivi du bon voisin. Entre parenthèses, la part des occurrences de ces sons qui est couverte.

| | Top 100 | Top 500 |
| --- | --- | --- |
| Part de toutes les unités prononcées | 67 % | 91 % |
| Sons couverts par le catalogue actuel (image exacte) | 22 / 100 (31 %) | 71 / 500 (27 %) |
| … en ajoutant les lettres de C3 | 28 / 100 (42 %) | 85 / 500 (36 %) |
| … en acceptant aussi la coda ignorée (F6b) | 31 / 100 (43 %) | 155 / 500 (40 %) |

### Avec le moteur complet

Part des unités sonores rendues par une image, en rejouant le choix du moteur phrase par phrase. Les quatre dernières lignes sont un plafond théorique : elles donnent une image à chacun des sons manquants les plus fréquents, y compris à ceux qu'aucun nom ne permet de dessiner.

| Catalogue | Sous-titres | Tatoeba |
| --- | --- | --- |
| actuel (205 images) | 30 % | 32 % |
| + lettres de C3 | 40 % | 41 % |
| + lettres + les 28 images faciles proposées plus bas | 55 % | 55 % |
| + lettres + les 25 sons manquants les plus fréquents | 66 % | 69 % |
| + lettres + les 50 sons manquants les plus fréquents | 77 % | 78 % |
| + lettres + les 100 sons manquants les plus fréquents | 90 % | 90 % |
| + lettres + les 200 sons manquants les plus fréquents | 96 % | 96 % |

## 28 images faciles

Des noms concrets qui se prononcent exactement comme un son fréquent non couvert, vérifiés un à un avec eSpeak. Ensemble, ces sons font 12 % des unités prononcées. Avec les lettres, le moteur passe à 55 % d'unités en image (55 % sur Tatoeba). La colonne « Images » est décrite dans la section [Emojis et images](#emojis-et-images).

| Mot | Son | Rang | % | Remplace le texte dans | Images |
| --- | --- | --: | --: | --- | --- |
| raie | `ʁe` | 15 | 1.17 | « raison », « serait », « pourrait » | [image](https://commons.wikimedia.org/wiki/File:Skate_(PSF).png) |
| queue | `kə` | 16 | 1.16 | « que », « quelque », « quelques » | [image](https://commons.wikimedia.org/wiki/File:Rattlesnake_Tail_(PSF).png) |
| haie | `e` | 9 | 1.58 | « et », « est », « elle » | [image](https://commons.wikimedia.org/wiki/File:Hedge_(PSF).png) |
| temps | `tɑ̃` | 33 | 0.61 | « temps », « t'en », « entendu » | ⏳ ⌛ ⏱️ ⏰ 🕰️ |
| mât | `ma` | 25 | 0.78 | « ma », « m'a », « maman » | ⛵ [image](https://commons.wikimedia.org/wiki/File:Crow%27s-nest_(PSF).png) |
| tas | `ta` | 28 | 0.68 | « ta », « t'as », « t'a » | [image](https://commons.wikimedia.org/wiki/File:SandAngleOfRepose.svg) |
| mois (≠ jour) | `mwa` | 45 | 0.52 | « moi », « mois », « excusez-moi » | 🗓️ |
| toit (≠ maison) | `twa` | 89 | 0.26 | « toi », « assieds-toi », « tais-toi » | 🛖 [image](https://commons.wikimedia.org/wiki/File:Tile_Roof_(PSF).png) |
| non | `nɔ̃` | 64 | 0.39 | « non », « nom », « sinon » | 🚫 🙅 ❌ ⛔ |
| vœu | `vø` | 65 | 0.39 | « veux », « veut », « venir » | 🌠 🧞 |
| voie ferrée | `vwa` | 69 | 0.35 | « voilà », « vois », « voiture » | 🛤️ |
| plus | `ply` | 75 | 0.32 | « plus », « plutôt », « plusieurs » | ➕ |
| thym | `tœ̃` | 76 | 0.31 | « c'est un », « putain », « est un » | 🌿 [image](https://commons.wikimedia.org/wiki/File:Thyme_(PSF).png) |
| pou | `pu` | 83 | 0.28 | « pour », « pouvez », « pourrait » | [image 1](https://commons.wikimedia.org/wiki/File:Louse_(PSF).png) [image 2](https://commons.wikimedia.org/wiki/File:Sucking_Louse_(PSF).png) |
| pré | `pʁe` | 84 | 0.27 | « après », « prêt », « près » | 🏞️ |
| cou (≠ girafe) | `ku` | 88 | 0.26 | « beaucoup », « coup », « écoutez » | (à dessiner) |
| zoo | `zo` | 93 | 0.25 | « désolé », « désolée », « pas au » | (à dessiner) |
| thon (≠ poisson) | `tɔ̃` | 94 | 0.25 | « ton », « tomber », « quand on » | 🥫 |
| quai | `ke` | 96 | 0.24 | « quel », « ok », « qu'elle » | [image](https://commons.wikimedia.org/wiki/File:Wharf_(PSF).png) |
| veau (≠ vache) | `vo` | 99 | 0.23 | « vos », « votre », « nouveau » | 🐂 [image 1](https://commons.wikimedia.org/wiki/File:Calf_drawing_-_Joachim_Lutz.svg) [image 2](https://commons.wikimedia.org/wiki/File:Cow_and_Calf_INC.svg) |
| houx | `u` | 111 | 0.21 | « où », « ou », « oublié » | [image 1](https://commons.wikimedia.org/wiki/File:Christmas_Holly_298.svg) [image 2](https://commons.wikimedia.org/wiki/File:Holly_(PSF).png) |
| camp (≠ tente) | `kɑ̃` | 114 | 0.20 | « quand », « qu'en », « camp » | 🏕️ |
| faux (l'outil) | `fo` | 115 | 0.20 | « faut », « photo », « faudra » | [image 1](https://commons.wikimedia.org/wiki/File:Scythe_as_heraldic_element.svg) [image 2](https://commons.wikimedia.org/wiki/File:Scythe_icon.svg) [image 3](https://commons.wikimedia.org/wiki/File:Scythe_(PSF).png) |
| caisse | `kɛs` | 129 | 0.17 | « qu'est-ce », « question », « questions » | 📦 [image 1](https://commons.wikimedia.org/wiki/File:Perspective_Wooden_Crate.svg) [image 2](https://commons.wikimedia.org/wiki/File:Wooden-crate_-_Delapouite_-_game-icons.svg) |
| prix | `pʁi` | 130 | 0.16 | « pris », « prie », « compris » | 🏆 🥇 🏷️ |
| cor | `kɔʁ` | 133 | 0.16 | « encore », « d'accord », « corps » | 📯 |
| dos (`prononciation` d o) | `dɔ` | 102 | 0.22 | « donner », « donné », « dollars » | [image](https://commons.wikimedia.org/wiki/File:Child_Back_(NIH_BioArt_75).svg) |
| tee | `ti` | 40 | 0.56 | « petit », « partie », « parti » | ⛳ [image 1](https://commons.wikimedia.org/wiki/File:Kolf_icon.svg) [image 2](https://commons.wikimedia.org/wiki/File:Golf-tee_-_Delapouite_-_game-icons.svg) |

Restent les notes de musique : `la` est le 4e son et n'a pas d'autre nom à dessiner, `ʁe` (ré) et `mi` sont aussi dans le top 60. Une note se lit sur une portée, ce que tout le monde ne déchiffrera pas. Pour `la`, une telle image existe sur Commons (voir le top 100). Les emojis 🎵 🎶 🎼 ne disent pas quelle note : pour ré, mi, fa et do, il faudrait dessiner chaque note sur une portée de la même façon.

## Emojis et images

Chaque idée, dans ce tableau comme dans les suivants, est suivie de ce qui permet de l'illustrer :

- **Emojis** : tous ceux qui conviennent, dans l'ordre de préférence. Ils existent tous dans le jeu Noto 3D du catalogue (`3D/png/512` du dépôt `googlefonts/noto-emoji`), vérifié le 7 novembre 2026.
- **[image]** : un fichier de Wikimedia Commons, sous licence libre, quand aucun emoji ne convient ou en plus des emojis. Ce sont surtout des gravures du domaine public de Pearson Scott Foresman (comme `faon`), à détourer et à coloriser au besoin, ou des icônes SVG. La licence de chaque fichier est sur sa page ; une image sous CC BY ou CC BY-SA s'ajoute comme `tiers`, avec sa source dans `catalogue.csv`.
- **(à dessiner)** : rien de satisfaisant trouvé.
- **≠ x** : l'image risque d'être confondue avec l'image `x` du catalogue (`cou` et la tête de girafe, `thon` et le poisson). Il faut en choisir une qui s'en distingue.
- **?** : idée plus faible, au dessin ambigu ou difficile à reconnaître.

## Les 50 sons manquants les plus fréquents

Ce sont les sons du classement qui n'ont ni image exacte ni lettre. Ensemble, ils font 33 % des unités prononcées. La coda ignorée n'est pas comptée comme une couverture ici : `paʁ` (par) y figure, bien que `pas` puisse le remplacer.

La dernière colonne propose des choses à dessiner dont le nom se prononce exactement comme ce son. Elles ont été choisies à la main parmi tous les noms de Lexique 3.83 qu'eSpeak lit ainsi : seuls restent les mots français, concrets, qu'on sait dessiner, et qui se disent vraiment comme ça. Quelques idées s'y ajoutent hors Lexique (➕ plus, ➖ moins, 🚫 non), ainsi que celles ajoutées à la main dans le tableau (note la, le « Ah ! » de Denis Brogniart, laid, dix, vomir, jour, sceau, nu). Emojis, images, « ≠ » et « ? » : voir [Emojis et images](#emojis-et-images). Un « — » veut dire qu'aucun nom ne convient : c'est le cas de la plupart des syllabes grammaticales (`vu`, `ty`, `sa`, `kwa`…) et des liaisons (`za`, `ze`, `zɑ̃`).

| # | Son | Lu | % | Exemples | Idées d'image |
| --: | --- | --- | --: | --- | --- |
| 4 | `la` | la | 2.00 | « la », « là », « il a » | note la 🎵 🎶 🎼 [image](https://commons.wikimedia.org/wiki/File:Treblea4.svg) |
| 9 | `e` | é | 1.58 | « et », « est », « elle » | haie [image](https://commons.wikimedia.org/wiki/File:Hedge_(PSF).png) |
| 10 | `vu` | vou | 1.51 | « vous », « voulez », « voulais » | — |
| 12 | `ty` | tu | 1.37 | « tu », « tuer », « tué » | — |
| 13 | `lə` | le | 1.33 | « le », « leur », « il le » | — |
| 14 | `sa` | sa | 1.21 | « ça », « sa », « savoir » | — |
| 15 | `ʁe` | ré | 1.17 | « raison », « serait », « pourrait » | raie [image](https://commons.wikimedia.org/wiki/File:Skate_(PSF).png) · note ré ? 🎵 🎼 |
| 16 | `kə` | ke | 1.16 | « que », « quelque », « quelques » | queue [image](https://commons.wikimedia.org/wiki/File:Rattlesnake_Tail_(PSF).png) |
| 18 | `sə` | se | 1.13 | « ce », « se », « sera » | — |
| 19 | `mɛ` | mè | 1.11 | « mais », « jamais », « mes » | mai (muguet) ? [image 1](https://commons.wikimedia.org/wiki/File:Meuble_h%C3%A9raldique_Muguet.svg) [image 2](https://commons.wikimedia.org/wiki/File:Muguet.svg) |
| 22 | `mɑ̃` | man | 0.87 | « comment », « vraiment », « m'en » | — |
| 24 | `za` | za | 0.81 | « vous avez », « pas à », « nous avons » | — |
| 25 | `ma` | ma | 0.78 | « ma », « m'a », « maman » | mât ⛵ [image](https://commons.wikimedia.org/wiki/File:Crow%27s-nest_(PSF).png) |
| 28 | `ta` | ta | 0.68 | « ta », « t'as », « t'a » | tas [image](https://commons.wikimedia.org/wiki/File:SandAngleOfRepose.svg) |
| 29 | `kɔ` | ko | 0.66 | « comment », « comme », « connais » | — |
| 30 | `di` | di | 0.65 | « dit », « dis », « d'ici » | dix 🔟 · dit (bulle de parole) 💬 🗨️ 🗣️ |
| 31 | `ze` | zé | 0.64 | « vous êtes », « excusez-moi », « vous ai » | — |
| 32 | `na` | na | 0.63 | « on a », « n'a », « n'as » | — |
| 33 | `tɑ̃` | tan | 0.61 | « temps », « t'en », « entendu » | taon [image 1](https://commons.wikimedia.org/wiki/File:Horsefly_(PSF).png) [image 2](https://commons.wikimedia.org/wiki/File:Gadfly_(PSF).png) · temps ⏳ ⌛ ⏱️ ⏰ 🕰️ |
| 34 | `puʁ` | pour | 0.60 | « pour », « pourquoi », « pourtant » | — |
| 35 | `kɔ̃` | kon | 0.59 | « qu'on », « combien », « comprends » | — |
| 36 | `ki` | ki | 0.59 | « qui », « qu'il », « qu'y » | — |
| 39 | `ʁə` | re | 0.56 | « regarde », « revoir », « regardez » | — |
| 40 | `ti` | ti | 0.56 | « petit », « partie », « parti » | tee ⛳ [image 1](https://commons.wikimedia.org/wiki/File:Kolf_icon.svg) [image 2](https://commons.wikimedia.org/wiki/File:Golf-tee_-_Delapouite_-_game-icons.svg) |
| 42 | `tu` | tou | 0.53 | « tout », « toujours », « tous » | toux ? 🤧 😷 |
| 43 | `ɔ̃` | on | 0.53 | « on », « ont », « devrions » | — |
| 45 | `mwa` | moi | 0.52 | « moi », « mois », « excusez-moi » | mois (≠ jour) 🗓️ |
| 49 | `pø` | peu | 0.50 | « peux », « peut », « peu » | — |
| 52 | `nu` | nou | 0.48 | « nous », « nouveau », « nouvelle » | — |
| 53 | `paʁ` | par | 0.48 | « par », « parler », « partir » | part de gâteau (≠ fromage) ? 🍰 |
| 54 | `dy` | du | 0.47 | « du », « dû », « entendu » | — |
| 55 | `mi` | mi | 0.46 | « ami », « amis », « minutes » | mie de pain (à dessiner) · note mi ? 🎵 🎼 |
| 56 | `mə` | me | 0.46 | « me », « monsieur », « mr » | — |
| 57 | `va` | va | 0.45 | « va », « vas », « vas-y » | — |
| 59 | `ɑ̃` | an | 0.43 | « en », « encore », « enfin » | — |
| 61 | `tə` | te | 0.41 | « te », « exactement », « tenez » | — |
| 63 | `zɑ̃` | zan | 0.39 | « vous en », « pas encore », « les enfants » | — |
| 64 | `nɔ̃` | non | 0.39 | « non », « nom », « sinon » | non 🚫 🙅 ❌ ⛔ |
| 65 | `vø` | veu | 0.39 | « veux », « veut », « venir » | vœu 🌠 🧞 |
| 66 | `bjɛ̃` | bien | 0.37 | « bien », « combien », « bientôt » | — |
| 67 | `kwa` | koi | 0.37 | « quoi », « pourquoi », « avec quoi » | — |
| 69 | `vwa` | voi | 0.35 | « voilà », « vois », « voiture » | voie ferrée 🛤️ · voix ? 🗣️ 🎤 |
| 70 | `sjɔ̃` | sion | 0.35 | « attention », « mission », « situation » | — |
| 72 | `vi` | vi | 0.34 | « vie », « envie », « visage » | — |
| 73 | `sɥi` | sui | 0.33 | « suis », « ensuite », « suivant » | suie ? [image](https://commons.wikimedia.org/wiki/File:Climbing_boys_in_chimneys.svg) |
| 74 | `syʁ` | sur | 0.33 | « sur », « sûr », « sûrement » | — |
| 75 | `ply` | plu | 0.32 | « plus », « plutôt », « plusieurs » | plus ➕ |
| 76 | `tœ̃` | tun | 0.31 | « c'est un », « putain », « est un » | thym 🌿 [image](https://commons.wikimedia.org/wiki/File:Thyme_(PSF).png) |
| 77 | `tʁɛ` | trè | 0.30 | « très », « rentrer », « montrer » | trait ? 〰️ |
| 78 | `ʃe` | ché | 0.30 | « chez », « chercher », « chérie » | — |

## Top 100

- **Son** : l'unité sonore en API, sous sa forme la plus fréquente dans le corpus. Les variantes que la neutralisation confond sont comptées ensemble : `sɛ` inclut `se`, `də` inclut `dø`, `tœ̃` inclut `tɛ̃`.
- **Lu** : l'orthographe simplifiée du moteur, celle du texte de secours.
- **%** : part de toutes les unités prononcées. **Cumul** : part cumulée depuis le rang 1.
- **Rang Tatoeba** : rang du même son dans le second corpus, pour juger de la stabilité du classement.
- **Couvert par** : le mot du catalogue qui donne exactement ce son. En gras, une couverture qui n'existe pas encore (lettre de C3) ou une approximation (coda ignorée, F6b). « — » : rien.
- **Exemples** : les mots d'où vient le plus souvent ce son. Plusieurs mots quand le son est à cheval sur deux mots (« il a », « vous avez »).
- **Idées d'image** : comme dans la liste précédente, pour les sons sans image exacte, et quelques variantes pour des sons déjà couverts (`le` : laid, `so` : sceau).

| # | Son | Lu | % | Cumul | Rang Tatoeba | Couvert par | Exemples | Idées d'image |
| --: | --- | --- | --: | --: | --: | --- | --- | --- |
| 1 | `də` | de | 2.44 | 2 % | 1 | deux | « de », « deux », « depuis » |  |
| 2 | `sɛ` | sè | 2.38 | 5 % | 6 | **lettre C** | « c'est », « sais », « c'était » | — |
| 3 | `ʒə` | je | 2.05 | 7 % | 8 | jeu | « je », « jeu », « déjeuner » |  |
| 4 | `la` | la | 2.00 | 9 % | 2 | — | « la », « là », « il a » | note la 🎵 🎶 🎼 [image](https://commons.wikimedia.org/wiki/File:Treblea4.svg) |
| 5 | `a` | a | 1.92 | 11 % | 7 | **lettre A** | « a », « à », « avec » | Denis Brogniart, « Ah ! » (mème Koh-Lanta) (capture TF1, pas d'image libre) |
| 6 | `le` | lé | 1.90 | 13 % | 3 | lait | « les », « il est », « allez » | laid (tête moche à boutons) 🧌 👹 👺 |
| 7 | `pa` | pa | 1.90 | 15 % | 4 | pas | « pas », « papa », « par » |  |
| 8 | `te` | té | 1.64 | 16 % | 5 | thé | « c'était », « était », « été » |  |
| 9 | `e` | é | 1.58 | 18 % | 11 | — | « et », « est », « elle » | haie [image](https://commons.wikimedia.org/wiki/File:Hedge_(PSF).png) |
| 10 | `vu` | vou | 1.51 | 19 % | 14 | — | « vous », « voulez », « voulais » | — |
| 11 | `de` | dé | 1.39 | 21 % | 10 | dé | « des », « déjà », « désolé » |  |
| 12 | `ty` | tu | 1.37 | 22 % | 13 | — | « tu », « tuer », « tué » | — |
| 13 | `lə` | le | 1.33 | 23 % | 9 | — | « le », « leur », « il le » | — |
| 14 | `sa` | sa | 1.21 | 25 % | 27 | — | « ça », « sa », « savoir » | — |
| 15 | `ʁe` | ré | 1.17 | 26 % | 16 | — | « raison », « serait », « pourrait » | raie [image](https://commons.wikimedia.org/wiki/File:Skate_(PSF).png) · note ré ? 🎵 🎼 |
| 16 | `kə` | ke | 1.16 | 27 % | 15 | — | « que », « quelque », « quelques » | queue [image](https://commons.wikimedia.org/wiki/File:Rattlesnake_Tail_(PSF).png) |
| 17 | `si` | si | 1.15 | 28 % | 24 | scie | « si », « ici », « merci » |  |
| 18 | `sə` | se | 1.13 | 29 % | 12 | — | « ce », « se », « sera » | — |
| 19 | `mɛ` | mè | 1.11 | 30 % | 19 | — | « mais », « jamais », « mes » | mai (muguet) ? [image 1](https://commons.wikimedia.org/wiki/File:Meuble_h%C3%A9raldique_Muguet.svg) [image 2](https://commons.wikimedia.org/wiki/File:Muguet.svg) |
| 20 | `vɛ` | vè | 1.08 | 31 % | 21 | **lettre V** | « vais », « avec », « avez » | — |
| 21 | `ne` | né | 1.00 | 32 % | 18 | nez | « n'est », « n'ai », « on est » |  |
| 22 | `mɑ̃` | man | 0.87 | 33 % | 20 | — | « comment », « vraiment », « m'en » | — |
| 23 | `nə` | ne | 0.85 | 34 % | 17 | nœud | « ne », « personne ne », « conneries » |  |
| 24 | `za` | za | 0.81 | 35 % | 22 | — | « vous avez », « pas à », « nous avons » | — |
| 25 | `ma` | ma | 0.78 | 36 % | 23 | — | « ma », « m'a », « maman » | mât ⛵ [image](https://commons.wikimedia.org/wiki/File:Crow%27s-nest_(PSF).png) |
| 26 | `ʒe` | jé | 0.74 | 36 % | 25 | geai | « j'ai », « j'étais », « général » |  |
| 27 | `ʁa` | ra | 0.70 | 37 % | 36 | rat | « sera », « aura », « ira » |  |
| 28 | `ta` | ta | 0.68 | 38 % | 29 | — | « ta », « t'as », « t'a » | tas [image](https://commons.wikimedia.org/wiki/File:SandAngleOfRepose.svg) |
| 29 | `kɔ` | ko | 0.66 | 38 % | 38 | — | « comment », « comme », « connais » | — |
| 30 | `di` | di | 0.65 | 39 % | 39 | — | « dit », « dis », « d'ici » | dix 🔟 · dit (bulle de parole) 💬 🗨️ 🗣️ |
| 31 | `ze` | zé | 0.64 | 40 % | 30 | — | « vous êtes », « excusez-moi », « vous ai » | — |
| 32 | `na` | na | 0.63 | 40 % | 32 | — | « on a », « n'a », « n'as » | — |
| 33 | `tɑ̃` | tan | 0.61 | 41 % | 33 | — | « temps », « t'en », « entendu » | taon [image 1](https://commons.wikimedia.org/wiki/File:Horsefly_(PSF).png) [image 2](https://commons.wikimedia.org/wiki/File:Gadfly_(PSF).png) · temps ⏳ ⌛ ⏱️ ⏰ 🕰️ |
| 34 | `puʁ` | pour | 0.60 | 42 % | 46 | — | « pour », « pourquoi », « pourtant » | — |
| 35 | `kɔ̃` | kon | 0.59 | 42 % | 35 | — | « qu'on », « combien », « comprends » | — |
| 36 | `ki` | ki | 0.59 | 43 % | 50 | — | « qui », « qu'il », « qu'y » | — |
| 37 | `œ̃` | un | 0.59 | 43 % | 52 | un | « un », « rien », « hein » |  |
| 38 | `i` | i | 0.56 | 44 % | 31 | **lettre I** | « il », « ici », « y » | — |
| 39 | `ʁə` | re | 0.56 | 45 % | 43 | — | « regarde », « revoir », « regardez » | — |
| 40 | `ti` | ti | 0.56 | 45 % | 41 | — | « petit », « partie », « parti » | tee ⛳ [image 1](https://commons.wikimedia.org/wiki/File:Kolf_icon.svg) [image 2](https://commons.wikimedia.org/wiki/File:Golf-tee_-_Delapouite_-_game-icons.svg) |
| 41 | `fɛ` | fè | 0.55 | 46 % | 45 | fée | « fait », « fais », « faire » |  |
| 42 | `tu` | tou | 0.53 | 46 % | 49 | — | « tout », « toujours », « tous » | toux ? 🤧 😷 |
| 43 | `ɔ̃` | on | 0.53 | 47 % | 116 | — | « on », « ont », « devrions » | — |
| 44 | `ʁi` | ri | 0.52 | 47 % | 37 | riz | « rien », « arrivé », « chérie » |  |
| 45 | `mwa` | moi | 0.52 | 48 % | 89 | — | « moi », « mois », « excusez-moi » | mois (≠ jour) 🗓️ |
| 46 | `il` | il | 0.52 | 48 % | 26 | île | « il », « ils », « ilsa » |  |
| 47 | `o` | o | 0.51 | 49 % | 60 | eau | « au », « oh », « aussi » |  |
| 48 | `dɑ̃` | dan | 0.50 | 49 % | 42 | dent | « dans », « pendant », « président » |  |
| 49 | `pø` | peu | 0.50 | 50 % | 55 | — | « peux », « peut », « peu » | — |
| 50 | `ka` | ka | 0.49 | 50 % | 54 | **lettre K** | « capitaine », « cas », « jusqu'à » | — |
| 51 | `li` | li | 0.48 | 51 % | 47 | lit | « il y », « qu'il y », « lit » |  |
| 52 | `nu` | nou | 0.48 | 51 % | 28 | — | « nous », « nouveau », « nouvelle » | — |
| 53 | `paʁ` | par | 0.48 | 52 % | 48 | **≈ pas (coda ignorée)** | « par », « parler », « partir » | part de gâteau (≠ fromage) ? 🍰 |
| 54 | `dy` | du | 0.47 | 52 % | 44 | — | « du », « dû », « entendu » | — |
| 55 | `mi` | mi | 0.46 | 53 % | 51 | — | « ami », « amis », « minutes » | mie de pain (à dessiner) · note mi ? 🎵 🎼 |
| 56 | `mə` | me | 0.46 | 53 % | 58 | — | « me », « monsieur », « mr » | — |
| 57 | `va` | va | 0.45 | 53 % | 91 | — | « va », « vas », « vas-y » | — |
| 58 | `sɑ̃` | san | 0.44 | 54 % | 62 | cent | « sans », « s'en », « sang » |  |
| 59 | `ɑ̃` | an | 0.43 | 54 % | 57 | — | « en », « encore », « enfin » | — |
| 60 | `ni` | ni | 0.41 | 55 % | 64 | nid | « n'y », « ni », « fini » |  |
| 61 | `tə` | te | 0.41 | 55 % | 77 | — | « te », « exactement », « tenez » | — |
| 62 | `mɔ̃` | mon | 0.39 | 56 % | 68 | mont | « mon », « monde », « montrer » |  |
| 63 | `zɑ̃` | zan | 0.39 | 56 % | 53 | — | « vous en », « pas encore », « les enfants » | — |
| 64 | `nɔ̃` | non | 0.39 | 56 % | 125 | — | « non », « nom », « sinon » | non 🚫 🙅 ❌ ⛔ |
| 65 | `vø` | veu | 0.39 | 57 % | 72 | — | « veux », « veut », « venir » | vœu 🌠 🧞 |
| 66 | `bjɛ̃` | bien | 0.37 | 57 % | 100 | — | « bien », « combien », « bientôt » | — |
| 67 | `kwa` | koi | 0.37 | 57 % | 113 | — | « quoi », « pourquoi », « avec quoi » | — |
| 68 | `sɔ̃` | son | 0.36 | 58 % | 40 | son | « sont », « son », « garçon » |  |
| 69 | `vwa` | voi | 0.35 | 58 % | 90 | — | « voilà », « vois », « voiture » | voie ferrée 🛤️ · voix ? 🗣️ 🎤 |
| 70 | `sjɔ̃` | sion | 0.35 | 59 % | 61 | — | « attention », « mission », « situation » | — |
| 71 | `pe` | pé | 0.35 | 59 % | 63 | **lettre P** | « pays », « père », « payer » | paix ☮️ 🕊️ |
| 72 | `vi` | vi | 0.34 | 59 % | 59 | — | « vie », « envie », « visage » | — |
| 73 | `sɥi` | sui | 0.33 | 60 % | 66 | — | « suis », « ensuite », « suivant » | suie ? [image](https://commons.wikimedia.org/wiki/File:Climbing_boys_in_chimneys.svg) |
| 74 | `syʁ` | sur | 0.33 | 60 % | 79 | — | « sur », « sûr », « sûrement » | — |
| 75 | `ply` | plu | 0.32 | 60 % | 70 | — | « plus », « plutôt », « plusieurs » | plus ➕ |
| 76 | `tœ̃` | tun | 0.31 | 61 % | 65 | — | « c'est un », « putain », « est un » | thym 🌿 [image](https://commons.wikimedia.org/wiki/File:Thyme_(PSF).png) |
| 77 | `tʁɛ` | trè | 0.30 | 61 % | 71 | — | « très », « rentrer », « montrer » | trait ? 〰️ |
| 78 | `ʃe` | ché | 0.30 | 61 % | 92 | — | « chez », « chercher », « chérie » | — |
| 79 | `ʒa` | ja | 0.29 | 61 % | 74 | — | « jamais », « déjà », « j'avais » | — |
| 80 | `zi` | zi | 0.29 | 62 % | 81 | — | « vas-y », « allons-y », « mais il » | — |
| 81 | `da` | da | 0.29 | 62 % | 94 | — | « d'accord », « d'abord », « d'avoir » | — |
| 82 | `to` | to | 0.29 | 62 % | 34 | — | « plutôt », « bientôt », « photo » | — |
| 83 | `pu` | pou | 0.28 | 63 % | 80 | — | « pour », « pouvez », « pourrait » | pou [image 1](https://commons.wikimedia.org/wiki/File:Louse_(PSF).png) [image 2](https://commons.wikimedia.org/wiki/File:Sucking_Louse_(PSF).png) |
| 84 | `pʁe` | pré | 0.27 | 63 % | 73 | — | « après », « prêt », « près » | pré 🏞️ |
| 85 | `je` | ié | 0.27 | 63 % | 78 | — | « voyez », « croyais », « payer » | — |
| 86 | `zœ̃` | zun | 0.27 | 63 % | 93 | — | « pas un », « dans un », « suis un » | — |
| 87 | `lo` | lo | 0.27 | 64 % | 105 | — | « alors », « boulot », « colonel » | — |
| 88 | `ku` | kou | 0.26 | 64 % | 67 | — | « beaucoup », « coup », « écoutez » | cou (≠ girafe) (à dessiner) |
| 89 | `twa` | toi | 0.26 | 64 % | 129 | — | « toi », « assieds-toi », « tais-toi » | toit (≠ maison) 🛖 [image](https://commons.wikimedia.org/wiki/File:Tile_Roof_(PSF).png) |
| 90 | `pɛʁ` | pèr | 0.26 | 64 % | 83 | **≈ lettre P (coda ignorée)** | « personne », « père », « perdu » | paire 🧦 |
| 91 | `ʁɑ̃` | ran | 0.26 | 65 % | 75 | — | « parents », « rentrer », « courant » | rend (quelqu'un qui vomit) 🤮 |
| 92 | `kɛl` | kèl | 0.25 | 65 % | 86 | — | « quelque », « quelqu'un », « quel » | — |
| 93 | `zo` | zo | 0.25 | 65 % | 95 | — | « désolé », « désolée », « pas au » | zoo (à dessiner) |
| 94 | `tɔ̃` | ton | 0.25 | 65 % | 97 | — | « ton », « tomber », « quand on » | thon (≠ poisson) 🥫 |
| 95 | `fɛʁ` | fèr | 0.25 | 66 % | 85 | **≈ fée (coda ignorée)** | « faire », « affaires », « affaire » | fer à cheval 🧲 [image 1](https://commons.wikimedia.org/wiki/File:Calk_(PSF).jpg) [image 2](https://commons.wikimedia.org/wiki/File:Horseshoe_Pinhead_icon.svg) · fer à repasser [image 1](https://commons.wikimedia.org/wiki/File:Gambar_setrika.svg) [image 2](https://commons.wikimedia.org/wiki/File:Ilustrasi_doodle_setrika_listrik.svg) |
| 96 | `ke` | ké | 0.24 | 66 % | 96 | — | « quel », « ok », « qu'elle » | quai [image](https://commons.wikimedia.org/wiki/File:Wharf_(PSF).png) |
| 97 | `no` | no | 0.24 | 66 % | 104 | — | « nos », « notre », « noël » | — |
| 98 | `wi` | oui | 0.24 | 66 % | 435 | — | « oui », « week-end », « willow » | — |
| 99 | `vo` | vo | 0.23 | 67 % | 106 | — | « vos », « votre », « nouveau » | veau (≠ vache) 🐂 [image 1](https://commons.wikimedia.org/wiki/File:Calf_drawing_-_Joachim_Lutz.svg) [image 2](https://commons.wikimedia.org/wiki/File:Cow_and_Calf_INC.svg) |
| 100 | `vwaʁ` | voir | 0.23 | 67 % | 121 | — | « voir », « avoir », « savoir » | — |

## Rangs 101 à 500

| # | Son | Lu | % | Cumul | Rang Tatoeba | Couvert par | Exemples | Idées d'image |
| --: | --- | --- | --: | --: | --: | --- | --- | --- |
| 101 | `ʁo` | ro | 0.23 | 67 % | 132 | — | « numéro », « bureau », « héros » | — |
| 102 | `dɔ` | do | 0.22 | 67 % | 101 | — | « donner », « donné », « dollars » | dos (`prononciation` d o) [image](https://commons.wikimedia.org/wiki/File:Child_Back_(NIH_BioArt_75).svg) · note do ? 🎵 🎼 |
| 103 | `sy` | su | 0.22 | 68 % | 114 | — | « sur », « super », « dessus » | — |
| 104 | `pʁo` | pro | 0.22 | 68 % | 84 | — | « problème », « promis », « problèmes » | — |
| 105 | `vʁɛ` | vrè | 0.22 | 68 % | 122 | — | « vraiment », « vrai », « devrait » | — |
| 106 | `po` | po | 0.22 | 68 % | 88 | pot | « police », « possible », « impossible » |  |
| 107 | `zɔ̃` | zon | 0.22 | 68 % | 76 | — | « raison », « ils ont », « maison » | — |
| 108 | `nɑ̃` | nan | 0.21 | 69 % | 127 | — | « maintenant », « n'en », « on en » | — |
| 109 | `mo` | mo | 0.21 | 69 % | 102 | — | « moment », « mot », « mauvais » | — |
| 110 | `ʒuʁ` | jour | 0.21 | 69 % | 87 | — | « toujours », « bonjour », « jour » | jour (calendrier, un jour entouré, ≠ mois) 📅 📆 |
| 111 | `u` | ou | 0.21 | 69 % | 136 | — | « où », « ou », « oublié » | houx [image 1](https://commons.wikimedia.org/wiki/File:Christmas_Holly_298.svg) [image 2](https://commons.wikimedia.org/wiki/File:Holly_(PSF).png) · houe [image 1](https://commons.wikimedia.org/wiki/File:Hoe_Chrastava_CoA.svg) [image 2](https://commons.wikimedia.org/wiki/File:Hoe,_toothed_Zierbena_CoA.svg) |
| 112 | `so` | so | 0.21 | 69 % | 99 | seau | « personne », « sauver », « absolument » | sceau [image](https://commons.wikimedia.org/wiki/File:Wax-seal_-_Lorc_-_game-icons.svg) |
| 113 | `fi` | fi | 0.21 | 70 % | 103 | — | « fini », « suffit », « difficile » | — |
| 114 | `kɑ̃` | kan | 0.20 | 70 % | 130 | — | « quand », « qu'en », « camp » | camp (≠ tente) 🏕️ |
| 115 | `fo` | fo | 0.20 | 70 % | 137 | — | « faut », « photo », « faudra » | faux (l'outil) [image 1](https://commons.wikimedia.org/wiki/File:Scythe_as_heraldic_element.svg) [image 2](https://commons.wikimedia.org/wiki/File:Scythe_icon.svg) [image 3](https://commons.wikimedia.org/wiki/File:Scythe_(PSF).png) |
| 116 | `mɛʁ` | mèr | 0.20 | 70 % | 167 | mer | « merci », « mère », « merveilleux » |  |
| 117 | `ba` | ba | 0.20 | 70 % | 112 | — | « là-bas », « bas », « bateau » | bas (le vêtement) [image](https://commons.wikimedia.org/wiki/File:Stocking_-_The_Noun_Project.svg) |
| 118 | `lɥi` | lui | 0.19 | 71 % | 98 | — | « lui », « celui », « celui-là » | — |
| 119 | `tʁa` | tra | 0.19 | 71 % | 82 | — | « travail », « travaille », « travailler » | — |
| 120 | `yn` | un | 0.19 | 71 % | 110 | **≈ lettre U (coda ignorée)** | « une » | — |
| 121 | `bɔ̃` | bon | 0.19 | 71 % | 181 | — | « bon », « bonjour », « bonsoir » | — |
| 122 | `ny` | nu | 0.19 | 71 % | 111 | — | « venu », « numéro », « continue » | nu (bonhomme tout nu, sans sexe) [image](https://commons.wikimedia.org/wiki/File:Outline-body-aura.svg) |
| 123 | `ʒɑ̃` | jan | 0.19 | 72 % | 109 | — | « j'en », « gens », « l'argent » | gens ? 👥 🧑‍🤝‍🧑 |
| 124 | `ky` | ku | 0.18 | 72 % | 124 | **lettre Q** | « excusez-moi », « cul », « sécurité » | — |
| 125 | `ɛl` | èl | 0.18 | 72 % | 56 | **lettre L** | « elle », « elles », « noël » | aile 🪽 |
| 126 | `mɛ̃` | min | 0.18 | 72 % | 126 | main | « demain », « main », « comme un » |  |
| 127 | `vɑ̃` | van | 0.18 | 72 % | 108 | vent | « avant », « devant », « souvent » |  |
| 128 | `be` | bé | 0.17 | 73 % | 142 | **lettre B** | « bébé », « tomber », « baiser » | baie 🫐 |
| 129 | `kɛs` | kès | 0.17 | 73 % | 191 | — | « qu'est-ce », « question », « questions » | caisse 📦 [image 1](https://commons.wikimedia.org/wiki/File:Perspective_Wooden_Crate.svg) [image 2](https://commons.wikimedia.org/wiki/File:Wooden-crate_-_Delapouite_-_game-icons.svg) |
| 130 | `pʁi` | pri | 0.16 | 73 % | 115 | — | « pris », « prie », « compris » | prix 🏆 🥇 🏷️ |
| 131 | `ɡa` | ga | 0.16 | 73 % | 150 | — | « gars », « gagner », « gagné » | — |
| 132 | `bo` | bo | 0.16 | 73 % | 107 | — | « beaucoup », « bonne », « beau » | — |
| 133 | `kɔʁ` | kor | 0.16 | 73 % | 177 | — | « encore », « d'accord », « corps » | cor 📯 |
| 134 | `fa` | fa | 0.16 | 73 % | 118 | — | « famille », « façon », « femme » | note fa ? 🎵 🎼 |
| 135 | `kœ̃` | kun | 0.16 | 74 % | 151 | — | « quelqu'un », « qu'un », « aucun » | — |
| 136 | `vjɛ̃` | vien | 0.15 | 74 % | 170 | — | « viens », « vient », « souviens » | — |
| 137 | `pi` | pi | 0.15 | 74 % | 156 | — | « capitaine », « l'hôpital », « pitié » | pie (l'oiseau) 🐦‍⬛ [image](https://commons.wikimedia.org/wiki/File:Pica_pica_1869.jpg) |
| 138 | `kɔm` | kom | 0.15 | 74 % | 206 | — | « comme », « truc comme », « trucs comme » | — |
| 139 | `vɛk` | vèk | 0.15 | 74 % | 135 | **≈ lettre V (coda ignorée)** | « avec », « qu'avec », « vexer » | — |
| 140 | `lɑ̃` | lan | 0.14 | 74 % | 119 | — | « il en », « excellent », « talent » | — |
| 141 | `ly` | lu | 0.14 | 75 % | 139 | — | « salut », « voulu », « absolument » | — |
| 142 | `ʒi` | ji | 0.14 | 75 % | 166 | **lettre J** | « j'y », « s'agit », « j'ignore » | — |
| 143 | `plɛ` | plè | 0.14 | 75 % | 147 | — | « plaît », « plaisir », « appelé » | plaie ? 🩹 |
| 144 | `lɔ̃` | lon | 0.14 | 75 % | 133 | — | « allons », « longtemps », « allons-y » | — |
| 145 | `kʁwa` | kroi | 0.13 | 75 % | 221 | croix | « crois », « croyais », « croyez » |  |
| 146 | `y` | u | 0.13 | 75 % | 143 | **lettre U** | « une », « eu », « réussi » | — |
| 147 | `pɑ̃` | pan | 0.13 | 75 % | 131 | paon | « pendant », « pensais », « penser » |  |
| 148 | `votʁ` | votr | 0.13 | 75 % | 178 | — | « votre », « vôtre », « vôtres » | — |
| 149 | `ʁjɛ̃` | rien | 0.13 | 76 % | 186 | — | « rien », « aérien », « terrien » | — |
| 150 | `dwa` | doi | 0.13 | 76 % | 168 | doigt | « dois », « doit », « doigts » |  |
| 151 | `sɛ̃` | sin | 0.13 | 76 % | 164 | saint | « médecin », « 50 », « sympa » |  |
| 152 | `sɛʁ` | sèr | 0.13 | 76 % | 152 | cerf | « service », « certains », « servir » |  |
| 153 | `su` | sou | 0.13 | 76 % | 120 | — | « sous », « souviens », « souvent » | sous ? 💰 💶 |
| 154 | `sɛt` | sèt | 0.12 | 76 % | 140 | sept | « cette », « sept », « 7 » |  |
| 155 | `kil` | kil | 0.12 | 76 % | 141 | — | « qu'il », « qu'ils », « tranquille » | — |
| 156 | `tʁu` | trou | 0.12 | 76 % | 165 | — | « trouver », « trouvé », « retrouver » | trou 🕳️ |
| 157 | `vɛʁ` | vèr | 0.12 | 77 % | 123 | ver, verre | « vers », « verre », « ouvert » |  |
| 158 | `bi` | bi | 0.12 | 77 % | 138 | — | « bizarre », « billy », « billet » | — |
| 159 | `pɔʁ` | por | 0.12 | 77 % | 128 | **≈ pot (coda ignorée)** | « important », « rapport », « porte » | port (≠ ancre, bateau) ? ⛴️ [image](https://commons.wikimedia.org/wiki/File:Quay_(PSF).png) |
| 160 | `swa` | soi | 0.12 | 77 % | 148 | — | « soit », « sois », « soyez » | soie ? [image 1](https://commons.wikimedia.org/wiki/File:Silkworm_(PSF).png) [image 2](https://commons.wikimedia.org/wiki/File:202206_Silkworm_cocoon.svg) |
| 161 | `pʁɑ̃` | pran | 0.12 | 77 % | 173 | — | « prends », « comprends », « prend » | — |
| 162 | `lɔʁ` | lor | 0.12 | 77 % | 292 | — | « alors », « lors », « l'ordinateur » | — |
| 163 | `ɡaʁ` | gar | 0.12 | 77 % | 144 | — | « garçon », « regardez », « regarder » | gare 🚉 |
| 164 | `fə` | fe | 0.11 | 77 % | 153 | feu | « feu », « fera », « ferai » |  |
| 165 | `tœʁ` | teur | 0.11 | 78 % | 189 | — | « docteur », « dr », « directeur » | — |
| 166 | `ʁœ̃` | run | 0.11 | 78 % | 176 | — | « pour un », « faire un », « sur un » | rein 🫘 [image](https://commons.wikimedia.org/wiki/File:Human_Kidney_(NIH_BioArt_229).svg) |
| 167 | `tʁo` | tro | 0.11 | 78 % | 169 | — | « trop », « contrôle », « contrôler » | — |
| 168 | `til` | til | 0.11 | 78 % | 134 | — | « a-t-il », « est-il », « passe-t-il » | — |
| 169 | `ʁɛs` | rès | 0.11 | 78 % | 146 | — | « rester », « reste », « restez » | — |
| 170 | `ʃɔz` | choz | 0.11 | 78 % | 171 | **≈ chaud (coda ignorée)** | « chose », « choses », « grand-chose » | — |
| 171 | `tɛʁ` | tèr | 0.11 | 78 % | 149 | terre | « terre », « terminé », « interdit » |  |
| 172 | `diʁ` | dir | 0.11 | 78 % | 201 | — | « dire », « c'est-à-dire », « grandir » | — |
| 173 | `vy` | vu | 0.10 | 78 % | 175 | vu | « vu », « vue », « prévu » |  |
| 174 | `mɛm` | mèm | 0.10 | 79 % | 183 | — | « même », « moi-même », « mêmes » | — |
| 175 | `py` | pu | 0.10 | 79 % | 200 | — | « pu », « putain », « public » | — |
| 176 | `ʁɔ̃` | ron | 0.10 | 79 % | 184 | rond | « seront », « alors on », « serons » |  |
| 177 | `nje` | nié | 0.09 | 79 % | 163 | — | « dernier », « gagner », « gagné » | — |
| 178 | `vɔ̃` | von | 0.09 | 79 % | 117 | — | « avons », « vont », « devons » | — |
| 179 | `lœʁ` | leur | 0.09 | 79 % | 145 | — | « leur », « leurs », « l'heure » | leurre ? 🎣 [image 1](https://commons.wikimedia.org/wiki/File:Fishing-lure_-_Delapouite_-_game-icons.svg) [image 2](https://commons.wikimedia.org/wiki/File:Texas_Rig_Diagram.svg) |
| 180 | `fwa` | foi | 0.09 | 79 % | 188 | — | « fois », « parfois », « enfoiré » | foie (à dessiner) |
| 181 | `pɥi` | pui | 0.09 | 79 % | 192 | — | « depuis », « puis », « puissance » | puits [image 1](https://commons.wikimedia.org/wiki/File:Well-wikipedia2.svg) [image 2](https://commons.wikimedia.org/wiki/File:Well-wikipedia.svg) |
| 182 | `lɛ̃` | lin | 0.09 | 79 % | 161 | — | « l'un », « l'intérieur », « malin » | — |
| 183 | `ʃɑ̃` | chan | 0.09 | 79 % | 155 | — | « changer », « changé », « enchanté » | champ (≠ blé) (à dessiner) |
| 184 | `bu` | bou | 0.09 | 79 % | 196 | — | « boulot », « bout », « debout » | boue [image](https://commons.wikimedia.org/wiki/File:Person_jumping_in_puddle_with_splashes_Pinhead_icon.svg) |
| 185 | `mɔʁ` | mor | 0.09 | 80 % | 271 | — | « mort », « morts », « morceau » | mors de cheval ? [image](https://commons.wikimedia.org/wiki/File:Snaffle_(PSF).png) |
| 186 | `sil` | sil | 0.09 | 80 % | 158 | **≈ scie (coda ignorée)** | « s'il », « facile », « s'ils » | cil (≠ œil) [image 1](https://commons.wikimedia.org/wiki/File:Eyebrow_and_eyelashes_Pinhead_icon.svg) [image 2](https://commons.wikimedia.org/wiki/File:Eyelashes_Pinhead_icon.svg) |
| 187 | `notʁ` | notr | 0.09 | 80 % | 213 | — | « notre », « un autre », « une autre » | — |
| 188 | `tyn` | tun | 0.08 | 80 % | 157 | — | « c'est une », « fait une », « est une » | — |
| 189 | `sɔʁ` | sor | 0.08 | 80 % | 248 | **≈ seau (coda ignorée)** | « sortir », « sors », « sort » | — |
| 190 | `pʁə` | pre | 0.08 | 80 % | 215 | — | « premier », « prenez », « première » | — |
| 191 | `bə` | be | 0.08 | 80 % | 190 | — | « besoin », « buffy », « buddy » | bœufs (plusieurs) 🐂 [image](https://commons.wikimedia.org/wiki/File:Two_oxen_variante.svg) |
| 192 | `fɔʁ` | for | 0.08 | 80 % | 199 | — | « fort », « formidable », « fortune » | fort (≠ château) ? [image 1](https://commons.wikimedia.org/wiki/File:Fort_template.svg) [image 2](https://commons.wikimedia.org/wiki/File:Wall_(PSF).png) |
| 193 | `mɛ̃t` | mint | 0.08 | 80 % | 251 | **≈ main (coda ignorée)** | « maintenant », « maintenez », « maintenir » | — |
| 194 | `zyn` | zun | 0.08 | 80 % | 207 | — | « dans une », « pas une », « as une » | — |
| 195 | `tɛtʁ` | tètr | 0.08 | 80 % | 311 | **≈ thé (coda ignorée)** | « peut-être », « peut être », « pourrait être » | — |
| 196 | `tʁwa` | troi | 0.08 | 80 % | 254 | trois | « trois », « 3 », « troisième » |  |
| 197 | `dœ̃` | dun | 0.08 | 81 % | 174 | — | « d'un », « jardin », « soudain » | daim (≠ cerf, faon) [image](https://commons.wikimedia.org/wiki/File:Fallow_Deer_(PSF).png) |
| 198 | `tiʁ` | tir | 0.08 | 81 % | 241 | — | « partir », « sortir », « tire » | — |
| 199 | `ʃa` | cha | 0.08 | 81 % | 154 | chat | « chacun », « chat », « chaque » |  |
| 200 | `zy` | zu | 0.08 | 81 % | 210 | — | « jésus », « pas eu », « dans une » | — |
| 201 | `sœl` | seul | 0.08 | 81 % | 204 | — | « seul », « seule », « seulement » | — |
| 202 | `ʒo` | jo | 0.08 | 81 % | 313 | — | « j'aurais », « joe », « joli » | — |
| 203 | `lɛs` | lès | 0.07 | 81 % | 226 | **≈ lait (coda ignorée)** | « laisse », « laisse-moi », « l'esprit » | laisse 🦮 |
| 204 | `fɑ̃` | fan | 0.07 | 81 % | 172 | faon | « enfants », « enfant », « fantastique » |  |
| 205 | `djø` | dieu | 0.07 | 81 % | 375 | — | « dieu », « adieu », « dieux » | — |
| 206 | `vɛ̃` | vin | 0.07 | 81 % | 242 | vin | « 20 », « vin », « vingt » |  |
| 207 | `dis` | dis | 0.07 | 81 % | 185 | dix | « disparu », « discuter », « disparaître » |  |
| 208 | `tyʁ` | tur | 0.07 | 81 % | 160 | — | « voiture », « nature », « futur » | — |
| 209 | `zɛt` | zèt | 0.07 | 81 % | 235 | — | « vous êtes », « cosette », « vous êtes-vous » | — |
| 210 | `ʒys` | jus | 0.07 | 81 % | 236 | **≈ jus (coda ignorée)** | « juste », « jusqu'à », « jusqu'au » | — |
| 211 | `dʁɛ` | drè | 0.07 | 82 % | 218 | — | « voudrais », « faudrait », « voudrait » | — |
| 212 | `sjø` | sieu | 0.07 | 82 % | 446 | — | « monsieur », « messieurs », « mr » | — |
| 213 | `ʃo` | cho | 0.07 | 82 % | 187 | chaud | « chose », « choses », « chaud » |  |
| 214 | `dɔ̃` | don | 0.07 | 82 % | 280 | — | « pardon », « dont », « donc » | — |
| 215 | `mal` | mal | 0.07 | 82 % | 258 | — | « mal », « normal », « animal » | malle (≠ valise) [image](https://commons.wikimedia.org/wiki/File:Trunk_(PSF).png) · mâle ♂️ |
| 216 | `laʁ` | lar | 0.07 | 82 % | 250 | — | « l'argent », « dollars », « l'armée » | lard 🥓 |
| 217 | `my` | mu | 0.07 | 82 % | 193 | — | « musique », « amusant », « s'amuser » | — |
| 218 | `maʁ` | mar | 0.07 | 82 % | 216 | — | « marché », « marcher », « remarqué » | mare [image](https://commons.wikimedia.org/wiki/File:Typha_and_duck_in_water_Pinhead_icon.svg) |
| 219 | `ɛm` | èm | 0.06 | 82 % | 359 | **lettre M** | « m », « aimes », « aimerais » | — |
| 220 | `bli` | bli | 0.06 | 82 % | 202 | — | « oublié », « oublie », « oublier » | — |
| 221 | `tuʁ` | tour | 0.06 | 82 % | 212 | tour | « retour », « tour », « retourner » |  |
| 222 | `niʁ` | nir | 0.06 | 82 % | 217 | **≈ nid (coda ignorée)** | « venir », « finir », « revenir » | — |
| 223 | `fɛt` | fèt | 0.06 | 82 % | 252 | **≈ fée (coda ignorée)** | « faites », « fête », « faites-vous » | fête 🎉 🥳 🎊 |
| 224 | `ʃɛʁ` | chèr | 0.06 | 82 % | 253 | — | « chercher », « cher », « chère » | — |
| 225 | `ʃi` | chi | 0.06 | 82 % | 264 | — | « chinois », « réfléchi », « réfléchis » | — |
| 226 | `ʁje` | rié | 0.06 | 83 % | 219 | — | « pourriez », « marier », « marié » | — |
| 227 | `by` | bu | 0.06 | 83 % | 208 | — | « bureau », « début », « bu » | — |
| 228 | `kʁe` | kré | 0.06 | 83 % | 238 | — | « secret », « sacré », « secrets » | craie (à dessiner) |
| 229 | `fam` | fam | 0.06 | 83 % | 272 | — | « femme », « femmes », « infâme » | femme 👩 🚺 ♀️ |
| 230 | `swaʁ` | soir | 0.06 | 83 % | 305 | — | « soir », « bonsoir », « soir-là » | — |
| 231 | `dʁa` | dra | 0.06 | 83 % | 232 | — | « faudra », « viendra », « prendra » | drap (≠ fantôme) (à dessiner) |
| 232 | `tɛl` | tèl | 0.06 | 83 % | 179 | **≈ thé (coda ignorée)** | « tellement », « est-elle », « tel » | — |
| 233 | `zwɛ̃` | zouin | 0.06 | 83 % | 205 | — | « besoin », « besoins » | — |
| 234 | `fu` | fou | 0.06 | 83 % | 397 | — | « fou », « fous », « foutu » | fou (bouffon) 🃏 |
| 235 | `pas` | pas | 0.06 | 83 % | 282 | **≈ pas (coda ignorée)** | « passe », « passe-t-il », « passera » | — |
| 236 | `nɥi` | nui | 0.06 | 83 % | 233 | nuit | « nuit », « bonne nuit », « ennuis » |  |
| 237 | `kʁi` | kri | 0.06 | 83 % | 182 | — | « écrit », « chris », « crier » | — |
| 238 | `pɛl` | pèl | 0.06 | 83 % | 336 | pelle | « m'appelle », « s'appelle », « rappelle » |  |
| 239 | `du` | dou | 0.06 | 83 % | 288 | — | « d'où », « douleur », « doux » | — |
| 240 | `ɛs` | ès | 0.06 | 83 % | 159 | **lettre S** | « est-ce », « espèce », « espérons » | — |
| 241 | `tʁi` | tri | 0.06 | 83 % | 244 | — | « tribunal », « meurtrier », « l'électricité » | — |
| 242 | `ɡʁɑ̃` | gran | 0.06 | 83 % | 195 | — | « grand », « grand-mère », « grands » | — |
| 243 | `fɛ̃` | fin | 0.06 | 84 % | 261 | — | « enfin », « fin », « faim » | — |
| 244 | `kaʁ` | kar | 0.06 | 84 % | 325 | **≈ lettre K (coda ignorée)** | « car », « carter », « quartier » | quart (¼, comme tiers) [image](https://commons.wikimedia.org/wiki/File:Quarter_(PSF).png) |
| 245 | `tjɛ̃` | tien | 0.05 | 84 % | 296 | — | « tiens », « tient », « appartient » | — |
| 246 | `mjø` | mieu | 0.05 | 84 % | 281 | — | « mieux », « demi-heure », « j'aime mieux » | — |
| 247 | `mu` | mou | 0.05 | 84 % | 240 | — | « mourir », « amoureux », « amoureuse » | moue ? 🙎 😗 |
| 248 | `ja` | ia | 0.05 | 84 % | 203 | — | « ia », « y'a », « voyage » | — |
| 249 | `ʁy` | ru | 0.05 | 84 % | 214 | — | « disparu », « rue », « pour une » | rue 🛣️ |
| 250 | `tʁɑ̃` | tran | 0.05 | 84 % | 220 | — | « tranquille », « 30 », « être en » | — |
| 251 | `sje` | sié | 0.05 | 84 % | 237 | — | « dossier », « société », « remercier » | — |
| 252 | `taʁ` | tar | 0.05 | 84 % | 239 | — | « tard », « retard », « star » | — |
| 253 | `mil` | mil | 0.05 | 84 % | 402 | — | « 000 », « mille », « comme il » | mille (1000) [image](https://commons.wikimedia.org/wiki/File:PSP1000.svg) |
| 254 | `tʁə` | tre | 0.05 | 84 % | 259 | — | « autrement », « autrefois », « 90 » | — |
| 255 | `nɛ̃` | nin | 0.05 | 84 % | 266 | — | « n'importe », « en un », « bien un » | nain de jardin [image](https://commons.wikimedia.org/wiki/File:Gnome_Clip_Art.gif) |
| 256 | `tje` | tié | 0.05 | 84 % | 256 | — | « étiez », « moitié », « pitié » | — |
| 257 | `fy` | fu | 0.05 | 84 % | 198 | — | « fut », « futur », « fumer » | fût 🛢️ [image 1](https://commons.wikimedia.org/wiki/File:Barrel_A135,_ATFC_Catalogue_1923.svg) [image 2](https://commons.wikimedia.org/wiki/File:Barrel_(PSF).png) [image 3](https://commons.wikimedia.org/wiki/File:Barrel_-_Delapouite_-_game-icons.svg) |
| 258 | `mɛn` | mèn | 0.05 | 84 % | 269 | — | « semaine », « semaines », « humaine » | — |
| 259 | `mɛtʁ` | mètr | 0.05 | 84 % | 351 | — | « mettre », « maître », « mètres » | mètre 📏 |
| 260 | `pɔ̃` | pon | 0.05 | 84 % | 223 | pont | « pont », « responsable », « réponds » |  |
| 261 | `dɔʁ` | dor | 0.05 | 84 % | 209 | — | « dormir », « j'adore », « dors » | — |
| 262 | `fij` | fii | 0.05 | 85 % | 301 | — | « fille », « filles », « petite-fille » | fille 👧 |
| 263 | `pɔʁt` | port | 0.05 | 85 % | 231 | **≈ pot (coda ignorée)** | « porte », « importe », « n'importe » | porte 🚪 |
| 264 | `kle` | klé | 0.05 | 85 % | 284 | clé | « avec les », « clé », « clés » |  |
| 265 | `pɑ̃s` | pans | 0.05 | 85 % | 180 | **≈ paon (coda ignorée)** | « pense », « penses », « penses-tu » | — |
| 266 | `dɛʁ` | dèr | 0.05 | 85 % | 230 | **≈ dé (coda ignorée)** | « dernière », « dernier », « derniers » | — |
| 267 | `lɛʁ` | lèr | 0.05 | 85 % | 224 | **≈ lait (coda ignorée)** | « l'air », « colère », « populaire » | — |
| 268 | `ɡaʁd` | gard | 0.05 | 85 % | 424 | — | « regarde », « garde », « regarde-moi » | garde 💂 |
| 269 | `ɛks` | èks | 0.05 | 85 % | 476 | — | « excusez-moi », « excuse-moi », « excusez » | — |
| 270 | `fɔ̃` | fon | 0.05 | 85 % | 255 | — | « font », « fond », « profondément » | — |
| 271 | `dɔk` | dok | 0.05 | 85 % | 812 | — | « dr », « docteur », « doc » | — |
| 272 | `zil` | zil | 0.05 | 85 % | 358 | — | « mais il », « mais ils », « pas il » | — |
| 273 | `tjɔ̃` | tion | 0.05 | 85 % | 234 | — | « question », « questions », « étions » | — |
| 274 | `pli` | pli | 0.05 | 85 % | 257 | — | « expliquer », « supplie », « explication » | — |
| 275 | `mɔ̃d` | mond | 0.04 | 85 % | 270 | **≈ mont (coda ignorée)** | « monde », « mondes », « tiers-monde » | monde (≠ terre) ? 🗺️ |
| 276 | `sɛ̃k` | sink | 0.04 | 85 % | 584 | cinq | « cinq », « 5 », « 500 » |  |
| 277 | `dɔn` | don | 0.04 | 85 % | 321 | — | « donne », « donne-moi », « donnes » | — |
| 278 | `ə` | e | 0.04 | 85 % | 327 | **lettre E** | « heureux », « euh », « heureusement » | œufs (plusieurs, ≠ œuf) [image](https://commons.wikimedia.org/wiki/File:Kitchen-egg.svg) |
| 279 | `tʁɛ̃` | trin | 0.04 | 85 % | 197 | train | « train », « être un », « peut-être un » |  |
| 280 | `ɡo` | go | 0.04 | 85 % | 370 | — | « chicago », « gauche », « gosse » | — |
| 281 | `ɡe` | gué | 0.04 | 85 % | 243 | — | « guerre », « fatiguée », « fatigué » | — |
| 282 | `zu` | zou | 0.04 | 85 % | 317 | — | « pas où », « sais où », « cas où » | — |
| 283 | `tik` | tik | 0.04 | 85 % | 246 | — | « politique », « fantastique », « pratique » | tique [image 1](https://commons.wikimedia.org/wiki/File:Female_Ixodes_Scapularis_Tick_(NIH_BioArt_269).svg) [image 2](https://commons.wikimedia.org/wiki/File:Tick_(PSF).png) |
| 284 | `blɛ` | blè | 0.04 | 86 % | 249 | blé | « blessé », « problème », « blessés » |  |
| 285 | `ʒu` | jou | 0.04 | 86 % | 278 | — | « joue », « jour », « bonjour » | joue (à dessiner) |
| 286 | `bʁa` | bra | 0.04 | 86 % | 349 | bras | « bras », « bravo », « embrasser » |  |
| 287 | `paʁs` | pars | 0.04 | 86 % | 501 | **≈ pas (coda ignorée)** | « parce », « que », « par scrutin » | — |
| 288 | `mwɛ̃` | mouin | 0.04 | 86 % | 341 | — | « moins », « témoin », « témoins » | moins ➖ |
| 289 | `sɔn` | son | 0.04 | 86 % | 247 | **≈ seau (coda ignorée)** | « personne », « personnes », « sonne » | — |
| 290 | `dʁwa` | droi | 0.04 | 86 % | 300 | — | « droit », « endroit », « l'endroit » | — |
| 291 | `ʁiv` | riv | 0.04 | 86 % | 354 | **≈ riz (coda ignorée)** | « arrive », « j'arrive », « arrivent » | — |
| 292 | `ʁu` | rou | 0.04 | 86 % | 267 | roue | « rouge », « savoir où », « route » |  |
| 293 | `paʁl` | parl | 0.04 | 86 % | 277 | **≈ pas (coda ignorée)** | « parle », « parles », « parlent » | — |
| 294 | `dɥi` | dui | 0.04 | 86 % | 162 | — | « aujourd'hui », « produit », « conduis » | — |
| 295 | `ʃə` | che | 0.04 | 86 % | 225 | — | « chemin », « cheval », « cheveux » | — |
| 296 | `nɛl` | nèl | 0.04 | 86 % | 388 | **≈ nez (coda ignorée)** | « colonel », « personnel », « personnellement » | — |
| 297 | `kla` | kla | 0.04 | 86 % | 295 | — | « avec la », « déclaration », « jusque-là » | — |
| 298 | `vit` | vit | 0.04 | 86 % | 456 | — | « vite », « invite », « évite » | — |
| 299 | `kuʁ` | kour | 0.04 | 86 % | 265 | — | « cours », « secours », « cour » | — |
| 300 | `tɛn` | tèn | 0.04 | 86 % | 434 | **≈ thé (coda ignorée)** | « capitaine », « certainement », « certaines » | — |
| 301 | `ʁyn` | run | 0.04 | 86 % | 273 | — | « pour une », « encore une », « faire une » | — |
| 302 | `ʒyst` | just | 0.04 | 86 % | 376 | **≈ jus (coda ignorée)** | « juste », « justement », « injuste » | — |
| 303 | `pla` | pla | 0.04 | 86 % | 297 | — | « planète », « place », « plat » | plat 🍲 🥘 🍽️ |
| 304 | `dam` | dam | 0.04 | 86 % | 819 | — | « mme », « madame », « dame » | dame (jeu de dames) [image 1](https://commons.wikimedia.org/wiki/File:Chess_D0d45.svg) [image 2](https://commons.wikimedia.org/wiki/File:Chess_D1d45.svg) |
| 305 | `pʁɑ̃dʁ` | prandr | 0.04 | 86 % | 222 | — | « prendre », « comprendre », « apprendre » | — |
| 306 | `pœʁ` | peur | 0.04 | 86 % | 307 | peur | « peur », « vapeur », « peurs » |  |
| 307 | `sɔm` | som | 0.04 | 86 % | 194 | **≈ seau (coda ignorée)** | « sommes », « sommes-nous », « somme » | — |
| 308 | `nɛs` | nès | 0.04 | 86 % | 260 | **≈ nez (coda ignorée)** | « n'est-ce », « connaissent », « jeunesse » | — |
| 309 | `twaʁ` | toir | 0.04 | 87 % | 329 | — | « histoire », « l'histoire », « histoires » | — |
| 310 | `blɛm` | blèm | 0.04 | 87 % | 302 | **≈ blé (coda ignorée)** | « problème », « problèmes », « probléme » | — |
| 311 | `sibl` | sibl | 0.04 | 87 % | 357 | cible | « possible », « impossible », « cible » |  |
| 312 | `pje` | pié | 0.04 | 87 % | 274 | pied | « pied », « pieds », « papiers » |  |
| 313 | `sœʁ` | seur | 0.04 | 87 % | 275 | — | « professeur », « soeur », « sœur » | — |
| 314 | `ʒɛm` | jèm | 0.04 | 87 % | 227 | **≈ geai (coda ignorée)** | « j'aimerais », « j'aime », « j'aimerai » | gemme ? 💎 |
| 315 | `bɔʁ` | bor | 0.04 | 87 % | 468 | — | « d'abord », « bord », « bordel » | — |
| 316 | `bɔn` | bon | 0.04 | 87 % | 306 | — | « bonne », « bonnes », « abonnement » | — |
| 317 | `tla` | tla | 0.04 | 87 % | 294 | — | « toute la », « reste là », « êtes là » | — |
| 318 | `ʁɛt` | rèt | 0.04 | 87 % | 448 | — | « arrête », « cigarette », « s'arrête » | — |
| 319 | `nyt` | nut | 0.04 | 87 % | 526 | — | « minutes », « minute », « mn » | — |
| 320 | `kyn` | kun | 0.04 | 87 % | 323 | **≈ lettre Q (coda ignorée)** | « qu'une », « aucune », « avec une » | — |
| 321 | `tul` | toul | 0.04 | 87 % | 279 | — | « tout l'monde », « tout-le-monde » | — |
| 322 | `vaj` | vai | 0.03 | 87 % | 211 | — | « travail », « travaille », « travaillent » | — |
| 323 | `sis` | sis | 0.03 | 87 % | 355 | six | « système », « systèmes », « 6 » |  |
| 324 | `ʁiʁ` | rir | 0.03 | 87 % | 303 | rire | « mourir », « rire », « sourire » |  |
| 325 | `mɛʁd` | mèrd | 0.03 | 87 % | 1251 | — | « merde », « t'emmerde », « merdes » | — |
| 326 | `ɔʁ` | or | 0.03 | 87 % | 411 | **≈ eau (coda ignorée)** | « dehors », « hors », « extraordinaire » | or (lingot) 🥇 [image](https://commons.wikimedia.org/wiki/File:Gold_ingot_icon.svg) |
| 327 | `lis` | lis | 0.03 | 87 % | 369 | **≈ lit (coda ignorée)** | « police », « l'histoire », « alice » | lys ⚜️ |
| 328 | `tus` | tous | 0.03 | 87 % | 350 | — | « tous », « êtes tous », « tousses » | — |
| 329 | `dotʁ` | dotr | 0.03 | 87 % | 454 | — | « d'autres », « d'autre », « personned' autre » | — |
| 330 | `tut` | tout | 0.03 | 87 % | 333 | — | « toute », « toutes », « toutefois » | — |
| 331 | `lje` | lié | 0.03 | 87 % | 340 | — | « vouliez », « milliers », « particulier » | — |
| 332 | `ɡʁɛ` | grè | 0.03 | 87 % | 304 | — | « agréable », « malgré », « degrés » | — |
| 333 | `sɑ̃bl` | sanbl | 0.03 | 87 % | 287 | **≈ cent (coda ignorée)** | « ensemble », « semble », « ressemble » | — |
| 334 | `zə` | ze | 0.03 | 87 % | 328 | — | « the », « xena », « elizabeth » | — |
| 335 | `sjɔ` | sio | 0.03 | 87 % | 245 | — | « nationale », « professionnel », « impressionnant » | — |
| 336 | `nɛʁ` | nèr | 0.03 | 87 % | 298 | **≈ nez (coda ignorée)** | « nerveux », « nerveuse », « partenaire » | — |
| 337 | `ʒɛs` | jès | 0.03 | 87 % | 356 | **≈ geai (coda ignorée)** | « j'espère », « majesté », « j'espérais » | — |
| 338 | `ʒy` | ju | 0.03 | 88 % | 352 | jus | « jus », « juré », « juger » |  |
| 339 | `ɡʁɛk` | grèk | 0.03 | 88 % | 1151 | — | « allons-y », « vas-y », « allez-y » | — |
| 340 | `zɛl` | zèl | 0.03 | 88 % | 497 | — | « mlle », « mais elle », « mademoiselle » | — |
| 341 | `katʁ` | katr | 0.03 | 88 % | 618 | quatre | « quatre », « 4 », « 24 » |  |
| 342 | `nɔʁ` | nor | 0.03 | 88 % | 368 | — | « normal », « nord », « normale » | — |
| 343 | `ɡʁa` | gra | 0.03 | 88 % | 342 | — | « grâce », « grave », « gratuite » | — |
| 344 | `tʁyk` | truk | 0.03 | 88 % | 551 | — | « truc », « trucs », « destruction » | — |
| 345 | `vje` | vié | 0.03 | 88 % | 316 | — | « aviez », « vieil », « saviez » | — |
| 346 | `tɛt` | tèt | 0.03 | 88 % | 418 | **≈ thé (coda ignorée)** | « tête », « têtes », « cette tête » | tête 👤 🗿 |
| 347 | `ak` | ak | 0.03 | 88 % | 548 | **≈ lettre A (coda ignorée)** | « á », « â », « réaction » | — |
| 348 | `ʒwe` | joué | 0.03 | 88 % | 308 | — | « jouer », « joué », « jouez » | jouet ? 🧸 🪀 🪁 |
| 349 | `kut` | kout | 0.03 | 88 % | 621 | — | « écoute », « écoute-moi », « coûte » | — |
| 350 | `zjɔ̃` | zion | 0.03 | 88 % | 268 | — | « décision », « l'occasion », « télévision » | — |
| 351 | `jɔ̃` | ion | 0.03 | 88 % | 382 | — | « voyons », « essayons », « soyons » | — |
| 352 | `wɛ` | ouè | 0.03 | 88 % | 1426 | — | « ouais », « arroway », « hathaway » | — |
| 353 | `tɛm` | tèm | 0.03 | 88 % | 592 | **≈ thé (coda ignorée)** | « t'aime », « système », « systèmes » | — |
| 354 | `mje` | mié | 0.03 | 88 % | 343 | — | « premier », « première », « premiers » | — |
| 355 | `jœʁ` | ieur | 0.03 | 88 % | 347 | — | « meilleur », « ailleurs », « meilleure » | — |
| 356 | `baʁ` | bar | 0.03 | 88 % | 603 | — | « bar », « lombardo », « barre » | bar (le café) 🍸 · bar (le poisson) (≠ poisson) (à dessiner) · barre (à dessiner) |
| 357 | `kɔ̃t` | kont | 0.03 | 88 % | 373 | — | « compte », « raconte », « comptes » | — |
| 358 | `bɑ̃` | ban | 0.03 | 88 % | 361 | — | « bande », « abandonné », « abandonner » | banc [image](https://commons.wikimedia.org/wiki/File:Noun_bench_37084.svg) |
| 359 | `ʃaʁ` | char | 0.03 | 88 % | 512 | **≈ chat (coda ignorée)** | « charlie », « charmant », « richard » | char [image](https://commons.wikimedia.org/wiki/File:Tank_(PSF).png) [image](https://commons.wikimedia.org/wiki/File:Chariot_(PSF).jpg) |
| 360 | `fʁɛ` | frè | 0.03 | 88 % | 346 | — | « frais », « frère », « fréquence » | — |
| 361 | `zaʁ` | zar | 0.03 | 88 % | 441 | — | « bizarre », « mozart », « hasard » | — |
| 362 | `tɛs` | tès | 0.03 | 88 % | 319 | **≈ thé (coda ignorée)** | « vitesse », « déteste », « quand est-ce » | — |
| 363 | `bʁi` | bri | 0.03 | 88 % | 372 | — | « gabrielle », « l'abri », « brillant » | brie (≠ fromage) (à dessiner) |
| 364 | `tit` | tit | 0.03 | 88 % | 489 | — | « petite », « petites », « p'tit » | — |
| 365 | `tʁɔ̃` | tron | 0.03 | 88 % | 365 | — | « patron », « trompé », « tromper » | tronc (≠ bois, arbre) 🪵 [image 1](https://commons.wikimedia.org/wiki/File:Tree_trunk_Pinhead_icon.svg) [image 2](https://commons.wikimedia.org/wiki/File:Conifer_trunk_crossection_vascular_tissues.svg) |
| 366 | `bɛl` | bèl | 0.03 | 88 % | 291 | **≈ lettre B (coda ignorée)** | « belle », « belles », « poubelle » | — |
| 367 | `ʃɑ̃s` | chans | 0.03 | 88 % | 576 | — | « chance », « chances », « malchance » | — |
| 368 | `nɛt` | nèt | 0.03 | 88 % | 289 | **≈ nez (coda ignorée)** | « n'êtes », « planète », « lunettes » | — |
| 369 | `mjɛʁ` | mièr | 0.03 | 88 % | 374 | — | « première », « lumière », « lumières » | — |
| 370 | `fis` | fis | 0.03 | 89 % | 460 | — | « fils », « fiston », « sacrifice » | — |
| 371 | `kal` | kal | 0.03 | 89 % | 457 | **≈ lettre K (coda ignorée)** | « calmez-vous », « calme », « calmer » | — |
| 372 | `ʁjɛʁ` | rièr | 0.03 | 89 % | 420 | — | « derrière », « arrière », « carrière » | — |
| 373 | `ʁɛst` | rèst | 0.03 | 89 % | 519 | — | « reste », « restes », « restent » | — |
| 374 | `lu` | lou | 0.03 | 89 % | 353 | loup | « lou », « lucy », « loups » |  |
| 375 | `tle` | tlé | 0.03 | 89 % | 310 | — | « toutes les », « hitler », « déteste les » | — |
| 376 | `dit` | dit | 0.03 | 89 % | 539 | — | « dites », « dites-moi », « dites-vous » | — |
| 377 | `tal` | tal | 0.03 | 89 % | 332 | — | « l'hôpital », « total », « totalement » | — |
| 378 | `dɔ̃k` | donk | 0.03 | 89 % | 577 | — | « donc », « demande donc », « dis-donc » | — |
| 379 | `ʁal` | ral | 0.03 | 89 % | 525 | **≈ rat (coda ignorée)** | « général », « caporal », « amiral » | — |
| 380 | `muʁ` | mour | 0.03 | 89 % | 443 | — | « l'amour », « amour », « d'amour » | — |
| 381 | `ʃwa` | choi | 0.03 | 89 % | 387 | — | « choix », « choisi », « choisir » | — |
| 382 | `naʁ` | nar | 0.03 | 89 % | 389 | — | « connard », « canard », « mon argent » | — |
| 383 | `ɛtʁ` | ètr | 0.03 | 89 % | 502 | — | « être », « étre », « êtres » | — |
| 384 | `mɑ̃d` | mand | 0.03 | 89 % | 393 | — | « demande », « commande », « commandement » | — |
| 385 | `bɛʁ` | bèr | 0.03 | 89 % | 348 | **≈ lettre B (coda ignorée)** | « liberté », « robert », « berlin » | — |
| 386 | `tɔʁ` | tor | 0.03 | 89 % | 399 | — | « tort », « victor », « distorsion » | — |
| 387 | `nœf` | neuf | 0.03 | 89 % | 549 | neuf | « neuf », « 9 », « neufs » |  |
| 388 | `nal` | nal | 0.03 | 89 % | 290 | — | « journal », « tribunal », « finalement » | — |
| 389 | `dyn` | dun | 0.03 | 89 % | 309 | — | « d'une », « demande une », « dunne » | dune 🏜️ |
| 390 | `zɛtʁ` | zètr | 0.03 | 89 % | 390 | — | « pas être », « vais être », « veux être » | — |
| 391 | `pɛ̃` | pin | 0.03 | 89 % | 276 | pain | « copain », « pain », « lapin » |  |
| 392 | `dɛl` | dèl | 0.03 | 89 % | 483 | **≈ dé (coda ignorée)** | « bordel », « d'elle », « modèle » | — |
| 393 | `nɔm` | nom | 0.03 | 89 % | 504 | — | « un homme », « jeune homme », « d'un homme » | — |
| 394 | `fje` | fié | 0.03 | 89 % | 412 | — | « vérifier », « vérifié », « vérifiez » | — |
| 395 | `ɡʁo` | gro | 0.03 | 89 % | 422 | — | « gros », « grosse », « grotesque » | — |
| 396 | `tɛk` | tèk | 0.03 | 89 % | 386 | **≈ thé (coda ignorée)** | « technologie », « détective », « technique » | — |
| 397 | `kœʁ` | keur | 0.03 | 89 % | 378 | cœur | « coeur », « cœur », « cœurs » |  |
| 398 | `vil` | vil | 0.03 | 89 % | 344 | — | « ville », « civil », « villes » | ville 🏙️ 🏘️ |
| 399 | `nœʁ` | neur | 0.03 | 89 % | 449 | **≈ nœud (coda ignorée)** | « honneur », « bonheur », « une heure » | — |
| 400 | `njɛʁ` | nièr | 0.03 | 89 % | 286 | — | « dernière », « manière », « dernières » | — |
| 401 | `sal` | sal | 0.02 | 89 % | 543 | — | « sale », « salle », « sales » | — |
| 402 | `pwɛ̃` | pouin | 0.02 | 89 % | 367 | poing | « point », « points », « poing » |  |
| 403 | `zotʁ` | zotr | 0.02 | 89 % | 426 | — | « les autres », « des autres », « aux autres » | — |
| 404 | `fil` | fil | 0.02 | 89 % | 536 | fil | « fils », « fil », « file » |  |
| 405 | `dɛs` | dès | 0.02 | 89 % | 430 | **≈ dé (coda ignorée)** | « destin », « destruction », « d'espoir » | — |
| 406 | `dyʁ` | dur | 0.02 | 89 % | 478 | — | « dur », « dure », « d'urgence » | — |
| 407 | `zak` | zak | 0.02 | 89 % | 403 | — | « exactement », « désactivé », « pas accepter » | — |
| 408 | `kɔ̃tʁ` | kontr | 0.02 | 90 % | 364 | — | « contre », « rencontre », « rencontres » | — |
| 409 | `kyl` | kul | 0.02 | 90 % | 337 | **≈ lettre Q (coda ignorée)** | « ridicule », « culture », « recule » | — |
| 410 | `blə` | ble | 0.02 | 90 % | 322 | — | « probablement », « bleu », « bleue » | bleu (une tache de couleur) 🟦 🔵 💙 |
| 411 | `plɑ̃` | plan | 0.02 | 90 % | 391 | — | « plan », « plans », « planté » | plant 🌱 🪴 |
| 412 | `sɥit` | suit | 0.02 | 90 % | 622 | — | « suite », « ensuite », « poursuite » | — |
| 413 | `tʁuv` | trouv | 0.02 | 90 % | 429 | — | « trouve », « trouves », « retrouve » | — |
| 414 | `nik` | nik | 0.02 | 90 % | 473 | **≈ nid (coda ignorée)** | « nick », « panique », « unique » | — |
| 415 | `klə` | kle | 0.02 | 90 % | 585 | — | « avec le », « club », « donc le » | — |
| 416 | `zjø` | zieu | 0.02 | 90 % | 383 | — | « les yeux », « mes yeux », « ses yeux » | — |
| 417 | `ɡle` | glé | 0.02 | 90 % | 299 | — | « anglais », « régler », « réglé » | — |
| 418 | `sɑ̃s` | sans | 0.02 | 90 % | 334 | **≈ cent (coda ignorée)** | « sens », « naissance », « connaissance » | — |
| 419 | `plas` | plas | 0.02 | 90 % | 427 | — | « place », « places », « remplacera » | — |
| 420 | `kɔl` | kol | 0.02 | 90 % | 285 | — | « l'école », « école », « l'alcool » | colle [image](https://commons.wikimedia.org/wiki/File:Glue_Bottle_-_The_Noun_Project.svg) |
| 421 | `sɑ̃t` | sant | 0.02 | 90 % | 450 | **≈ cent (coda ignorée)** | « intéressante », « 60 », « 70 » | — |
| 422 | `sɛl` | sèl | 0.02 | 90 % | 371 | sel | « celle », « celles », « sel » |  |
| 423 | `tlə` | tle | 0.02 | 90 % | 508 | — | « êtes le », « faites-le », « juste le » | — |
| 424 | `ɡu` | gou | 0.02 | 90 % | 335 | — | « gouvernement », « goût », « gouverneur » | — |
| 425 | `tɑ̃dʁ` | tandr | 0.02 | 90 % | 360 | — | « attendre », « entendre », « d'attendre » | — |
| 426 | `ɛt` | èt | 0.02 | 90 % | 283 | — | « êtes-vous », « souhaite », « êtes » | — |
| 427 | `tip` | tip | 0.02 | 90 % | 860 | — | « type », « types », « prototype » | — |
| 428 | `tʁy` | tru | 0.02 | 90 % | 593 | — | « truc », « trucs », « truman » | — |
| 429 | `vɛl` | vèl | 0.02 | 90 % | 326 | **≈ lettre V (coda ignorée)** | « nouvelle », « nouvelles », « cervelle » | — |
| 430 | `ziʁ` | zir | 0.02 | 90 % | 463 | — | « plaisir », « choisir », « désir » | — |
| 431 | `zɔm` | zom | 0.02 | 90 % | 616 | — | « les hommes », « des hommes », « mes hommes » | — |
| 432 | `kʁo` | kro | 0.02 | 90 % | 496 | — | « accrochez-vous », « crochet », « escroc » | croc (≠ dent) [image 1](https://commons.wikimedia.org/wiki/File:Fang_2_(PSF).png) [image 2](https://commons.wikimedia.org/wiki/File:Fang_3_(PSF).png) |
| 433 | `fle` | flé | 0.02 | 90 % | 419 | — | « réfléchir », « réfléchi », « réfléchis » | — |
| 434 | `dəv` | dev | 0.02 | 90 % | 330 | **≈ deux (coda ignorée)** | « devenu », « devenir », « devenue » | — |
| 435 | `pwa` | poi | 0.02 | 90 % | 345 | pois | « poisson », « poids », « poitrine » |  |
| 436 | `sɛp` | sèp | 0.02 | 90 % | 385 | **≈ lettre C (coda ignorée)** | « accepter », « accepté », « réception » | cèpe 🍄‍🟫 🍄 |
| 437 | `jø` | ieu | 0.02 | 90 % | 510 | — | « merveilleux », « joyeux », « meilleur » | yeux (≠ vu) 👁️ |
| 438 | `fʁɛʁ` | frèr | 0.02 | 90 % | 400 | — | « frère », « frères », « demi-frère » | — |
| 439 | `piʁ` | pir | 0.02 | 90 % | 656 | — | « pire », « vampires », « respire » | — |
| 440 | `vʁa` | vra | 0.02 | 90 % | 421 | — | « trouvera », « arrivera », « devra » | — |
| 441 | `kʁa` | kra | 0.02 | 90 % | 447 | — | « écrasé », « craquer », « manquera » | — |
| 442 | `vjø` | vieu | 0.02 | 90 % | 509 | — | « vieux », « suiviejusqu'à », « trouve young-eun » | vieux 👴 🧓 |
| 443 | `pʁɛs` | près | 0.02 | 90 % | 423 | — | « presque », « presse », « prestige » | — |
| 444 | `jo` | io | 0.02 | 90 % | 544 | — | « tuyau », « york », « maillot » | — |
| 445 | `djo` | dio | 0.02 | 90 % | 552 | — | « idiot », « radio », « studio » | — |
| 446 | `ʁɛj` | rèi | 0.02 | 90 % | 439 | — | « pareil », « oreilles », « appareil » | — |
| 447 | `ʃɛʁʃ` | chèrch | 0.02 | 90 % | 486 | — | « cherche », « recherche », « recherches » | — |
| 448 | `pɛk` | pèk | 0.02 | 90 % | 521 | **≈ lettre P (coda ignorée)** | « spectacle », « inspecteur », « l'inspecteur » | — |
| 449 | `mij` | mii | 0.02 | 90 % | 479 | — | « famille », « familles », « camille » | — |
| 450 | `mɛk` | mèk | 0.02 | 90 % | 994 | — | « mec », « mecs », « mexique » | — |
| 451 | `viʁ` | vir | 0.02 | 90 % | 741 | — | « servir », « navire », « vire » | — |
| 452 | `njɔ̃` | nion | 0.02 | 90 % | 339 | — | « mignon », « réunion », « opinion » | — |
| 453 | `fʁɑ̃` | fran | 0.02 | 91 % | 228 | — | « français », « frankie », « francs » | — |
| 454 | `vɛ̃t` | vint | 0.02 | 91 % | 924 | **≈ vin (coda ignorée)** | « 24 », « 25 », « 22 » | — |
| 455 | `bwa` | boi | 0.02 | 91 % | 293 | bois | « bois », « boire », « boîte » |  |
| 456 | `maʁʃ` | march | 0.02 | 91 % | 645 | — | « marche », « marches », « marchera » | marche d'escalier [image](https://commons.wikimedia.org/wiki/File:Stairs-solid.svg) |
| 457 | `tak` | tak | 0.02 | 91 % | 469 | — | « taxi », « contact », « attaque » | — |
| 458 | `tʁɑ̃t` | trant | 0.02 | 91 % | 694 | — | « 30 », « 35 », « 36 » | trente (30) [image](https://commons.wikimedia.org/wiki/File:Notice_E.5.1._Berthing_lateral_limit.svg) |
| 459 | `ʁɑ̃t` | rant | 0.02 | 91 % | 571 | — | « 40 », « différente », « différentes » | — |
| 460 | `diz` | diz | 0.02 | 91 % | 528 | — | « disent », « dise », « dises » | — |
| 461 | `tabl` | tabl | 0.02 | 91 % | 314 | — | « table », « véritable », « portable » | table [image](https://commons.wikimedia.org/wiki/File:Table_(PSF).png) |
| 462 | `zis` | zis | 0.02 | 91 % | 538 | — | « des histoires », « résistance », « résister » | — |
| 463 | `vʁi` | vri | 0.02 | 91 % | 324 | — | « devriez », « devrions », « ouvrir » | — |
| 464 | `pɔz` | poz | 0.02 | 91 % | 381 | **≈ pot (coda ignorée)** | « suppose », « pose », « pause » | pause ⏸️ |
| 465 | `lwa` | loi | 0.02 | 91 % | 440 | — | « loi », « l'oiseau », « loyer » | — |
| 466 | `ljø` | lieu | 0.02 | 91 % | 462 | — | « lieu », « milieu », « lieux » | — |
| 467 | `ɡy` | gu | 0.02 | 91 % | 588 | — | « á », « régulièrement », « guts » | — |
| 468 | `mad` | mad | 0.02 | 91 % | 1603 | — | « mlle », « mademoiselle », « madvig » | — |
| 469 | `ʁɛl` | rèl | 0.02 | 91 % | 485 | — | « pour elle », « naturellement », « naturel » | — |
| 470 | `ʁœʁ` | reur | 0.02 | 91 % | 396 | — | « erreur », « procureur », « horreur » | — |
| 471 | `plɛ̃` | plin | 0.02 | 91 % | 490 | — | « plein », « plains », « pleins » | — |
| 472 | `ɛɡ` | èg | 0.02 | 91 % | 640 | — | « exactement », « exact », « existe » | — |
| 473 | `zɛks` | zèks | 0.02 | 91 % | 499 | — | « vous expliquer », « des excuses », « mes excuses » | — |
| 474 | `lɛk` | lèk | 0.02 | 91 % | 384 | **≈ lait (coda ignorée)** | « alex », « l'électricité », « électrique » | — |
| 475 | `ʒøn` | jeun | 0.02 | 91 % | 380 | **≈ jeu (coda ignorée)** | « jeune », « jeunes », « nugenesis » | — |
| 476 | `nis` | nis | 0.02 | 91 % | 445 | **≈ nid (coda ignorée)** | « une histoire », « ministère », « bénisse » | — |
| 477 | `tʁɑ̃s` | trans | 0.02 | 91 % | 573 | — | « transmission », « transport », « transfert » | — |
| 478 | `dɛtʁ` | dètr | 0.02 | 91 % | 491 | **≈ dé (coda ignorée)** | « d'être », « l'habitude d'être », « d'étre » | — |
| 479 | `pʁɛ̃` | prin | 0.02 | 91 % | 408 | — | « princesse », « principe », « principal » | — |
| 480 | `ɡɛʁ` | guèr | 0.02 | 91 % | 542 | — | « guerre », « guère », « vulgaire » | — |
| 481 | `ʁøz` | reuz | 0.02 | 91 % | 366 | — | « heureuse », « amoureuse », « heureusement » | — |
| 482 | `lɑ̃s` | lans | 0.02 | 91 % | 651 | — | « silence », « lance », « lancement » | lance [image 1](https://commons.wikimedia.org/wiki/File:Spear_icon.svg) [image 2](https://commons.wikimedia.org/wiki/File:Spear_(PSF).png) |
| 483 | `ʒɑ̃ʁ` | janr | 0.02 | 91 % | 686 | — | « genre », « genre-là », « genres » | — |
| 484 | `kɑ̃t` | kant | 0.02 | 91 % | 966 | — | « 50 », « cinquante », « fréquente » | — |
| 485 | `daʁ` | dar | 0.02 | 91 % | 320 | — | « d'argent », « radar », « d'artifice » | dard 🦂 |
| 486 | `sɛk` | sèk | 0.02 | 91 % | 752 | **≈ lettre C (coda ignorée)** | « sec », « sexy », « secteur » | — |
| 487 | `jɑ̃` | ian | 0.02 | 91 % | 523 | — | « voyant », « brillant », « ayant » | — |
| 488 | `taʒ` | taj | 0.02 | 91 % | 395 | — | « davantage », « étage », « sauvetage » | — |
| 489 | `jɛ̃` | ien | 0.02 | 91 % | 522 | — | « moyen », « moyens », « citoyen » | — |
| 490 | `lwɛ̃` | louin | 0.02 | 91 % | 533 | — | « loin », « lointain », « lointaines » | — |
| 491 | `mœʁ` | meur | 0.02 | 91 % | 515 | — | « meurs », « meurt », « meurtrier » | — |
| 492 | `ʁjø` | rieu | 0.02 | 91 % | 633 | — | « sérieux », « curieux », « furieux » | — |
| 493 | `lɛks` | lèks | 0.02 | 91 % | 524 | **≈ lait (coda ignorée)** | « alex », « l'extérieur », « l'expérience » | — |
| 494 | `tɑ̃t` | tant | 0.02 | 91 % | 416 | tente | « contente », « importante », « tente » |  |
| 495 | `tis` | tis | 0.02 | 91 % | 401 | — | « cette histoire », « justice », « avertissement » | — |
| 496 | `ʃɑ̃ʒ` | chanj | 0.02 | 91 % | 547 | — | « change », « changement », « changera » | — |
| 497 | `zœʁ` | zeur | 0.02 | 91 % | 406 | — | « deux heures », « des heures », « quelques heures » | — |
| 498 | `fʁi` | fri | 0.02 | 91 % | 628 | — | « fric », « frigo », « frieda » | — |
| 499 | `vik` | vik | 0.02 | 91 % | 782 | — | « victime », « victor », « victimes » | — |
| 500 | `ʁəv` | rev | 0.02 | 91 % | 500 | — | « revenir », « revenu », « revenez » | — |

## Méthode

### Pourquoi un calcul maison

Aucune liste publiée ne convient. Lexique donne la syllabation et la fréquence de chaque mot (sous-titres et livres), et les syllabaires du français (InfoSyll, Lexique-Infra) comptent les syllabes à l'intérieur des mots, dans leur propre notation. Or le moteur découpe ses unités sur la phrase entière, à travers les mots : `vous avez` donne `vu.za.ve`, `c'est un` donne `sɛ.tœ̃`. Ces sons de liaison et d'enchaînement sont fréquents (`za` est 24e). Pour compter les mêmes unités que le moteur, il faut passer un corpus dans sa propre chaîne.

### Corpus

- **Principal : des sous-titres de films**, OpenSubtitles 2018 en français (OPUS). 199 994 répliques tirées au hasard parmi 4,3 millions de lignes, celles des 40 premiers Mo du fichier compressé, qui en fait 1 Go. Les dialogues de films sont ce qui, librement disponible, se rapproche le plus de l'écrit familier d'un Slack : phrases courtes, à la première et à la deuxième personne.
- **Contre-épreuve : Tatoeba**, 200 000 phrases tirées au hasard. Registre plus neutre et plus écrit. Le classement est stable : 91 des 100 premiers sons et 437 des 500 premiers sont les mêmes dans les deux corpus, et la couverture mesurée diffère de 3 points au plus.
- **Nettoyage** : tirets de dialogue et balises retirés ; répliques de plus de 100 caractères (la limite du moteur), sans lettre ou chantées (♪) écartées.

### Chaîne

Chaque réplique passe par les fonctions du moteur, dans l'état du 7 novembre (avec F10) : tables de correction, eSpeak NG par Phonemizer avec le backend du moteur, `fix_phonemes`, puis `syllabify` ; le choix des images rejoue `_best_plan`. Les sons sont comptés après neutralisation (`NEUTRAL` : `e` = `ɛ`, `o` = `ɔ`, `a` = `ɑ`, `ɛ̃` = `œ̃`, `ə` = `ø` = `œ`), puisque c'est sous cette forme que le moteur cherche les images.

Les lettres de C3 sont prises avec la prononciation du backlog : A, B `be`, C `se`, D `de`, E `ə`, F `ɛf`, G `ʒe`, H `aʃ`, I, J `ʒi`, K `ka`, L `ɛl`, M `ɛm`, N `ɛn`, O, P `pe`, Q `ky`, R `ɛʁ`, S `ɛs`, T `te`, U `y`, V `ve`, X `iks`, Z `zɛd`. W et Y font deux unités ou plus et sont laissés de côté.

### Limites

- **Des films, pas Slack.** Le vouvoiement du doublage est surreprésenté (`vu` est 10e, `za` et `ze` viennent surtout de « vous avez », « vous êtes »). L'écrit familier abrégé (« jsuis », « chui », « ptdr »), les anglicismes techniques et les emojis manquent. Une fois Slack branché, il faudra refaire la mesure sur de vrais messages.
- **eSpeak se trompe parfois sur un mot isolé** (`dos` → `dɔs`, `vis` → `vi`). Les idées d'images ont été vérifiées une à une à l'oreille, pas seulement avec eSpeak ; `vis` a été écarté, et `dos` demande une `prononciation`.
- **Exemples** : ils ne sont pas relevés quand eSpeak ne découpe pas la réplique en autant de mots qu'elle en compte (3 % des répliques : nombres, mots composés).

### Sources

- [Lexique 3.83](http://www.lexique.org/), New, Pallier et al., licence CC BY-SA 4.0.
- [OpenSubtitles 2018 sur OPUS](https://opus.nlpl.eu/) (fichier `OPUS-OpenSubtitles/v2018/mono/fr.txt.gz`) : P. Lison et J. Tiedemann (2016), *OpenSubtitles2016: Extracting Large Parallel Corpora from Movie and TV Subtitles*, LREC 2016.
- [Tatoeba](https://tatoeba.org/), export des phrases françaises, licence CC BY 2.0 FR.
- [Noto Emoji](https://github.com/googlefonts/noto-emoji) (dossier `3D/png/512`) pour les emojis, [Wikimedia Commons](https://commons.wikimedia.org/) pour les images, avec la licence de chaque fichier sur sa page.
