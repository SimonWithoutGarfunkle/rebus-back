import codecs
import csv

import pytest

from rebus.catalogue import (
    ACCENTS_PATH,
    CATALOGUE_PATH,
    CORRECTIONS_PATH,
    load_catalogue,
    load_corrections,
)
from rebus.engine import RebusError, analyze

HEADER = "mot,image,illustration,source,prononciation"
IMAGES = ["chat.png", "chat.jpg", "rat.webp", "elephant.png"]
TABLE_HEADER = "faute,correction"


def write_catalogue(directory, rows, header=HEADER, encoding="utf-8"):
    images = directory / "images"
    images.mkdir(exist_ok=True)
    for name in IMAGES:
        (images / name).touch()
    path = directory / "catalogue.csv"
    path.write_text(
        "".join(f"{line}\r\n" for line in [header, *rows]),
        encoding=encoding,
        newline="",
    )
    return path


def joined(units):
    return ".".join("".join(unit) for unit in units)


def error_lines(path):
    with pytest.raises(RebusError) as error:
        load_catalogue(path)
    return str(error.value).split("\n")


def repository_words():
    with CATALOGUE_PATH.open(encoding="utf-8", newline="") as file:
        return [row[0] for row in csv.reader(file)][1:]


def test_repository_catalogue_loads_all_entries_in_file_order():
    words = repository_words()

    entries = load_catalogue(CATALOGUE_PATH)

    assert [entry.word for entry in entries] == words
    for entry in entries:
        assert 1 <= len(entry.units) <= 2, entry.word
        assert entry.image.is_file(), entry.word
    by_word = {entry.word: entry for entry in entries}
    assert joined(by_word["chat"].units) == "ʃa"
    assert joined(by_word["lapin"].units) == "la.pɛ̃"


def test_entries_keep_file_order_with_repeated_words(tmp_path):
    path = write_catalogue(
        tmp_path,
        [
            "chat,images/chat.png,,,",
            "rat,images/rat.webp,,,",
            "chat,images/chat.png,,,",
        ],
    )

    entries = load_catalogue(path)

    assert [entry.word for entry in entries] == ["chat", "rat", "chat"]
    assert entries[1].image == tmp_path / "images" / "rat.webp"
    assert joined(entries[1].units) == "ʁa"


def test_pronunciation_replaces_espeak_units(tmp_path):
    path = write_catalogue(tmp_path, ["chat,images/chat.png,,,ʃ ɔ"])

    (entry,) = load_catalogue(path)

    assert entry.units == [("ʃ", "ɔ")]
    assert analyze("chat").units != entry.units


def test_pronunciation_accepts_ipa_g(tmp_path):
    path = write_catalogue(tmp_path, ["chat,images/chat.png,,,ɡ a"])

    (entry,) = load_catalogue(path)

    assert entry.units == [("ɡ", "a")]


@pytest.mark.parametrize(("pronunciation", "unknown"), [("g a", "g"), ("ʃa", "ʃa")])
def test_unknown_phoneme_is_refused(tmp_path, pronunciation, unknown):
    path = write_catalogue(tmp_path, [f"chat,images/chat.png,,,{pronunciation}"])

    assert error_lines(path) == [
        "Catalogue invalide (1 erreur) :",
        f"ligne 2, « chat » : phonème inconnu dans la prononciation : {unknown}",
    ]


@pytest.mark.parametrize(
    ("row", "error"),
    [
        (
            "éléphant,images/elephant.png,,,",
            "ligne 2, « éléphant » : 3 unités sonores (e.le.fɑ̃), au plus 2",
        ),
        ("chat,images/chat.png,,,ʃ", "ligne 2, « chat » : aucun son prononçable"),
    ],
)
def test_entry_without_one_or_two_units_is_refused(tmp_path, row, error):
    path = write_catalogue(tmp_path, [row])

    assert error_lines(path) == ["Catalogue invalide (1 erreur) :", error]


def test_missing_image_is_refused(tmp_path):
    path = write_catalogue(
        tmp_path, ["chat,images/chat.png,,,", "rat,images/rat.png,,,"]
    )

    assert error_lines(path) == [
        "Catalogue invalide (1 erreur) :",
        "ligne 3, « rat » : image introuvable : images/rat.png",
    ]


