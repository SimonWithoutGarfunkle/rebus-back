import csv
import subprocess
import sys

import pytest
import uvicorn

import rebus
from rebus import main
from rebus.catalogue import load_catalogue
from rebus.engine import RebusError, _repository_catalogue, analyze

LEXIQUE_HEADER = "ortho\tphon\tlemme\tfreqfilms2\tfreqlivres\tnblettres"


def write_lexique(directory, rows, header=LEXIQUE_HEADER):
    path = directory / "Lexique383.tsv"
    path.write_text("".join(f"{line}\n" for line in [header, *rows]), encoding="utf-8")
    return path


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.reader(file))


def test_explain_prints_phonemes_units_and_plan(capsys):
    main(["explain", "chat lu"])

    assert capsys.readouterr().out == (
        "Phonèmes : ʃ a l y\nUnités : ʃa.ly\nPlan : [chat] · lu\n"
    )


def test_explain_shows_double_image_as_one_word(capsys):
    # No image for "ga" nor "to": a word whose halves are also illustrated
    # ("cadeau" → [K] · [do]) would tie with the double image.
    main(["explain", "gâteau"])

    assert capsys.readouterr().out == (
        "Phonèmes : ɡ a t o\nUnités : ɡa.to\nPlan : [gâteau]\n"
    )


def test_explain_marks_approximated_image(capsys):
    main(["explain", "liste ne contient que moi"])

    lines = capsys.readouterr().out.splitlines()
    assert "Plan : [≈lit] · [nœud] · [conque] · tien · [queue] · [moi]" in lines


