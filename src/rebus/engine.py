import functools
import itertools
import random
import re
from dataclasses import dataclass
from typing import TYPE_CHECKING

from phonemizer.backend import EspeakBackend
from phonemizer.separator import Separator

from rebus.plan import ImageSegment, TextSegment

if TYPE_CHECKING:
    from rebus.catalogue import CatalogueEntry

MAX_LENGTH = 1000

VOWELS = frozenset(
    {"a", "ɑ", "e", "ɛ", "i", "o", "ɔ", "u", "y", "ø", "œ", "ə", "ɑ̃", "ɛ̃", "ɔ̃", "œ̃"}
)
CONSONANTS = frozenset(
    {"p", "b", "t", "d", "k", "ɡ", "f", "v", "s", "z", "ʃ", "ʒ", "m", "n", "ɲ", "ŋ"}
    | {"l", "ʁ", "j", "w", "ɥ", "tʃ", "dʒ"}
)
INVENTORY = VOWELS | CONSONANTS
SEMI_VOWELS = frozenset({"j", "w", "ɥ"})
CLUSTER_HEADS = frozenset({"p", "b", "t", "d", "k", "ɡ", "f", "v"})
CLUSTER_TAILS = frozenset({"l", "ʁ"})

# Non-French phonemes from words eSpeak reads as English, mapped to the closest
# French ones.
ENGLISH_PHONEMES: dict[str, tuple[str, ...]] = {
    "ɪ": ("i",),
    "ʊ": ("u",),
    "ʌ": ("œ",),
    "æ": ("a",),
    "ɹ": ("ʁ",),
    "r": ("ʁ",),
    "θ": ("s",),
    "ð": ("z",),
    "h": (),
    "eɪ": ("e",),
    "əʊ": ("o",),
    "oʊ": ("o",),
    "aɪ": ("a", "j"),
    "aʊ": ("a", "w"),
    "ɔɪ": ("ɔ", "j"),
    "ɜ": ("œ",),
    "ɒ": ("ɔ",),
    "ɐ": ("a",),
}

SPELLING = {
    "a": "a",
    "ɑ": "a",
    "e": "é",
    "ɛ": "è",
    "i": "i",
    "o": "o",
    "ɔ": "o",
    "u": "ou",
    "y": "u",
    "ø": "eu",
    "œ": "eu",
    "ə": "e",
    "ɑ̃": "an",
    "ɛ̃": "in",
    "ɔ̃": "on",
    "œ̃": "un",
    "p": "p",
    "b": "b",
    "t": "t",
    "d": "d",
    "k": "k",
    "ɡ": "g",
    "f": "f",
    "v": "v",
    "s": "s",
    "z": "z",
    "ʃ": "ch",
    "ʒ": "j",
    "m": "m",
    "n": "n",
    "ɲ": "gn",
    "ŋ": "ng",
    "l": "l",
    "ʁ": "r",
    "j": "i",
    "w": "ou",
    "ɥ": "u",
    "tʃ": "tch",
    "dʒ": "dj",
}
PAIR_SPELLING = {("j", "ɛ̃"): "ien", ("w", "a"): "oi"}

# Oppositions most speakers do not make, or eSpeak does not render consistently:
# a unit and a catalogue sound match once both are neutralised.
NEUTRAL = {"ɛ": "e", "ɔ": "o", "ɑ": "a", "œ̃": "ɛ̃", "ø": "ə", "œ": "ə"}

EMOJIS = re.compile(
    r"[\U0001f000-\U0001faff\U00002300-\U000023ff\U00002600-\U000027bf"
    r"\U00002b00-\U00002bff\U0000fe0f\U0000200d]"
)
WORD = re.compile(r"[^\W\d_]+")

IGNORED_CODA = "coda ignorée"
ELIDED_SCHWA = "schwa élidé"


class RebusError(Exception):
    pass


@dataclass(frozen=True)
class Analysis:
    plan: list[TextSegment | ImageSegment]
    phonemes: list[str]
    units: list[tuple[str, ...]]
    coverage: list[tuple[int, ...]]
    words: list[str | None]
    approximations: list[int]
    corrected: str | None
    kinds: list[tuple[str, ...]]
    word_units: list[list[tuple[str, ...]] | None]


