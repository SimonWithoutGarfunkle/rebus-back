# Décisions transverses

## S0 — Phonétisation et unités sonores (3 novembre 2026)

Spike réalisé avec eSpeak NG 1.52.0 et Phonemizer 3.6.0, sur les tournures de l'annexe C du cadrage, des phrases familières et les 50 unités doubles de l'annexe A.

### 1. Phonétisation

La phrase entière est phonétisée d'un seul appel, pas mot par mot : eSpeak gère alors les liaisons (`les amis` → `le-z ami`, `sont arrivés` → `sɔ̃t aʁive`).

Réglages retenus :
- `EspeakBackend("fr-fr", language_switch="remove-flags")`, instancié une seule fois puis réutilisé. Le créer coûte environ 1,3 s ; `phonemize()` le recrée à chaque appel (environ 80 ms par appel), alors qu'avec un backend réutilisé une phrase prend moins d'une milliseconde.
- `Separator(phone=".", word="|")` pour récupérer les phonèmes un par un, avec les frontières de mots.

Constats sur la sortie d'eSpeak, que le moteur doit corriger :

| Constat | Exemple | Traitement |
|---|---|---|
| Jamais de `ɥ` : il sort `y` suivi de `i` | `suis` → `s.y.i` | `y` suivi de `i` devient `ɥ`. Ailleurs, `y` reste une voyelle : `nuage` → `ny.aʒ`, deux unités comme dans l'annexe A |
| Marque de longueur | `pâte` → `aː`, `fantôme` → `oː` | supprimer `ː` |
| Consonne doublée | `pizza` → `p.i.z.z.a` | fusionner deux consonnes identiques consécutives |
| Mot anglais détecté | `witcher` → `(en)w.ɪ.tʃ.ə` | `remove-flags` retire les balises, puis les phonèmes non français sont ramenés au plus proche (`ɪ`→`i`, `ʊ`→`u`, `ʌ`→`œ`, `æ`→`a`, `ɹ`/`r`→`ʁ`, `θ`→`s`, `ð`→`z`, `h` supprimé) |
| Phonème vide en début de mot à voyelle ou semi-voyelle | `youtube` → `.j.u.t.y.b` | ignorer les phonèmes vides |
| Le g est le caractère IPA `ɡ` (U+0261), pas `g` | `dragon` → `d.ʁ.a.ɡ.ɔ̃` | toujours utiliser `ɡ` dans les tables |
| `tʃ` et `dʒ` arrivent en un seul phonème | `match` → `m.a.tʃ` | consonnes à part entière |

