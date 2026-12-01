import base64
import html
import io
import re
import shutil
import subprocess

import pytest
from PIL import Image

import rebus
import rebus.sheet
from rebus import main
from rebus.catalogue import CATALOGUE_PATH, load_catalogue
from rebus.compose import compose
from rebus.engine import Analysis, RebusError, analyze
from rebus.plan import ImageSegment, TextSegment
from rebus.sheet import covered_units, read_sentences

DATA_URI = re.compile(r'src="data:image/png;base64,([^"]+)"')


@pytest.fixture(autouse=True)
def sheet_path(tmp_path, monkeypatch):
    path = tmp_path / "sheet" / "index.html"
    monkeypatch.setattr(rebus, "SHEET_PATH", path)
    return path


@pytest.fixture
def geai_catalogue(tmp_path, monkeypatch):
    path = tmp_path / "catalogue" / "catalogue.csv"
    (path.parent / "images").mkdir(parents=True)
    shutil.copy(
        CATALOGUE_PATH.parent / "images" / "geai.png",
        path.parent / "images" / "geai.png",
    )
    path.write_text(
        "mot,image,illustration,source,prononciation\ngeai,images/geai.png,,,\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(rebus, "CATALOGUE_PATH", path)
    return path


def use_sentences(tmp_path, monkeypatch, text):
    path = tmp_path / "phrases.txt"
    path.write_text(text, encoding="utf-8")
    monkeypatch.setattr(rebus, "PHRASES_PATH", path)
    return path


def rows(page):
    return page.split("<tr>")[1:]


def decoded_image(data):
    return Image.open(io.BytesIO(base64.b64decode(data)))


def test_sheet_shows_sentences_in_file_order_with_their_composed_rebus(
    tmp_path, monkeypatch, sheet_path
):
    sentences = ["le terminal", "chat lu", "un peu"]
    use_sentences(tmp_path, monkeypatch, "\n".join(sentences) + "\n")

    main(["sheet"])

    page = sheet_path.read_text(encoding="utf-8")
    assert len(rows(page)) == 3
    for sentence, row in zip(sentences, rows(page)):
        assert row.startswith(f"<td>{html.escape(sentence)}</td>")
        (data,) = DATA_URI.findall(row)
        image = decoded_image(data)
        expected = compose(analyze(sentence).plan)
        assert image.size == expected.size
        assert image.tobytes() == expected.tobytes()


def test_sentence_ratio_counts_units_shown_as_images(
    tmp_path, monkeypatch, sheet_path, geai_catalogue
):
    use_sentences(tmp_path, monkeypatch, "j'ai lu\n")

    main(["sheet"])

    (row,) = rows(sheet_path.read_text(encoding="utf-8"))
    assert "<td>1/2 unités en image (50 %)</td>" in row


def test_image_segment_counts_every_unit_it_covers(
    tmp_path, monkeypatch, sheet_path, geai_catalogue
):
    image_path = tmp_path / "papa.png"
    Image.new("RGB", (40, 20), "red").save(image_path)
    analysis = Analysis(
        plan=[ImageSegment(image_path), TextSegment("lu")],
        phonemes=["p", "a", "p", "a", "l", "y"],
        units=[("p", "a"), ("p", "a"), ("l", "y")],
        coverage=[(0, 1), (2,)],
        words=["papa", None],
        approximations=[0, 0],
        corrected=None,
        kinds=[(), ()],
        word_units=[[("p", "a"), ("p", "a")], None],
    )

    assert covered_units(analysis) == 2

    monkeypatch.setattr(rebus.sheet, "analyze", lambda sentence, catalogue: analysis)
    use_sentences(tmp_path, monkeypatch, "papa lu\n")

    main(["sheet"])

    (row,) = rows(sheet_path.read_text(encoding="utf-8"))
    assert "<td>2/3 unités en image (67 %)</td>" in row


def test_overall_ratio_sums_units_of_all_sentences(
    tmp_path, monkeypatch, capsys, sheet_path, geai_catalogue
):
    use_sentences(tmp_path, monkeypatch, "j'ai lu\nle terminal\n")

    main(["sheet"])

    page = sheet_path.read_text(encoding="utf-8")
    assert page.index("1/6 unités en image (17 %)") < page.index("<tr>")
    first, second = rows(page)
    assert "1/2 unités en image (50 %)" in first
    assert "0/4 unités en image (0 %)" in second
    path = sheet_path.resolve()
    assert capsys.readouterr().out == (
        f"2 phrases, 1 unités sur 6 en image (17 %)\nPlanche : {path}\n"
    )


def test_blank_lines_and_surrounding_spaces_are_ignored(
    tmp_path, monkeypatch, sheet_path, geai_catalogue
):
    sentence = "j'ai lu"
    use_sentences(tmp_path, monkeypatch, f"\n  {sentence}  \n\n \t \nle terminal\t\n\n")

    main(["sheet"])

    page = sheet_path.read_text(encoding="utf-8")
    first, second = rows(page)
    assert first.startswith(f"<td>{html.escape(sentence)}</td>")
    assert second.startswith("<td>le terminal</td>")


def test_refused_sentence_shows_engine_error_and_is_left_out_of_overall_ratio(
    tmp_path, monkeypatch, capsys, sheet_path, geai_catalogue
):
    long_sentence = "ta " * 333 + "aa"
    assert len(long_sentence) == 1001
    use_sentences(tmp_path, monkeypatch, f"{long_sentence}\nj'ai lu\n")
    with pytest.raises(RebusError) as engine_error:
        analyze(long_sentence)

    main(["sheet"])

    page = sheet_path.read_text(encoding="utf-8")
    refused, valid = rows(page)
    assert refused.startswith(f"<td>{html.escape(long_sentence)}</td>")
    assert html.escape(str(engine_error.value)) in refused
    assert "data:image/png" not in refused
    assert len(DATA_URI.findall(valid)) == 1
    assert len(DATA_URI.findall(page)) == 1
    assert page.index("1/2 unités en image (50 %)") < page.index("<tr>")
    assert capsys.readouterr().out.startswith(
        "2 phrases dont 1 en erreur, 1 unités sur 2 en image (50 %)\n"
    )


def test_overall_ratio_is_zero_when_every_sentence_is_refused(
    tmp_path, monkeypatch, capsys, sheet_path, geai_catalogue
):
    use_sentences(tmp_path, monkeypatch, "?!...\n")

    main(["sheet"])

    page = sheet_path.read_text(encoding="utf-8")
    assert page.index("0/0 unités en image (0 %)") < page.index("<tr>")
    assert capsys.readouterr().out.startswith(
        "1 phrases dont 1 en erreur, 0 unités sur 0 en image (0 %)\n"
    )


def test_sentence_is_html_escaped(tmp_path, monkeypatch, sheet_path, geai_catalogue):
    use_sentences(tmp_path, monkeypatch, "j'ai <b>& lu\n")

    main(["sheet"])

    page = sheet_path.read_text(encoding="utf-8")
    assert "&lt;b&gt;&amp;" in page
    assert "<b>" not in page


@pytest.mark.parametrize(
    ("content", "message"),
    [
        (None, "Fichier de phrases introuvable : {path}"),
        ("\n  \n", "Aucune phrase dans {path}"),
    ],
)
def test_unusable_sentence_file_stops_without_writing_sheet(
    tmp_path, monkeypatch, capsys, sheet_path, content, message
):
    path = tmp_path / "phrases.txt"
    if content is not None:
        path.write_text(content, encoding="utf-8")
    monkeypatch.setattr(rebus, "PHRASES_PATH", path)

    with pytest.raises(SystemExit) as exit_info:
        main(["sheet"])

    assert exit_info.value.code == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == message.format(path=path) + "\n"
    assert "Traceback" not in captured.err
    assert not sheet_path.exists()


def test_invalid_catalogue_stops_without_writing_sheet(
    tmp_path, monkeypatch, capsys, sheet_path
):
    use_sentences(tmp_path, monkeypatch, "j'ai lu\n")
    path = tmp_path / "catalogue.csv"
    path.write_text(
        "mot,image,illustration,source,prononciation\n,,,,\nchat,chat.jpg,,,\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(rebus, "CATALOGUE_PATH", path)
    with pytest.raises(RebusError) as catalogue_error:
        load_catalogue(path)

    with pytest.raises(SystemExit) as exit_info:
        main(["sheet"])

    assert exit_info.value.code == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == f"{catalogue_error.value}\n"
    assert "Traceback" not in captured.err
    assert not sheet_path.exists()


def test_sheet_is_standalone_utf8_html(
    tmp_path, monkeypatch, sheet_path, geai_catalogue
):
    use_sentences(tmp_path, monkeypatch, "j'ai lu\n")

    main(["sheet"])

    page = sheet_path.read_bytes().decode("utf-8")
    assert page.startswith("<!DOCTYPE html>")
    assert '<meta charset="utf-8">' in page
    assert "http://" not in page
    assert "https://" not in page


def test_existing_sheet_is_replaced(tmp_path, monkeypatch, sheet_path, geai_catalogue):
    sheet_path.parent.mkdir(parents=True)
    sheet_path.write_text("ancien", encoding="utf-8")
    use_sentences(tmp_path, monkeypatch, "j'ai lu\n")

    main(["sheet"])

    page = sheet_path.read_text(encoding="utf-8")
    assert page.startswith("<!DOCTYPE html>")
    assert "ancien" not in page


def test_sheet_folder_is_ignored_by_git():
    result = subprocess.run(
        ["git", "check-ignore", "-q", "sheet/index.html"],
        cwd=rebus.sheet.SHEET_PATH.parents[1],
        capture_output=True,
        check=False,
    )

    assert result.returncode == 0


def test_repository_sentences_give_one_row_each(sheet_path):
    main(["sheet"])

    page = sheet_path.read_text(encoding="utf-8")
    assert len(rows(page)) == len(read_sentences(rebus.sheet.PHRASES_PATH))
