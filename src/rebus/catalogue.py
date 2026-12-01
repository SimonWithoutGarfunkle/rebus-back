import csv
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from rebus.engine import INVENTORY, WORD, RebusError, analyze, syllabify

CATALOGUE_PATH = Path(__file__).parents[2] / "catalogue" / "catalogue.csv"
ACCENTS_PATH = CATALOGUE_PATH.parent / "accents.csv"
CORRECTIONS_PATH = CATALOGUE_PATH.parent / "corrections.csv"
COLUMNS = ("mot", "image", "illustration", "source", "prononciation")
TABLE_COLUMNS = ("faute", "correction")
LEXIQUE_COLUMNS = ("ortho", "freqfilms2", "freqlivres")
IMAGE_SUFFIXES = {".png", ".webp"}
MAX_UNITS = 2


@dataclass(frozen=True)
class CatalogueEntry:
    word: str
    image: Path
    units: list[tuple[str, ...]]


def load_catalogue(path: Path) -> list[CatalogueEntry]:
    header, rows = _read_csv(path, "Catalogue", "Le catalogue")
    missing = [name for name in COLUMNS if name not in header]
    if missing:
        raise _invalid([f"ligne 1 : colonne « {name} » manquante" for name in missing])
    columns = {name: header.index(name) for name in COLUMNS}
    entries: list[CatalogueEntry] = []
    errors: list[str] = []
    for line, row in rows:
        fields = _fields(row, columns)
        word, image = fields["mot"], fields["image"]
        prefix = f"ligne {line}, « {word} » : "
        if len(row) > len(header):
            errors.append(f"{prefix}{len(row)} champs au lieu de {len(header)}")
            continue
        if not word:
            errors.append(f"{prefix}mot vide")
        if not image:
            errors.append(f"{prefix}image vide")
        elif Path(image).suffix.lower() not in IMAGE_SUFFIXES:
            errors.append(
                f"{prefix}format d'image non accepté, PNG ou WebP attendu : {image}"
            )
        elif not (path.parent / image).is_file():
            errors.append(f"{prefix}image introuvable : {image}")
        if word:
            try:
                units = _units(word, fields["prononciation"])
            except RebusError as error:
                errors.append(f"{prefix}{error}")
            else:
                entries.append(CatalogueEntry(word, path.parent / image, units))
    if errors:
        raise _invalid(errors)
    return entries


def load_corrections(accents_path: Path, corrections_path: Path) -> dict[str, str]:
    # The handwritten table wins over the generated one.
    return {**_load_table(accents_path), **_load_table(corrections_path)}


def write_accents(lexique_path: Path, path: Path) -> int:
    header, rows = _read_csv(
        lexique_path, "Fichier Lexique", "Le fichier Lexique", "\t"
    )
    missing = [name for name in LEXIQUE_COLUMNS if name not in header]
    if missing:
        raise _invalid(
            [f"ligne 1 : colonne « {name} » manquante" for name in missing],
            "Fichier Lexique",
        )
    columns = {name: header.index(name) for name in LEXIQUE_COLUMNS}
    # Occurrences per million of each form, summed over its lines.
    frequencies: dict[str, float] = {}
    for _, row in rows:
        fields = _fields(row, columns)
        form = fields["ortho"].lower()
        frequency = float(fields["freqfilms2"]) + float(fields["freqlivres"])
        frequencies[form] = frequencies.get(form, 0) + frequency
    accents: dict[str, str] = {}
    for form, frequency in frequencies.items():
        mistake = "".join(
            char
            for char in unicodedata.normalize("NFD", form)
            if unicodedata.category(char) != "Mn"
        )
        if (
            mistake == form
            or mistake in frequencies
            or frequency < 1
            or not WORD.fullmatch(form)
        ):
            continue
        if mistake not in accents or frequency > frequencies[accents[mistake]]:
            accents[mistake] = form
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(TABLE_COLUMNS)
        writer.writerows(sorted(accents.items()))
    return len(accents)


def _load_table(path: Path) -> dict[str, str]:
    header, rows = _read_csv(path, "Table", "La table")
    missing = [name for name in TABLE_COLUMNS if name not in header]
    if missing:
        raise _invalid(
            [
                f"{path.name}, ligne 1 : colonne « {name} » manquante"
                for name in missing
            ],
            "Table",
        )
    columns = {name: header.index(name) for name in TABLE_COLUMNS}
    table: dict[str, str] = {}
    lines: dict[str, int] = {}
    errors: list[str] = []
    for line, row in rows:
        fields = _fields(row, columns)
        mistake, correction = fields["faute"], fields["correction"]
        prefix = f"{path.name}, ligne {line}, « {mistake} » : "
        if not mistake:
            errors.append(f"{prefix}faute vide")
        elif not WORD.fullmatch(mistake):
            errors.append(f"{prefix}faute avec autre chose que des lettres")
        elif mistake.lower() in lines:
            errors.append(
                f"{prefix}faute déjà présente en ligne {lines[mistake.lower()]}"
            )
        else:
            lines[mistake.lower()] = line
        if not correction:
            errors.append(f"{prefix}correction vide")
        table[mistake.lower()] = correction
    if errors:
        raise _invalid(errors, "Table")
    return table


def _read_csv(
    path: Path, label: str, subject: str, delimiter: str = ","
) -> tuple[list[str], list[tuple[int, list[str]]]]:
    try:
        with path.open(encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file, delimiter=delimiter)
            header = [name.strip() for name in next(reader, [])]
            rows = [(reader.line_num, row) for row in reader]
    except FileNotFoundError as error:
        raise RebusError(f"{label} introuvable : {path}") from error
    except OSError as error:
        raise RebusError(f"{label} illisible : {path}") from error
    except UnicodeDecodeError as error:
        raise RebusError(f"{subject} n'est pas en UTF-8 : {path}") from error
    return header, rows


def _fields(row: list[str], columns: dict[str, int]) -> dict[str, str]:
    return {
        name: row[index].strip() if index < len(row) else ""
        for name, index in columns.items()
    }


def _units(word: str, pronunciation: str) -> list[tuple[str, ...]]:
    if pronunciation:
        phonemes = pronunciation.split()
        unknown = [phoneme for phoneme in phonemes if phoneme not in INVENTORY]
        if unknown:
            raise RebusError(
                f"phonème inconnu dans la prononciation : {', '.join(unknown)}"
            )
        units = syllabify(phonemes)
    else:
        units = analyze(word, catalogue=[], corrections={}).units
    if not units:
        raise RebusError("aucun son prononçable")
    if len(units) > MAX_UNITS:
        joined = ".".join("".join(unit) for unit in units)
        raise RebusError(f"{len(units)} unités sonores ({joined}), au plus {MAX_UNITS}")
    return units


def _invalid(errors: list[str], label: str = "Catalogue") -> RebusError:
    count = f"{len(errors)} erreur{'s' if len(errors) > 1 else ''}"
    return RebusError("\n".join([f"{label} invalide ({count}) :", *errors]))