@pytest.mark.parametrize(
    ("row", "error"),
    [
        (",images/chat.png,,,", "ligne 2, «  » : mot vide"),
        ("chat,,,,", "ligne 2, « chat » : image vide"),
        (
            "chat,images/chat.jpg,,,",
            (
                "ligne 2, « chat » : format d'image non accepté, PNG ou WebP attendu :"
                " images/chat.jpg"
            ),
        ),
    ],
)
def test_empty_word_empty_image_or_jpeg_is_refused(tmp_path, row, error):
    path = write_catalogue(tmp_path, [row])

    assert error_lines(path) == ["Catalogue invalide (1 erreur) :", error]


def test_uppercase_image_extension_is_accepted(tmp_path):
    path = write_catalogue(tmp_path, ["chat,images/chat.PNG,,,"])
    (tmp_path / "images" / "chat.PNG").touch()

    (entry,) = load_catalogue(path)

    assert entry.word == "chat"


def test_header_without_image_column_is_refused(tmp_path):
    path = write_catalogue(
        tmp_path,
        ["chat,illustration,source,"],
        header="mot,illustration,source,prononciation",
    )

    assert error_lines(path) == [
        "Catalogue invalide (1 erreur) :",
        "ligne 1 : colonne « image » manquante",
    ]


def test_empty_file_misses_every_column(tmp_path):
    path = tmp_path / "catalogue.csv"
    path.write_bytes(b"")

    assert error_lines(path) == [
        "Catalogue invalide (5 erreurs) :",
        "ligne 1 : colonne « mot » manquante",
        "ligne 1 : colonne « image » manquante",
        "ligne 1 : colonne « illustration » manquante",
        "ligne 1 : colonne « source » manquante",
        "ligne 1 : colonne « prononciation » manquante",
    ]


def test_row_with_extra_field_is_refused(tmp_path):
    path = write_catalogue(
        tmp_path, ["chat,images/chat.png,,,", "chat,images/chat.png,,,ʃ a,en trop"]
    )

    assert error_lines(path) == [
        "Catalogue invalide (1 erreur) :",
        "ligne 3, « chat » : 6 champs au lieu de 5",
    ]


def test_missing_trailing_fields_count_as_empty(tmp_path):
    path = write_catalogue(tmp_path, ["chat,images/chat.png"])

    (entry,) = load_catalogue(path)

    assert joined(entry.units) == "ʃa"


def test_all_errors_are_reported_together(tmp_path):
    path = write_catalogue(
        tmp_path,
        [
            ",images/chat.png,,,",
            "chat,images/chat.png,,,",
            "rat,images/rat.png,,,",
            "chat,images/chat.png,,,g a",
        ],
    )

    assert error_lines(path) == [
        "Catalogue invalide (3 erreurs) :",
        "ligne 2, «  » : mot vide",
        "ligne 4, « rat » : image introuvable : images/rat.png",
        "ligne 5, « chat » : phonème inconnu dans la prononciation : g",
    ]


def test_byte_order_mark_is_accepted(tmp_path):
    rows = ["chat,images/chat.png,,,", "rat,images/rat.webp,,,ʁ a"]
    without_bom = load_catalogue(write_catalogue(tmp_path, rows))

    path = write_catalogue(tmp_path, rows, encoding="utf-8-sig")
    with_bom = load_catalogue(path)

    assert path.read_bytes().startswith(codecs.BOM_UTF8)
    assert with_bom == without_bom


def test_catalogue_saved_in_cp1252_is_refused(tmp_path):
    path = write_catalogue(tmp_path, ["zèbre,images/chat.png,,,"], encoding="cp1252")

    with pytest.raises(RebusError) as error:
        load_catalogue(path)

    assert str(error.value) == f"Le catalogue n'est pas en UTF-8 : {path}"


def test_missing_catalogue_is_refused(tmp_path):
    path = tmp_path / "catalogue.csv"

    with pytest.raises(RebusError, match="introuvable") as error:
        load_catalogue(path)

    assert str(path) in str(error.value)


def test_unreadable_catalogue_is_refused(tmp_path):
    with pytest.raises(RebusError, match="illisible"):
        load_catalogue(tmp_path)


def test_repository_catalogue_is_found_from_another_working_directory(
    tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)

    assert len(load_catalogue(CATALOGUE_PATH)) == len(repository_words())


def write_table(directory, name, rows, header=TABLE_HEADER):
    path = directory / name
    path.write_text(
        "".join(f"{line}\r\n" for line in [header, *rows]),
        encoding="utf-8",
        newline="",
    )
    return path


