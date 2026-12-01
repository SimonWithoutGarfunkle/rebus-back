import base64
import html
import io
from pathlib import Path

from rebus.catalogue import CatalogueEntry
from rebus.compose import compose
from rebus.engine import Analysis, RebusError, analyze
from rebus.plan import ImageSegment

PHRASES_PATH = Path(__file__).parents[2] / "docs" / "phrases.txt"
SHEET_PATH = Path(__file__).parents[2] / "sheet" / "index.html"

STYLE = """
body { font-family: sans-serif; margin: 16px; }
table { border-collapse: collapse; }
td { border-top: 1px solid #ccc; padding: 8px; vertical-align: middle; }
"""


def read_sentences(path: Path) -> list[str]:
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
    except FileNotFoundError as error:
        raise RebusError(f"Fichier de phrases introuvable : {path}") from error
    sentences = [line.strip() for line in lines if line.strip()]
    if not sentences:
        raise RebusError(f"Aucune phrase dans {path}")
    return sentences


def covered_units(analysis: Analysis) -> int:
    return sum(
        len(units)
        for segment, units in zip(analysis.plan, analysis.coverage)
        if isinstance(segment, ImageSegment)
    )


def write_sheet(
    sentences: list[str], catalogue: list[CatalogueEntry], path: Path
) -> str:
    rows: list[str] = []
    errors = covered = total = 0
    for sentence in sentences:
        cell = f"<td>{html.escape(sentence)}</td>"
        try:
            analysis = analyze(sentence, catalogue)
        except RebusError as error:
            errors += 1
            message = html.escape(str(error))
            rows.append(f'<tr>{cell}<td colspan="2">{message}</td></tr>')
            continue
        buffer = io.BytesIO()
        compose(analysis.plan).save(buffer, format="PNG")
        data = base64.b64encode(buffer.getvalue()).decode("ascii")
        sentence_covered = covered_units(analysis)
        covered += sentence_covered
        total += len(analysis.units)
        rows.append(
            f"<tr>{cell}"
            f'<td><img src="data:image/png;base64,{data}" alt="Rébus"></td>'
            f"<td>{_ratio(sentence_covered, len(analysis.units))}</td></tr>"
        )
    page = "\n".join(
        [
            "<!DOCTYPE html>",
            '<html lang="fr">',
            "<head>",
            '<meta charset="utf-8">',
            "<title>Planche d'évaluation</title>",
            f"<style>{STYLE}</style>",
            "</head>",
            "<body>",
            f"<p>Ensemble des phrases : {_ratio(covered, total)}</p>",
            "<table>",
            *rows,
            "</table>",
            "</body>",
            "</html>",
            "",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page, encoding="utf-8")
    summary = f"{len(sentences)} phrases"
    if errors:
        summary += f" dont {errors} en erreur"
    percent = _percent(covered, total)
    return f"{summary}, {covered} unités sur {total} en image ({percent} %)"


def _percent(covered: int, total: int) -> int:
    # Integer rounding with halves up: round() rounds halves to even.
    return 0 if total == 0 else (200 * covered + total) // (2 * total)


def _ratio(covered: int, total: int) -> str:
    return f"{covered}/{total} unités en image ({_percent(covered, total)} %)"