Comportements utiles d'eSpeak, à conserver tels quels :
- Les chiffres sont lus (`2 bières` → `dø bjɛʁ`, `witcher 3` → `… tʁwa`) et la ponctuation est ignorée.
- Les sigles et les noms inconnus sont lus de façon plausible : `OK` → `oke`, `Simon` → `simɔ̃`, `Kubernetes` → `kybɛʁnət`.
- Les schwas sont conservés à l'intérieur de la phrase (`je me dis` → `ʒə mə di`, trois unités) et supprimés en fin de mot (`liste` → `list`, `texte` → `tɛkst`). L'oral familier en élide davantage (« j'me dis »). Le moteur garde la sortie d'eSpeak, et l'élision du schwa devient une approximation possible (section 4).

### 2. Unité sonore = syllabe phonétique

Une unité sonore est une syllabe de la suite de phonèmes de la phrase entière, sans tenir compte des frontières de mots. C'est l'enchaînement de l'oral, et c'est ce qui fait marcher un rébus : `chat` + `pot` = `chapeau`, et `il y a` donne `i.li.a`.

Algorithme :
1. Les noyaux sont les voyelles : `a ɑ e ɛ i o ɔ u y ø œ ə ɑ̃ ɛ̃ ɔ̃ œ̃`. Les semi-voyelles `j w ɥ` sont des consonnes.
2. Entre deux noyaux, la coupe donne à la syllabe suivante la plus longue attaque légale. Une attaque légale est une consonne seule, ou une occlusive ou `f`/`v` suivie de `l` ou `ʁ` (`tʁ`, `bl`, `fʁ`…), dans les deux cas éventuellement suivie de semi-voyelles (`tʁwa`, `vjɛʁ`, `pja`). Le reste du groupe va en coda de la syllabe précédente : `mak.si`, `tɛʁ.mi.nal`.
3. Les consonnes avant le premier noyau vont à la première syllabe, celles après le dernier à la dernière : `tɛkst`, `list`.

Pas d'exception aux frontières de mots. Le spike en a testé une : ne pas rattacher une consonne finale à la semi-voyelle qui commence le mot suivant. Elle corrigeait `sur youtube` (`syʁ.ju.tyb` au lieu de `sy.ʁju.tyb`), mais cassait les liaisons (`un oiseau` → `œ̃n.wa.zo` au lieu de `œ̃.nwa.zo`). eSpeak colle en effet la consonne de liaison au mot précédent, et elle ne se distingue pas d'une consonne finale prononcée.

Vérifications :
- Les 50 mots de l'annexe A donnent tous exactement deux unités (50/50). Le découpage correspond à celui de l'annexe, avec la prononciation comme référence : `piano` → `pja.no`, `miroir` → `mi.ʁwaʁ`, `nuage` → `ny.aʒ`.
- Les entrées du catalogue sont découpées par la même chaîne : leur prononciation est calculée par eSpeak à partir du mot, avec une correction manuelle possible. La phrase et le catalogue sont ainsi toujours comparés dans la même représentation.

### 3. Segments texte : orthographe simplifiée

Une unité sans illustration s'affiche dans une orthographe simplifiée tirée de ses phonèmes, et non avec les lettres de la phrase. Une unité à cheval sur deux mots ne correspond à aucun morceau de la phrase écrite, et l'orthographe simplifiée est dans l'esprit du rébus.

| Phonèmes | Texte | Phonèmes | Texte |
|---|---|---|---|
| `a ɑ` | a | `ʃ` | ch |
| `e` | é | `ʒ` | j |
| `ɛ` | è | `k` | k |
| `o ɔ` | o | `ɡ` | g (gu devant i, é, è) |
| `u` | ou | `ɲ` | gn |
| `y` | u | `ʁ` | r |
| `ø œ` | eu | `j` | i (`jɛ̃` → ien) |
| `ə` | e | `w` | ou (`wa` → oi) |
| `ɑ̃` | an | `ɥ` | u |
| `ɛ̃` | in | `tʃ` | tch |
| `ɔ̃` | on | autres consonnes | lettre usuelle |
| `œ̃` | un | | |

### 4. Comparer des prononciations

Deux unités sont identiques si elles le sont après neutralisation des oppositions que la plupart des locuteurs ne font pas, ou qu'eSpeak ne rend pas de façon stable :

- `e` = `ɛ` (`c'est` → `sɛ`, mais `ses` → `se`)
- `o` = `ɔ`, `a` = `ɑ`, `ɛ̃` = `œ̃` (`brin` / `brun`)
- `ə` = `ø` = `œ` : c'est ce qui permet d'utiliser `jeu` pour « je », un grand classique du rébus.

Cette neutralisation suffit pour F4, qui ne cherche que des correspondances exactes. Les approximations candidates, de la plus sûre à la moins sûre :
- élision d'un schwa : `ʒə.mə.di` ≈ `ʒəm.di` ;
- consonne finale ignorée : `fɔʁ` ≈ `fo` ;
- voisement : `p`/`b`, `t`/`d`, `k`/`ɡ`, `f`/`v`, `s`/`z`, `ʃ`/`ʒ` ;
- unités voisines regroupées autrement : `il.i.a` au lieu de `i.li.a`, pour utiliser `île`.

F6b met en œuvre les deux premières. Les deux autres attendront que la planche F5 en montre le besoin.

### 5. Exemples

| Phrase | Unités | Texte de secours |
|---|---|---|
| c'est pas | `sɛ.pa` | sè · pa |
| j'ai lu | `ʒe.ly` | jé · lu |
| je suis pas | `ʒə.sɥi.pa` | je · sui · pa |
| il y a | `i.li.a` | i · li · a |
| un peu | `œ̃.pø` | un · peu |
| maxi dak | `mak.si.dak` | mak · si · dak |
| witcher 3 | `wi.tʃə.tʁwa` | oui · tche · troi |
| le terminal | `lə.tɛʁ.mi.nal` | le · tèr · mi · nal |
| éditeur de texte | `e.di.tœʁ.də.tɛkst` | é · di · teur · de · tèkst |
| je crois qu'il | `ʒə.kʁwa.kil` | je · kroi · kil |
| le meilleur d'entre nous | `lə.mɛ.jœʁ.dɑ̃tʁ.nu` | le · mè · ieur · dantr · nou |
| liste ne contient que moi | `list.nə.kɔ̃.tjɛ̃.kə.mwa` | list · ne · kon · tien · ke · moi |
| les enfants sont arrivés | `le.zɑ̃.fɑ̃.sɔ̃.ta.ʁi.ve` | lé · zan · fan · son · ta · ri · vé |
| je suis en retard, désolé ! | `ʒə.sɥi.zɑ̃.ʁə.taʁ.de.zo.le` | je · sui · zan · re · tar · dé · zo · lé |
| on va au cinéma ce soir | `ɔ̃.va.o.si.ne.ma.sə.swaʁ` | on · va · o · si · né · ma · se · soir |
| c'est vraiment génial | `sɛ.vʁɛ.mɑ̃.ʒe.njal` | sè · vrè · man · jé · nial |
| cuisine, lui et huit nuages | `kɥi.zin.lɥi.e.ɥi.ny.aʒ` | kui · zin · lui · é · ui · nu · aj |
| un oiseau | `œ̃.nwa.zo` | un · noi · zo |

### 6. Limites constatées

- **Syllabes lourdes.** `tɛkst`, `dɑ̃tʁ`, `list` ou `kɔʁn` trouveront rarement une illustration exacte. Ils relèvent des approximations de F6b (consonne finale ignorée) ou du secours texte.
- **Schwas.** Les phrases à la première personne, dominantes dans l'historique Slack, commencent presque toutes par `ʒə`. Une bonne illustration pour `ʒə`/`ʒø` (jeu) couvrira beaucoup de rébus.
- **Consonne finale devant semi-voyelle.** Elle passe au mot suivant : `sur youtube` → `sy.ʁju.tyb`, `tome hier` → `tɔ.mjɛʁ`. Ce sont des unités difficiles à illustrer, à surveiller sur la planche F5.
- **Mots étrangers et noms propres.** Prononciation plausible mais pas toujours celle du groupe (`witcher` → `wi.tʃə`). Rien à prévoir pour le POC : ils finissent en secours texte.
- **Choix d'eSpeak pour e/ɛ, o/ɔ.** Pas toujours ceux d'un locuteur, d'où la neutralisation de la section 4.

## C1 — Illustrations (6 novembre 2026)

- Images matricielles (PNG, ou WebP), pas de SVG : on veut un rendu coloré et ludique, pas des pictogrammes sobres. CairoSVG n'est donc pas ajouté (cadrage §8).
- Premier lot : 189 emojis Noto 3D de Google, en PNG 256 × 256 px sur fond transparent, sous licence libre (voir `catalogue/README.md`). Ils se reconnaissent sans légende en petit format et ont tous la même taille et le même style. Ce lot est provisoire : les images seront remplacées au fur et à mesure.
- Options écartées : Google Images (filigranes, fonds à détourer, styles disparates, images protégées) ; Fluent Emoji 3D de Microsoft (moins détaillés).
- `catalogue/catalogue.csv` associe chaque mot à son image. Les noms de fichiers sont en ASCII pour éviter les problèmes d'encodage des accents entre macOS et Git.
- 139 mots d'une unité et 50 de deux unités. Ces 50 mots sont ceux de l'annexe A, moins rivière, forêt, jardin et trésor, faute d'emoji convaincant ; ils sont remplacés par poisson, hibou, ciseaux et caca. Chaque mot a été passé dans la chaîne de S0 (sections 1 et 2), et son nombre d'unités est conforme.
- Complément du même jour, après analyse d'un vrai message du Slack : 11 emojis (mont, quille, croix, son, saint, rond, pois, chaud, froid, rire, peur), plus un geai pour « j'ai », l'une des expressions les plus fréquentes, qui n'existe pas en emoji. Ce geai est une planche de Keulemans (1869, domaine public) prise sur Wikimedia Commons et détourée. C'est la première image hors emoji : elle détonne un peu, et elle montre le gabarit attendu pour les remplacements.

## Moteur et interfaces (6 novembre 2026)

Décisions prises en relisant le backlog, avant F1.

### Exécution

- Le POC tourne en local : `rebus web` sur le poste, et les rébus se partagent à la main dans le Slack. Un déploiement sur un serveur viendra peut-être plus tard, sans authentification. Cela tranche le point du cadrage §9 sur l'accès à l'interface web.
- Pas de lien de partage Gradio (`share=True`) : il passe par un service distant.

### Ligne de commande

Des sous-commandes, avec argparse : `rebus explain "<phrase>"` (F1), `rebus web` (F2), `rebus sheet` (F5). Avec la phrase en argument direct, on n'aurait pas pu ajouter d'autres commandes.

### Choix du rébus

Pour une même phrase, plusieurs rébus sont possibles : chaque unité peut être couverte par une image simple exacte, une image double, une image approchée ou du texte. Ils se classent ainsi :
1. le moins d'unités en texte ;
2. à égalité, le moins d'approximations.

À égalité sur ces deux critères, les rébus se valent : une image double vaut deux images simples, et deux images de même son se valent. F7 tire au hasard parmi eux : c'est ce qui donne les variantes de « régénérer », sur tout le rébus et pas seulement sur l'image d'un son. Les doubles ne remplacent donc pas systématiquement les simples (cadrage §4.2). Avant F7, le choix est fixe : la première image du CSV (F4), puis le moins de segments (F6a).

Pas de poids par image : une illustration peu reconnaissable se remplace ou se retire du catalogue.

### Mesure de départ

Avec un prototype jetable de la chaîne S0, qui retrouve les exemples de S0 §5 :
- un seul son du catalogue a deux images : `ver` / `verre`. Des variantes limitées aux images de même son seraient presque inexistantes ;
- sur 20 phrases (annexe C et S0 §5), la correspondance exacte de F4 couvre 29 unités sur 87. La majorité d'images demandée par le cadrage (§7) dépend donc de F6a, F6b et de l'enrichissement du catalogue.

## Stabilisation avant Slack (7 novembre 2026)

Décisions prises après les premiers essais du POC complet (F1 à F8), avant l'intégration Slack. Les mesures viennent de prototypes jetables, hors du dépôt.

### Mesure de départ

Sur la planche F5 (26 phrases), 36 unités sur 96 sont en image (38 %). Les unités restées en texte sont surtout des syllabes grammaticales courtes : `sɛ` (4 fois), `sɥi` (3), puis `lə`, `e`, `di`, `kə`, `zɑ̃`, `zo` (2 chacune). Peu d'objets se nomment ainsi : ajouter des noms d'objets au hasard ferait peu monter la couverture.

### Couverture du catalogue

- **Lettres de l'alphabet comme illustrations : acceptées** (C3). C'est un classique du rébus : C pour « c'est », G pour « j'ai », K pour « ca ». Prototype : de 38 % à 46 % d'unités en image.
- **Image à consonne finale en trop (« sept » pour « c'est », « lune » pour « lu ») : écartée** par l'utilisateur, bien que le prototype ait mesuré 57 % (61 % avec les lettres) en ne tolérant qu'une seule consonne finale. Elle s'ajoute aux approximations de S0 §4 qui attendent un besoin démontré.
- **Les sons manquants sont listés sur la planche** (F11), pour choisir les prochaines illustrations là où elles rapportent le plus.

### Fautes d'orthographe

eSpeak lit ce qui est écrit : « ca » → `ka`, « cafe » → `kaf`, « ete » → `it`. « tres » et « pres » ne produisent aucune voyelle : « tres bien » → `tʁbjɛ̃`, et « pres » seul fait échouer le moteur (« aucun son prononçable »). Seuls comptent les accents qui changent le son : « a »/« à » ou « ou »/« où » sont sans effet.

Options essayées sur 37 fautes qui changent le son et sur 72 mots à préserver (argot, noms propres, mots de `docs/phrases.txt`) :

| Option | Résultat |
|---|---|
| pyspellchecker 0.9.1 (fr, MIT) | 28 fautes sur 37 ; abîme 14 mots (`maxi` → `mari`, `ok` → `on`, `simon` → `sinon`, `ya` → `la`) et les élisions (« c'est » → « a'est »). Écarté. |
| Table générée depuis Lexique 3.83 (CC BY-SA 4.0) | 36 fautes sur 37 (seule ratée : `cest`, sans rapport avec les accents) ; aucun mot abîmé. Sur `phrases.txt` sans accents, 25 phrases sur 26 retrouvées. **Retenu.** |
| Grammalecte 2.3 (GPL 3, 24 Mo, pas sur PyPI) | Non testé. Seul candidat qui pourrait corriger selon le contexte (« j'ai mange »), mais lourd, et il suggère sans corriger. Écarté. |
| reaccentue (GitHub) | Non testé : même principe que Lexique, conçu pour les adresses OpenStreetMap, sans licence visible. Écarté. |

Retenu (F10) :
- Lexique 3.83 est une nouvelle dépendance de données, acceptée par l'utilisateur le 7 novembre 2026. Il ne sert qu'à générer `catalogue/accents.csv` ; son TSV n'est pas versionné.
- Un mot sans accent n'est corrigé que si sa forme sans accent n'est pas elle-même un mot de Lexique : « mange », « arrive » et « mais » restent tels quels. Entre plusieurs formes accentuées, on prend la plus fréquente.
- Une table écrite à la main (`catalogue/corrections.csv`) couvre le reste (`cest` → `c'est`) et l'emporte sur la table générée.
- Limite connue : pas de correction selon le contexte. « les enfants sont arrives » reste tel quel, puisque « arrives » existe.

## Prononciations forcées (26 novembre 2026)

Les premiers testeurs bloquaient sur des images rattachées à un son par la colonne `prononciation` du catalogue, que le moteur compte comme exactes (« zombie » lu « zun » pour « zin »). Sur les 19 prononciations forcées, décision de l'utilisateur :
- **Forçage léger, gardé** : consonne finale ignorée (`sac` lu « sa », 10 entrées) ou voyelle rapprochée (`zen` lu « zan »). Ce sont des choix faits image par image, à distinguer de l'approximation automatique « consonne finale en trop » écartée plus haut.
- **Forçage lourd, retiré** : syllabe entière ignorée ou mot sans rapport (`zzz`, `zéro`, `nana`, `pourri`, `kiwi`, `micro`, `jaguar`, `zombie`).
- Le forçage lourd reste possible pour des mots propres au groupe (private jokes), listés dans `catalogue/README.md` avec leur raison. La liste est vide pour l'instant.
