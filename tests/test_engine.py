import collections
import itertools
import random
import time
from pathlib import Path

import pytest

import rebus.catalogue
import rebus.engine
from rebus.catalogue import (
    ACCENTS_PATH,
    CATALOGUE_PATH,
    CORRECTIONS_PATH,
    CatalogueEntry,
    load_catalogue,
    load_corrections,
)
from rebus.engine import (
    ELIDED_SCHWA,
    IGNORED_CODA,
    RebusError,
    _neutral,
    _repository_catalogue,
    _repository_corrections,
    analyze,
    fix_phonemes,
)
from rebus.plan import ImageSegment, TextSegment
from rebus.sheet import PHRASES_PATH, covered_units, read_sentences

IMAGES = CATALOGUE_PATH.parent / "images"

EXAMPLES = [
    ("c'est pas", "sɛ.pa", "sè · pa"),
    ("j'ai lu", "ʒe.ly", "jé · lu"),
    ("je suis pas", "ʒə.sɥi.pa", "je · sui · pa"),
    ("il y a", "i.li.a", "i · li · a"),
    ("un peu", "œ̃.pø", "un · peu"),
    ("maxi dak", "mak.si.dak", "mak · si · dak"),
    ("witcher 3", "wi.tʃə.tʁwa", "oui · tche · troi"),
    ("le terminal", "lə.tɛʁ.mi.nal", "le · tèr · mi · nal"),
    ("éditeur de texte", "e.di.tœʁ.də.tɛkst", "é · di · teur · de · tèkst"),
    ("je crois qu'il", "ʒə.kʁwa.kil", "je · kroi · kil"),
    (
        "le meilleur d'entre nous",
        "lə.mɛ.jœʁ.dɑ̃tʁ.nu",
        "le · mè · ieur · dantr · nou",
    ),
    (
        "liste ne contient que moi",
        "list.nə.kɔ̃.tjɛ̃.kə.mwa",
        "list · ne · kon · tien · ke · moi",
    ),
    (
        "les enfants sont arrivés",
        "le.zɑ̃.fɑ̃.sɔ̃.ta.ʁi.ve",
        "lé · zan · fan · son · ta · ri · vé",
    ),
    (
        "je suis en retard, désolé !",
        "ʒə.sɥi.zɑ̃.ʁə.taʁ.de.zo.le",
        "je · sui · zan · re · tar · dé · zo · lé",
    ),
    (
        "on va au cinéma ce soir",
        "ɔ̃.va.o.si.ne.ma.sə.swaʁ",
        "on · va · o · si · né · ma · se · soir",
    ),
    ("c'est vraiment génial", "sɛ.vʁɛ.mɑ̃.ʒe.njal", "sè · vrè · man · jé · nial"),
    (
        "cuisine, lui et huit nuages",
        "kɥi.zin.lɥi.e.ɥi.ny.aʒ",
        "kui · zin · lui · é · ui · nu · aj",
    ),
    ("un oiseau", "œ̃.nwa.zo", "un · noi · zo"),
    ("the game", "zə.ɡem", "ze · guém"),
    ("parking", "pɑ.kiŋ", "pa · king"),
]


def joined_units(sentence: str) -> str:
    return ".".join("".join(unit) for unit in analyze(sentence).units)


def catalogue_entry(word: str, *pronunciations: str) -> CatalogueEntry:
    return CatalogueEntry(
        word, Path(f"{word}.png"), [tuple(unit.split()) for unit in pronunciations]
    )


def single_unit_catalogue() -> list[CatalogueEntry]:
    return [entry for entry in _repository_catalogue() if len(entry.units) == 1]


def drawn_analyses(sentence, catalogue=None, seeds=range(100)):
    return [analyze(sentence, catalogue, rng=random.Random(seed)) for seed in seeds]


def drawn_plans(sentence, catalogue=None, seeds=range(100)):
    return collections.Counter(
        tuple(analysis.plan) for analysis in drawn_analyses(sentence, catalogue, seeds)
    )


def texts(plan):
    return [
        segment.text if isinstance(segment, TextSegment) else None for segment in plan
    ]


def no_approximations(units, start):
    return []


@pytest.fixture
def exact_only(monkeypatch):
    monkeypatch.setattr(rebus.engine, "_approximations", no_approximations)