def test_explain_reports_invalid_catalogue_on_stderr(tmp_path, monkeypatch, capsys):
    path = tmp_path / "catalogue.csv"
    path.write_text(
        "mot,image,illustration,source,prononciation\n,,,,\nchat,chat.jpg,,,\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(rebus.catalogue, "CATALOGUE_PATH", path)
    _repository_catalogue.cache_clear()
    with pytest.raises(RebusError) as catalogue_error:
        load_catalogue(path)

    with pytest.raises(SystemExit) as exit_info:
        main(["explain", "j'ai lu"])

    assert exit_info.value.code == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == f"{catalogue_error.value}\n"
    assert "Traceback" not in captured.err


@pytest.mark.parametrize("sentence", ["a" * 1001, "?!..."])
def test_explain_reports_engine_error_on_stderr(capsys, sentence):
    with pytest.raises(RebusError) as engine_error:
        analyze(sentence)

    with pytest.raises(SystemExit) as exit_info:
        main(["explain", sentence])

    assert exit_info.value.code == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == f"{engine_error.value}\n"


def test_explain_prints_corrected_sentence_first(capsys):
    main(["explain", "ca va"])

    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "Phrase lue : ça va"
    assert lines[2] == "Unités : sa.va"


@pytest.mark.parametrize("sentence", ["c'est pas", "j'ai 😀 lu"])
def test_explain_does_not_print_unchanged_sentence(capsys, sentence):
    main(["explain", sentence])

    lines = capsys.readouterr().out.splitlines()
    assert lines[0].startswith("Phonèmes : ")
    assert not any(line.startswith("Phrase lue") for line in lines)


def test_explain_writes_utf8_when_stdout_is_a_pipe():
    result = subprocess.run(
        [sys.executable, "-c", "from rebus import main; main()", "explain", "j'ai lu"],
        capture_output=True,
        check=False,
    )

    assert result.returncode == 0
    assert "ʒe.ly" in result.stdout.decode("utf-8")


def test_catalogue_prints_entry_count(capsys):
    main(["catalogue"])

    count = len(load_catalogue(rebus.CATALOGUE_PATH))
    assert capsys.readouterr().out == f"{count} entrées\n"


def test_catalogue_reports_errors_on_stderr(tmp_path, monkeypatch, capsys):
    path = tmp_path / "catalogue.csv"
    path.write_text(
        "mot,image,illustration,source,prononciation\n,,,,\nchat,chat.jpg,,,\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(rebus, "CATALOGUE_PATH", path)
    with pytest.raises(RebusError) as catalogue_error:
        load_catalogue(path)

    with pytest.raises(SystemExit) as exit_info:
        main(["catalogue"])

    assert exit_info.value.code == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == f"{catalogue_error.value}\n"
    assert "erreurs" in captured.err
    assert "Traceback" not in captured.err


def test_accents_writes_accented_forms_missing_without_accents(
    tmp_path, monkeypatch, capsys
):
    lexique = write_lexique(
        tmp_path,
        [
            "ça\tsa\tça\t5000.12\t1200.5\t2",
            "çà\tsa\tçà\t1.2\t3.4\t2",
            "mange\tmɑ̃ʒ\tmanger\t80.1\t40.3\t5",
            "mangé\tmɑ̃ʒe\tmanger\t60.2\t70.4\t5",
            "aide-mémoire\tɛdmemwaʁ\taide-mémoire\t2.5\t3.5\t12",
            "frôlé\tfʁole\tfrôler\t0.4\t0.5\t5",
        ],
    )
    accents = tmp_path / "accents.csv"
    monkeypatch.setattr(rebus, "ACCENTS_PATH", accents)

    main(["accents", str(lexique)])

    assert read_rows(accents) == [["faute", "correction"], ["ca", "ça"]]
    assert capsys.readouterr().out == f"1 entrées : {accents}\n"


def test_accents_adds_up_frequencies_of_a_form(tmp_path, monkeypatch):
    lexique = write_lexique(
        tmp_path,
        [
            "ça\tsa\tça\t3.0\t3.0\t2",
            "çà\tsa\tçà\t2.0\t2.0\t2",
            "çà\tsa\tçà\t2.0\t2.0\t2",
            "frôlé\tfʁole\tfrôler\t0.3\t0.3\t5",
            "frôlé\tfʁole\tfrôler\t0.3\t0.3\t5",
            "été\tete\tété\t50.0\t60.0\t3",
        ],
    )
    accents = tmp_path / "accents.csv"
    monkeypatch.setattr(rebus, "ACCENTS_PATH", accents)

    main(["accents", str(lexique)])

    assert read_rows(accents) == [
        ["faute", "correction"],
        ["ca", "çà"],
        ["ete", "été"],
        ["frole", "frôlé"],
    ]


@pytest.mark.parametrize(
    ("header", "error"),
    [
        (None, "Fichier Lexique introuvable : "),
        (
            "ortho\tphon\tfreqfilms2",
            (
                "Fichier Lexique invalide (1 erreur) :\n"
                "ligne 1 : colonne « freqlivres » manquante\n"
            ),
        ),
    ],
)
def test_accents_without_lexique_or_its_columns_keeps_the_table(
    tmp_path, monkeypatch, capsys, header, error
):
    accents = tmp_path / "accents.csv"
    accents.write_text("faute,correction\r\nca,ça\r\n", encoding="utf-8")
    before = accents.read_bytes()
    if header is None:
        lexique = tmp_path / "Lexique383.tsv"
    else:
        lexique = write_lexique(tmp_path, ["ça\tsa\t5000.12"], header=header)
    monkeypatch.setattr(rebus, "ACCENTS_PATH", accents)

    with pytest.raises(SystemExit) as exit_info:
        main(["accents", str(lexique)])

    assert exit_info.value.code == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert error in captured.err
    assert "Traceback" not in captured.err
    assert accents.read_bytes() == before


def test_serve_runs_api_factory_locally(monkeypatch):
    calls = []
    monkeypatch.setattr(
        uvicorn, "run", lambda app, **kwargs: calls.append((app, kwargs))
    )

    main(["serve"])

    assert calls == [
        ("rebus.api:create_app", {"factory": True, "host": "127.0.0.1", "port": 8000})
    ]


def test_serve_accepts_host_and_port(monkeypatch):
    calls = []
    monkeypatch.setattr(
        uvicorn, "run", lambda app, **kwargs: calls.append((app, kwargs))
    )

    main(["serve", "--host", "0.0.0.0", "--port", "9000"])

    assert calls[0][1]["host"] == "0.0.0.0"
    assert calls[0][1]["port"] == 9000


def test_rebus_without_subcommand_prints_usage(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main([])

    assert exit_info.value.code != 0
    assert "usage:" in capsys.readouterr().err