def analyze(
    sentence: str,
    catalogue: list["CatalogueEntry"] | None = None,
    rng: random.Random | None = None,
    corrections: dict[str, str] | None = None,
    approximate: bool = True,
) -> Analysis:
    stripped = sentence.strip()
    if len(stripped) > MAX_LENGTH:
        raise RebusError(f"La phrase dépasse la limite de {MAX_LENGTH} caractères.")
    if corrections is None:
        corrections = _repository_corrections()
    text = _strip_emojis(stripped)
    corrected = _correct(text, corrections)
    words = _to_words(corrected) if corrected else []
    phonemes = fix_phonemes(words)
    units = syllabify(phonemes)
    if not units:
        raise RebusError("La phrase ne contient aucun son prononçable.")
    if catalogue is None:
        catalogue = _repository_catalogue()
    if rng is None:
        rng = random.Random()
    images: dict[tuple[tuple[str, ...], ...], list[CatalogueEntry]] = {}
    for entry in catalogue:
        images.setdefault(tuple(_neutral(unit) for unit in entry.units), []).append(
            entry
        )
    choices = _best_plan(units, images, rng, approximate)
    return Analysis(
        plan=[
            TextSegment(spell(units[covered[0]]))
            if entry is None
            else ImageSegment(entry.image)
            for covered, entry, _ in choices
        ],
        phonemes=phonemes,
        units=units,
        coverage=[covered for covered, _, _ in choices],
        words=[None if entry is None else entry.word for _, entry, _ in choices],
        approximations=[len(kinds) for _, _, kinds in choices],
        corrected=None if corrected == text else corrected,
        kinds=[kinds for _, _, kinds in choices],
        word_units=[None if entry is None else entry.units for _, entry, _ in choices],
    )


def fix_phonemes(words: list[list[str]]) -> list[str]:
    flat: list[str] = []
    for word in words:
        fixed_word: list[str] = []
        for phoneme in word:
            phoneme = phoneme.replace("ː", "")
            for mapped in ENGLISH_PHONEMES.get(phoneme, (phoneme,)):
                # eSpeak never outputs ɥ: "suis" comes out as s y i.
                if mapped == "i" and fixed_word and fixed_word[-1] == "y":
                    fixed_word[-1] = "ɥ"
                fixed_word.append(mapped)
        flat.extend(fixed_word)
    kept = [phoneme for phoneme in flat if phoneme in INVENTORY]
    fixed: list[str] = []
    for phoneme in kept:
        if phoneme in CONSONANTS and fixed and fixed[-1] == phoneme:
            continue
        fixed.append(phoneme)
    return fixed


def syllabify(phonemes: list[str]) -> list[tuple[str, ...]]:
    nuclei = [index for index, phoneme in enumerate(phonemes) if phoneme in VOWELS]
    if not nuclei:
        return []
    boundaries = [0]
    for previous, current in itertools.pairwise(nuclei):
        start = previous + 1
        while not _is_legal_onset(phonemes[start:current]):
            start += 1
        boundaries.append(start)
    boundaries.append(len(phonemes))
    return [tuple(phonemes[a:b]) for a, b in itertools.pairwise(boundaries)]


def spell(unit: tuple[str, ...]) -> str:
    pieces: list[str] = []
    index = 0
    while index < len(unit):
        pair = unit[index : index + 2]
        if pair in PAIR_SPELLING:
            pieces.append(PAIR_SPELLING[pair])
            index += 2
        else:
            pieces.append(SPELLING[unit[index]])
            index += 1
    return "".join(
        "gu" if piece == "g" and following.startswith(("e", "é", "è", "i")) else piece
        for piece, following in zip(pieces, [*pieces[1:], ""])
    )