def exact_analysis(monkeypatch, sentence, catalogue=None):
    with monkeypatch.context() as patch:
        patch.setattr(rebus.engine, "_approximations", no_approximations)
        return analyze(sentence, catalogue=catalogue)


@pytest.mark.parametrize(("sentence", "units", "text"), EXAMPLES)
def test_example_sentence_gives_expected_units(sentence, units, text):
    assert joined_units(sentence) == units


@pytest.mark.parametrize(("sentence", "units", "text"), EXAMPLES)
def test_example_sentence_gives_one_text_segment_per_unit(sentence, units, text):
    for analysis in drawn_analyses(sentence, catalogue=[], seeds=range(10)):
        assert len(analysis.plan) == len(analysis.units)
        assert analysis.plan == [TextSegment(piece) for piece in text.split(" · ")]
        assert analysis.words == [None] * len(analysis.units)
        assert analysis.coverage == [(i,) for i in range(len(analysis.units))]
        assert analysis.approximations == [0] * len(analysis.units)


@pytest.mark.usefixtures("exact_only")
@pytest.mark.parametrize(("sentence", "units", "text"), EXAMPLES)
def test_example_sentence_without_double_gives_one_segment_per_unit(
    sentence, units, text
):
    catalogue = single_unit_catalogue()
    entries = {
        (ImageSegment(entry.image), entry.word, _neutral(entry.units[0]))
        for entry in catalogue
    }
    sounds = {sound for _, _, sound in entries}

    analysis = analyze(sentence, catalogue=catalogue)

    assert analysis.coverage == [(i,) for i in range(len(analysis.units))]
    for segment, word, unit, piece in zip(
        analysis.plan, analysis.words, analysis.units, text.split(" · "), strict=True
    ):
        if _neutral(unit) in sounds:
            assert (segment, word, _neutral(unit)) in entries
        else:
            assert (segment, word) == (TextSegment(piece), None)


def test_unit_with_catalogue_sound_becomes_its_image():
    for analysis in drawn_analyses("chat lu"):
        assert analysis.plan == [ImageSegment(IMAGES / "chat.png"), TextSegment("lu")]
        assert analysis.words == ["chat", None]
        assert analysis.coverage == [(0,), (1,)]


def test_units_with_neutralised_vowels_become_catalogue_images():
    analysis = analyze("je suis pas")

    assert analysis.plan == [
        ImageSegment(IMAGES / "jeu.png"),
        ImageSegment(IMAGES / "suie.png"),
        ImageSegment(IMAGES / "pas.png"),
    ]
    assert analysis.words == ["jeu", "suie", "pas"]


@pytest.mark.parametrize(
    ("pronunciation", "sentence", "unit"),
    [
        ("l ɛ", "les", ("l", "e")),
        ("s ɔ", "sot", ("s", "o")),
        ("p ɑ", "pas", ("p", "a")),
        ("œ̃", "hein", ("ɛ̃",)),
        ("ʒ ø", "je", ("ʒ", "ə")),
        ("ʒ œ", "je", ("ʒ", "ə")),
    ],
)
def test_neutralised_oppositions_match(pronunciation, sentence, unit):
    entry = catalogue_entry("mot", pronunciation)

    analysis = analyze(sentence, catalogue=[entry])

    assert analysis.units == [unit]
    assert analysis.plan == [ImageSegment(entry.image)]
    assert analysis.words == ["mot"]


def test_unit_matches_only_a_whole_sound_without_other_equivalence():
    catalogue = [
        catalogue_entry("si", "s i"),
        catalogue_entry("sel", "s ɛ l"),
        catalogue_entry("ba", "b a"),
    ]

    analysis = analyze("c'est pas", catalogue=catalogue)

    assert analysis.units == [("s", "ɛ"), ("p", "a")]
    assert analysis.plan == [TextSegment("sè"), TextSegment("pa")]
    assert analysis.words == [None, None]


def test_each_catalogue_entry_of_a_shared_sound_is_drawn():
    assert analyze("vert").units == [("v", "ɛ", "ʁ")]

    plans = drawn_plans("vert")

    assert set(plans) == {
        (ImageSegment(IMAGES / "ver.png"),),
        (ImageSegment(IMAGES / "verre.png"),),
    }