def table_error_lines(accents, corrections):
    with pytest.raises(RebusError) as error:
        load_corrections(accents, corrections)
    return str(error.value).split("\n")


def test_repository_tables_load():
    corrections = load_corrections(ACCENTS_PATH, CORRECTIONS_PATH)

    assert corrections["cest"] == "c'est"
    assert corrections["the"] == "the"
    assert corrections["ca"] == "ça"


def test_tables_are_merged_with_lowercase_mistakes(tmp_path):
    accents = write_table(tmp_path, "accents.csv", ["ca,ça", "Tres,très"])
    corrections = write_table(tmp_path, "corrections.csv", [" cest , c'est "])

    assert load_corrections(accents, corrections) == {
        "ca": "ça",
        "tres": "très",
        "cest": "c'est",
    }


@pytest.mark.parametrize(
    ("rows", "header", "error"),
    [
        (
            ["cest"],
            "faute",
            "corrections.csv, ligne 1 : colonne « correction » manquante",
        ),
        ([",c'est"], TABLE_HEADER, "corrections.csv, ligne 2, «  » : faute vide"),
        (
            ["cest,"],
            TABLE_HEADER,
            "corrections.csv, ligne 2, « cest » : correction vide",
        ),
        (
            ["cest"],
            TABLE_HEADER,
            "corrections.csv, ligne 2, « cest » : correction vide",
        ),
        (
            ["c'est,c'est"],
            TABLE_HEADER,
            "corrections.csv, ligne 2, « c'est » : faute avec autre chose que des lettres",
        ),
        (
            ["ca va,ça va"],
            TABLE_HEADER,
            "corrections.csv, ligne 2, « ca va » : faute avec autre chose que des lettres",
        ),
        (
            ["ca,ça", "CA,ça"],
            TABLE_HEADER,
            "corrections.csv, ligne 3, « CA » : faute déjà présente en ligne 2",
        ),
    ],
)
def test_invalid_table_is_refused_with_file_and_line(tmp_path, rows, header, error):
    accents = write_table(tmp_path, "accents.csv", ["ca,ça"])
    corrections = write_table(tmp_path, "corrections.csv", rows, header=header)

    assert table_error_lines(accents, corrections) == [
        "Table invalide (1 erreur) :",
        error,
    ]


def test_all_errors_of_a_table_are_reported_together(tmp_path):
    accents = write_table(
        tmp_path, "accents.csv", ["ca,ça", ",été", "tres,", "ca,çà", "a3,à"]
    )
    corrections = write_table(tmp_path, "corrections.csv", ["cest,c'est"])

    assert table_error_lines(accents, corrections) == [
        "Table invalide (4 erreurs) :",
        "accents.csv, ligne 3, «  » : faute vide",
        "accents.csv, ligne 4, « tres » : correction vide",
        "accents.csv, ligne 5, « ca » : faute déjà présente en ligne 2",
        "accents.csv, ligne 6, « a3 » : faute avec autre chose que des lettres",
    ]


def test_same_mistake_in_both_tables_is_accepted(tmp_path):
    accents = write_table(tmp_path, "accents.csv", ["arrete,arrête"])
    corrections = write_table(tmp_path, "corrections.csv", ["arrete,arrêté"])

    assert load_corrections(accents, corrections) == {"arrete": "arrêté"}


@pytest.mark.parametrize("missing", ["accents.csv", "corrections.csv"])
def test_missing_table_is_refused_with_its_path(tmp_path, missing):
    paths = {
        name: write_table(tmp_path, name, ["ca,ça"])
        for name in ("accents.csv", "corrections.csv")
    }
    paths[missing].unlink()

    with pytest.raises(RebusError, match="introuvable") as error:
        load_corrections(paths["accents.csv"], paths["corrections.csv"])

    assert str(paths[missing]) in str(error.value)


def test_table_saved_in_cp1252_is_refused(tmp_path):
    accents = write_table(tmp_path, "accents.csv", ["ca,ça"])
    corrections = tmp_path / "corrections.csv"
    corrections.write_text("faute,correction\ntres,très\n", encoding="cp1252")

    with pytest.raises(RebusError) as error:
        load_corrections(accents, corrections)

    assert str(error.value) == f"La table n'est pas en UTF-8 : {corrections}"