def _best_plan(
    units: list[tuple[str, ...]],
    images: dict[tuple[tuple[str, ...], ...], list["CatalogueEntry"]],
    rng: random.Random,
    approximate: bool,
) -> list[tuple[tuple[int, ...], "CatalogueEntry | None", tuple[str, ...]]]:
    # pieces[start]: the sounds an image may match from units[start], as
    # (neutralised key, end, approximation kinds), the exact unit first.
    pieces = [
        [(_neutral(units[start]), start + 1, ())]
        + [
            (_neutral(unit), end, (kind,))
            for unit, end, kind in (
                _approximations(units, start) if approximate else []
            )
        ]
        for start in range(len(units))
    ]
    # costs[start]: cost of the best plans for units[start:]. Costs compare units in
    # text, then approximations, so that an exact image wins at equal text; plans of
    # equal cost are equally good, whatever their segments and images.
    # firsts[start]: the first segments of these plans, as (end, entry or None for
    # text, approximation kinds): text, or one per matching catalogue entry.
    # totals[start]: how many best plans units[start:] has, the sum of totals[end]
    # over its first segments.
    costs: list[tuple[int, int]] = [(0, 0)] * (len(units) + 1)
    firsts: list[list[tuple[int, CatalogueEntry | None, tuple[str, ...]]]] = [
        [] for _ in units
    ]
    totals = [1] * (len(units) + 1)
    for start in reversed(range(len(units))):
        text_units, approximations = costs[start + 1]
        options = [((text_units + 1, approximations), start + 1, None, ())]
        for first_key, first_end, first_kinds in pieces[start]:
            sequences = [((first_key,), first_end, first_kinds)]
            if first_end < len(units):
                sequences += [
                    ((first_key, key), end, first_kinds + kinds)
                    for key, end, kinds in pieces[first_end]
                ]
            for keys, end, kinds in sequences:
                text_units, approximations = costs[end]
                cost = (text_units, approximations + len(kinds))
                options += [(cost, end, entry, kinds) for entry in images.get(keys, [])]
        costs[start] = min(cost for cost, _, _, _ in options)
        firsts[start] = [
            (end, entry, kinds)
            for cost, end, entry, kinds in options
            if cost == costs[start]
        ]
        totals[start] = sum(totals[end] for end, _, _ in firsts[start])
    # Each best plan is drawn with the same probability: a first segment is drawn
    # in proportion to the number of best plans that follow it.
    choices: list[tuple[tuple[int, ...], CatalogueEntry | None, tuple[str, ...]]] = []
    start = 0
    while start < len(units):
        pick = rng.randrange(totals[start])
        for end, entry, kinds in firsts[start]:
            if pick < totals[end]:
                break
            pick -= totals[end]
        choices.append((tuple(range(start, end)), entry, kinds))
        start = end
    return choices


def _approximations(
    units: list[tuple[str, ...]], start: int
) -> list[tuple[tuple[str, ...], int, str]]:
    unit = units[start]
    nucleus = next(index for index, phoneme in enumerate(unit) if phoneme in VOWELS)
    approximations = []
    # Ignored coda: a heavy unit may stand for itself without the consonants after
    # its vowel.
    if nucleus + 1 < len(unit):
        approximations.append((unit[: nucleus + 1], start + 1, IGNORED_CODA))
    # Elided schwa: the consonants of a following consonants-plus-schwa unit join
    # this one. Checked before neutralising, which turns ø and œ into ə.
    if start + 1 < len(units):
        following = units[start + 1]
        if len(following) >= 2 and following[-1] == "ə":
            approximations.append((unit + following[:-1], start + 2, ELIDED_SCHWA))
    return approximations


def _is_legal_onset(cluster: list[str]) -> bool:
    core = list(cluster)
    while core and core[-1] in SEMI_VOWELS:
        core.pop()
    return len(core) <= 1 or (
        len(core) == 2 and core[0] in CLUSTER_HEADS and core[1] in CLUSTER_TAILS
    )


def _neutral(unit: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(NEUTRAL.get(phoneme, phoneme) for phoneme in unit)


@functools.cache
def _backend() -> EspeakBackend:
    return EspeakBackend("fr-fr", language_switch="remove-flags")


@functools.cache
def _repository_catalogue() -> list["CatalogueEntry"]:
    # Imported here because rebus.catalogue imports this module.
    from rebus import catalogue

    return catalogue.load_catalogue(catalogue.CATALOGUE_PATH)


@functools.cache
def _repository_corrections() -> dict[str, str]:
    # Imported here because rebus.catalogue imports this module.
    from rebus import catalogue

    return catalogue.load_corrections(
        catalogue.ACCENTS_PATH, catalogue.CORRECTIONS_PATH
    )


def _strip_emojis(text: str) -> str:
    return " ".join(EMOJIS.sub(" ", text).split())


def _correct(text: str, corrections: dict[str, str]) -> str:
    return WORD.sub(
        lambda word: corrections.get(word.group().lower(), word.group()), text
    )


def _to_words(text: str) -> list[list[str]]:
    (transcription,) = _backend().phonemize(
        [text], separator=Separator(phone=".", word="|"), strip=True
    )
    return [
        [phoneme.strip() for phoneme in word.split(".")]
        for word in transcription.split("|")
    ]