def test_entry_of_two_units_covers_both_units():
    # Not "cadeau": [K] · [do] ties with it.
    analysis = analyze("gâteau")

    assert analysis.plan == [ImageSegment(IMAGES / "gateau.png")]
    assert analysis.words == ["gâteau"]
    assert analysis.coverage == [(0, 1)]


@pytest.mark.parametrize(
    ("sentence", "single_words"),
    [("chapeau", ["chat", "pot"]), ("poisson", ["pois", "son"])],
)
def test_double_image_and_two_single_images_are_both_drawn(sentence, single_words):
    expected = {
        (ImageSegment(IMAGES / f"{sentence}.png"),): ([sentence], [(0, 1)]),
        tuple(ImageSegment(IMAGES / f"{word}.png") for word in single_words): (
            single_words,
            [(0,), (1,)],
        ),
    }

    analyses = drawn_analyses(sentence)

    assert {tuple(analysis.plan) for analysis in analyses} == set(expected)
    for analysis in analyses:
        assert (analysis.words, analysis.coverage) == expected[tuple(analysis.plan)]
        assert analysis.approximations == [0] * len(analysis.plan)


def test_overlapping_doubles_minimise_units_in_text():
    je_suis = catalogue_entry("jesuis", "ʒ ə", "s ɥ i")
    suis_pas = catalogue_entry("suispas", "s ɥ i", "p a")
    je = catalogue_entry("je", "ʒ ə")

    analysis = analyze("je suis pas", catalogue=[je_suis, suis_pas, je])

    assert analysis.plan == [ImageSegment(je.image), ImageSegment(suis_pas.image)]
    assert analysis.words == ["je", "suispas"]
    assert analysis.coverage == [(0,), (1, 2)]


def test_tied_doubles_at_different_places_are_both_drawn():
    je_suis = catalogue_entry("jesuis", "ʒ ə", "s ɥ i")
    suis_pas = catalogue_entry("suispas", "s ɥ i", "p a")
    je = catalogue_entry("je", "ʒ ə")
    pas = catalogue_entry("pas", "p a")

    plans = drawn_plans("je suis pas", [suis_pas, je_suis, je, pas])

    assert set(plans) == {
        (ImageSegment(je_suis.image), ImageSegment(pas.image)),
        (ImageSegment(je.image), ImageSegment(suis_pas.image)),
    }


def test_each_catalogue_entry_of_a_shared_double_sound_is_drawn():
    catalogue = [catalogue_entry(word, "ʃ a", "p o") for word in ("chapeau", "chapo")]

    plans = drawn_plans("chapeau", catalogue)

    assert set(plans) == {(ImageSegment(entry.image),) for entry in catalogue}


def test_only_best_plans_are_drawn():
    chaport = catalogue_entry("chaport", "ʃ a", "p ɔ ʁ")
    chat = catalogue_entry("chat", "ʃ a")
    port = catalogue_entry("port", "p ɔ ʁ")
    pot = catalogue_entry("pot", "p o")
    assert analyze("chat port", catalogue=[chat, pot]).approximations == [0, 1]

    plans = drawn_plans("chat port", [chat, port, pot, chaport])

    assert set(plans) == {
        (ImageSegment(chaport.image),),
        (ImageSegment(chat.image), ImageSegment(port.image)),
    }


def test_best_plans_are_drawn_with_the_same_probability():
    chats = [catalogue_entry(word, "ʃ a") for word in ("chat1", "chat2")]
    pots = [catalogue_entry(word, "p o") for word in ("pot1", "pot2")]

    plans = drawn_plans("chapeau", chats + pots, seeds=range(2000))

    assert set(plans) == {
        (ImageSegment(chat.image), ImageSegment(pot.image))
        for chat, pot in itertools.product(chats, pots)
    }
    assert all(400 <= count <= 600 for count in plans.values()), plans


def test_plans_with_fewer_variants_after_their_first_segment_are_not_favoured():
    chapeau = catalogue_entry("chapeau", "ʃ a", "p o")
    chat = catalogue_entry("chat", "ʃ a")
    pots = [catalogue_entry(word, "p o") for word in ("pot1", "pot2")]

    plans = drawn_plans("chapeau", [chapeau, chat, *pots], seeds=range(1500))

    assert set(plans) == {
        (ImageSegment(chapeau.image),),
        *((ImageSegment(chat.image), ImageSegment(pot.image)) for pot in pots),
    }
    assert all(400 <= count <= 600 for count in plans.values()), plans


def test_generators_with_the_same_seed_give_the_same_analysis():
    sentence = "le poisson porte un chapeau vert"
    assert len(drawn_plans(sentence, seeds=range(10))) > 1

    for seed in range(10):
        assert analyze(sentence, rng=random.Random(seed)) == analyze(
            sentence, rng=random.Random(seed)
        )


@pytest.mark.parametrize("pronunciations", [("ʃ a", "p ɔ"), ("ʃ ɑ", "p o")])
def test_double_matches_after_neutralising_each_unit(pronunciations):
    entry = catalogue_entry("chapeau", *pronunciations)

    analysis = analyze("chapeau", catalogue=[entry])

    assert analysis.units == [("ʃ", "a"), ("p", "o")]
    assert analysis.plan == [ImageSegment(entry.image)]
    assert analysis.coverage == [(0, 1)]


@pytest.mark.parametrize("pronunciations", [("ʃ a", "p u"), ("ʃ a p", "o")])
def test_double_with_other_units_is_not_used(pronunciations):
    entry = catalogue_entry("chapou", *pronunciations)

    analysis = analyze("chapeau", catalogue=[entry])

    assert analysis.plan == [TextSegment("cha"), TextSegment("po")]
    assert analysis.words == [None, None]


def test_double_at_the_end_keeps_previous_segments():
    sentence = "cuisine, lui et huit nuages"
    without_doubles = analyze(sentence, catalogue=single_unit_catalogue())

    analysis = analyze(sentence)

    assert analysis.plan[-1] == ImageSegment(IMAGES / "nuage.png")
    assert analysis.words[-1] == "nuage"
    assert analysis.coverage[-1] == (5, 6)
    assert texts(analysis.plan[:-1]) == texts(without_doubles.plan[:-2])
    assert analysis.coverage[:-1] == without_doubles.coverage[:-2]


def test_doubles_never_reduce_units_shown_as_images():
    singles = single_unit_catalogue()

    for sentence in read_sentences(PHRASES_PATH):
        try:
            with_doubles = analyze(sentence)
        except RebusError:
            continue
        without_doubles = analyze(sentence, catalogue=singles)
        assert covered_units(with_doubles) >= covered_units(without_doubles), sentence


def test_drawn_plans_of_a_sentence_show_as_many_units_as_images():
    for sentence in read_sentences(PHRASES_PATH):
        try:
            analyses = drawn_analyses(sentence, seeds=range(20))
        except RebusError:
            continue
        assert len({covered_units(analysis) for analysis in analyses}) == 1, sentence


@pytest.mark.parametrize(
    ("sentence", "index", "unit", "image"),
    [
        ("liste ne contient que moi", 0, "list", "lit.png"),
        ("le meilleur d'entre nous", 3, "dɑ̃tʁ", "dent.png"),
    ],
)
def test_heavy_unit_becomes_image_of_its_sound_without_coda(
    monkeypatch, sentence, index, unit, image
):
    exact = exact_analysis(monkeypatch, sentence)

    analysis = analyze(sentence)

    assert "".join(analysis.units[index]) == unit
    position = analysis.coverage.index((index,))
    assert analysis.plan[position] == ImageSegment(IMAGES / image)
    assert analysis.approximations == [
        int(i == position) for i in range(len(analysis.plan))
    ]
    assert analysis.coverage == exact.coverage
    assert texts(analysis.plan[:position] + analysis.plan[position + 1 :]) == texts(
        exact.plan[:position] + exact.plan[position + 1 :]
    )


def test_exact_image_wins_over_approximated_image():
    analyses = drawn_analyses("le terminal")

    assert len({tuple(analysis.plan) for analysis in analyses}) == 1
    for analysis in analyses:
        assert analysis.units[1] == ("t", "ɛ", "ʁ")
        position = analysis.coverage.index((1,))
        assert analysis.plan[position] == ImageSegment(IMAGES / "terre.png")
        assert analysis.approximations[position] == 0


def test_fewer_approximations_win_over_fewer_segments():
    je = catalogue_entry("je", "ʒ ə")
    me = catalogue_entry("me", "m ə")
    jem = catalogue_entry("jem", "ʒ ə m")

    analysis = analyze("je me dis", catalogue=[jem, je, me])

    assert analysis.units == [("ʒ", "ə"), ("m", "ə"), ("d", "i")]
    assert analysis.plan == [
        ImageSegment(je.image),
        ImageSegment(me.image),
        TextSegment("di"),
    ]
    assert analysis.coverage == [(0,), (1,), (2,)]
    assert analysis.approximations == [0, 0, 0]


def test_less_text_wins_over_fewer_approximations():
    li = catalogue_entry("li", "l i")

    analysis = analyze("liste", catalogue=[li])

    assert analysis.units == [("l", "i", "s", "t")]
    assert analysis.plan == [ImageSegment(li.image)]
    assert analysis.coverage == [(0,)]
    assert analysis.approximations == [1]


def test_elided_schwa_merges_its_consonants_into_previous_unit():
    jem = catalogue_entry("jem", "ʒ ə m")

    analysis = analyze("je me dis", catalogue=[jem])

    assert analysis.units == [("ʒ", "ə"), ("m", "ə"), ("d", "i")]
    assert analysis.plan == [ImageSegment(jem.image), TextSegment("di")]
    assert analysis.coverage == [(0, 1), (2,)]
    assert analysis.approximations == [1, 0]


def test_merged_unit_does_not_also_lose_its_coda():
    jeu = catalogue_entry("jeu", "ʒ ø")

    analysis = analyze("je me dis", catalogue=[jeu])

    assert analysis.units == [("ʒ", "ə"), ("m", "ə"), ("d", "i")]
    assert analysis.plan == [
        ImageSegment(jeu.image),
        TextSegment("me"),
        TextSegment("di"),
    ]
    assert analysis.coverage == [(0,), (1,), (2,)]
    assert analysis.approximations == [0, 0, 0]


def test_only_schwa_is_elided():
    unp = catalogue_entry("unp", "œ̃ p")

    analysis = analyze("un peu", catalogue=[unp])

    assert analysis.units == [("œ̃",), ("p", "ø")]
    assert analysis.plan == [TextSegment("un"), TextSegment("peu")]
    assert analysis.approximations == [0, 0]


def test_double_covers_an_approximated_unit():
    chapeau = catalogue_entry("chapeau", "ʃ a", "p o")

    analysis = analyze("chat port", catalogue=[chapeau])

    assert analysis.units == [("ʃ", "a"), ("p", "ɔ", "ʁ")]
    assert analysis.plan == [ImageSegment(chapeau.image)]
    assert analysis.coverage == [(0, 1)]
    assert analysis.approximations == [1]
    assert analysis.kinds == [(IGNORED_CODA,)]


def test_ignored_coda_is_recorded_with_the_word_sound():
    li = catalogue_entry("li", "l i")

    analysis = analyze("liste", catalogue=[li])

    assert analysis.kinds == [(IGNORED_CODA,)]
    assert analysis.word_units == [[("l", "i")]]


def test_elided_schwa_is_recorded_with_the_word_sound():
    jem = catalogue_entry("jem", "ʒ ə m")

    analysis = analyze("je me dis", catalogue=[jem])

    assert analysis.kinds == [(ELIDED_SCHWA,), ()]
    assert analysis.word_units == [[("ʒ", "ə", "m")], None]


def test_exact_image_has_no_approximation_kind():
    li = catalogue_entry("li", "l i")

    analysis = analyze("lit", catalogue=[li])

    assert analysis.plan == [ImageSegment(li.image)]
    assert analysis.kinds == [()]


def test_without_approximation_an_approximate_image_is_left_as_text():
    li = catalogue_entry("li", "l i")

    analysis = analyze("liste", catalogue=[li], approximate=False)

    assert analysis.plan == [TextSegment("list")]
    assert analysis.words == [None]
    assert analysis.kinds == [()]
    assert analysis.approximations == [0]


# Plans drawn for seeds 0 to 19 by commit bf5c569, before approximation kinds
# were recorded.
CHAPORT_PLANS = """
    chaport chat+port chat+port chat+port chat+port chaport chat+port chaport
    chat+port chaport chat+port chaport chaport chaport chat+port chat+port
    chaport chaport chat+port chat+port
"""
CHAT_POT_PLANS = """
    chat2+pot2 chat1+pot1 chat1+pot1 chat1+pot1 chat1+pot2 chat2+pot2
    chat1+pot2 chat2+pot1 chat1+pot2 chat2+pot2 chat1+pot2 chat2+pot2
    chat2+pot2 chat2+pot2 chat1+pot1 chat1+pot1 chat2+pot2 chat2+pot2
    chat1+pot1 chat1+pot1
"""
CHAT_POT_ENTRIES = [
    ("chat1", "ʃ a"),
    ("chat2", "ʃ a"),
    ("pot1", "p o"),
    ("pot2", "p o"),
]
REFERENCE_PLANS = [
    (
        "chat port",
        [
            ("chat", "ʃ a"),
            ("port", "p ɔ ʁ"),
            ("pot", "p o"),
            ("chaport", "ʃ a", "p ɔ ʁ"),
        ],
        CHAPORT_PLANS,
    ),
    ("chapeau", CHAT_POT_ENTRIES, CHAT_POT_PLANS),
    # port is only approximated by pot here.
    ("chat port", CHAT_POT_ENTRIES, CHAT_POT_PLANS),
]


@pytest.mark.parametrize(("sentence", "entries", "reference"), REFERENCE_PLANS)
def test_plans_drawn_for_a_seed_are_unchanged(sentence, entries, reference):
    catalogue = [catalogue_entry(*entry) for entry in entries]

    drawn = [
        "+".join(analysis.words)
        for analysis in drawn_analyses(sentence, catalogue, seeds=range(20))
    ]

    assert drawn == reference.split()


def test_approximations_never_increase_units_in_text(monkeypatch):
    for sentence in read_sentences(PHRASES_PATH):
        try:
            analysis = analyze(sentence)
        except RebusError:
            continue
        exact = exact_analysis(monkeypatch, sentence)
        assert len(analysis.units) - covered_units(analysis) <= len(
            exact.units
        ) - covered_units(exact), sentence


def test_sentence_of_100_characters_is_analysed_in_less_than_a_second():
    catalogue = load_catalogue(CATALOGUE_PATH)
    sentence = (
        "le lapin et le poisson portent un chapeau sous la pluie"
        " puis ils vont au cinéma voir un film ce soir"
    )
    assert len(sentence) == 100

    start = time.perf_counter()
    analyze(sentence, catalogue=catalogue)

    assert time.perf_counter() - start < 1


def test_invalid_repository_catalogue_fails_with_its_message(tmp_path, monkeypatch):
    path = tmp_path / "catalogue.csv"
    path.write_text(
        "mot,image,illustration,source,prononciation\n,,,,\nchat,chat.jpg,,,\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(rebus.catalogue, "CATALOGUE_PATH", path)
    _repository_catalogue.cache_clear()
    with pytest.raises(RebusError) as catalogue_error:
        load_catalogue(path)

    with pytest.raises(RebusError) as engine_error:
        analyze("j'ai lu")

    assert str(engine_error.value) == str(catalogue_error.value)


def test_repository_catalogue_is_read_once_for_two_sentences(monkeypatch):
    calls = []
    real_load_catalogue = rebus.catalogue.load_catalogue

    def counting_load_catalogue(path):
        calls.append(path)
        return real_load_catalogue(path)

    monkeypatch.setattr(rebus.catalogue, "load_catalogue", counting_load_catalogue)
    _repository_catalogue.cache_clear()

    analyze("j'ai lu")
    analyze("je suis pas")

    assert calls == [CATALOGUE_PATH]


def test_y_followed_by_i_in_a_word_becomes_turned_h():
    phonemes = analyze("je suis").phonemes

    assert "ɥ" in phonemes
    assert ("y", "i") not in itertools.pairwise(phonemes)


def test_y_and_i_in_different_words_stay_separate():
    assert joined_units("tu y vas") == "ty.i.va"


def test_length_marks_are_removed():
    assert not any("ː" in phoneme for phoneme in analyze("pâte").phonemes)


def test_doubled_consonants_are_merged():
    assert analyze("pizza").phonemes.count("z") == 1


def test_empty_phonemes_are_ignored():
    assert "" not in analyze("youtube").phonemes


def test_unknown_phoneme_is_dropped_and_others_keep_their_order():
    assert fix_phonemes([["p", "ʔ", "a"], ["l", "y"]]) == ["p", "a", "l", "y"]


def test_emojis_are_ignored():
    assert joined_units("j'ai 😀 lu") == joined_units("j'ai lu")


def test_sentence_of_1000_characters_surrounded_by_spaces_is_accepted():
    sentence = "ta " * 333 + "a"
    assert len(sentence) == 1000

    assert analyze(f"  {sentence}  ").units


def test_sentence_of_1001_characters_is_refused():
    sentence = "ta " * 333 + "aa"
    assert len(sentence) == 1001

    with pytest.raises(RebusError, match="1000 caractères"):
        analyze(sentence)


@pytest.mark.parametrize("sentence", ["", "   ", "?!...", "😀"])
def test_sentence_without_sound_is_refused(sentence):
    with pytest.raises(RebusError, match="aucun son prononçable"):
        analyze(sentence)


@pytest.mark.parametrize("sentence", ["ca va", "Ca va", "CA VA"])
def test_word_without_cedilla_is_read_with_it_whatever_its_case(sentence):
    assert joined_units(sentence) == "sa.va"


def test_words_without_accents_are_corrected_next_to_punctuation():
    sentence = "ca, c'est l'ete !"
    assert analyze(sentence, corrections={}).units != analyze(sentence).units

    assert analyze(sentence).units == analyze("ça, c'est l'été !").units


def test_word_without_accent_and_without_sound_is_corrected():
    assert analyze("pres").units == analyze("près").units
    assert analyze("tres bien").units == analyze("très bien").units


@pytest.mark.parametrize(
    "sentence",
    ["mange", "arrive", "cadeau", "witcher", "maxi dak", "sur youtube", "the game"],
)
def test_known_words_slang_and_names_are_not_corrected(sentence):
    analysis = analyze(sentence)

    assert analysis.units == analyze(sentence, corrections={}).units
    assert analysis.corrected is None


def test_handwritten_correction_is_applied():
    assert analyze("cest pas").units == analyze("c'est pas").units


def test_handwritten_correction_wins_over_generated_one(tmp_path):
    accents = tmp_path / "accents.csv"
    accents.write_text("faute,correction\narrete,arrête\n", encoding="utf-8")
    handwritten = tmp_path / "corrections.csv"
    handwritten.write_text("faute,correction\narrete,arrêté\n", encoding="utf-8")
    corrections = load_corrections(accents, handwritten)
    assert analyze("arrêté").units != analyze("arrête").units

    analysis = analyze("arrete", corrections=corrections)

    assert analysis.units == analyze("arrêté").units


def test_length_limit_applies_to_the_typed_sentence():
    accepted = "cest " + "ta " * 331 + "aa"
    refused = "cest " + "ta " * 331 + "aaa"
    assert (len(accepted), len(refused)) == (1000, 1001)

    analysis = analyze(accepted)

    assert analysis.corrected.startswith("c'est ta ")
    assert len(analysis.corrected) == 1001
    with pytest.raises(RebusError, match="1000 caractères"):
        analyze(refused)


def test_invalid_repository_table_fails_with_its_message(tmp_path, monkeypatch):
    path = tmp_path / "corrections.csv"
    path.write_text("faute,correction\nca va,ça va\n", encoding="utf-8")
    monkeypatch.setattr(rebus.catalogue, "CORRECTIONS_PATH", path)
    _repository_corrections.cache_clear()
    with pytest.raises(RebusError) as table_error:
        load_corrections(ACCENTS_PATH, path)

    with pytest.raises(RebusError) as engine_error:
        analyze("j'ai lu")

    assert str(engine_error.value) == str(table_error.value)


def test_repository_tables_are_read_once_for_two_sentences(monkeypatch):
    calls = []
    real_load_corrections = rebus.catalogue.load_corrections

    def counting_load_corrections(accents_path, corrections_path):
        calls.append((accents_path, corrections_path))
        return real_load_corrections(accents_path, corrections_path)

    monkeypatch.setattr(rebus.catalogue, "load_corrections", counting_load_corrections)
    _repository_corrections.cache_clear()

    analyze("ca va")
    analyze("cest pas")

    assert calls == [(ACCENTS_PATH, CORRECTIONS_PATH)]
