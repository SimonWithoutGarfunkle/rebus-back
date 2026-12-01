import argparse
import sys
from pathlib import Path

import uvicorn

from rebus.catalogue import ACCENTS_PATH, CATALOGUE_PATH, load_catalogue, write_accents
from rebus.engine import RebusError, analyze
from rebus.sheet import PHRASES_PATH, SHEET_PATH, read_sentences, write_sheet


def main(argv: list[str] | None = None) -> None:
    # A redirected stdout defaults to cp1252 on Windows, which cannot encode IPA.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="rebus")
    subparsers = parser.add_subparsers(dest="command", required=True)
    explain = subparsers.add_parser("explain")
    explain.add_argument("sentence")
    serve = subparsers.add_parser("serve")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8000)
    subparsers.add_parser("catalogue")
    subparsers.add_parser("sheet")
    accents = subparsers.add_parser("accents")
    accents.add_argument("lexique")
    args = parser.parse_args(argv)
    if args.command == "serve":
        uvicorn.run(
            "rebus.api:create_app", factory=True, host=args.host, port=args.port
        )
        return
    if args.command == "catalogue":
        try:
            entries = load_catalogue(CATALOGUE_PATH)
        except RebusError as error:
            print(error, file=sys.stderr)
            sys.exit(1)
        print(f"{len(entries)} entrées")
        return
    if args.command == "sheet":
        try:
            sentences = read_sentences(PHRASES_PATH)
            catalogue = load_catalogue(CATALOGUE_PATH)
        except RebusError as error:
            print(error, file=sys.stderr)
            sys.exit(1)
        print(write_sheet(sentences, catalogue, SHEET_PATH))
        print(f"Planche : {SHEET_PATH.resolve()}")
        return
    if args.command == "accents":
        try:
            count = write_accents(Path(args.lexique), ACCENTS_PATH)
        except RebusError as error:
            print(error, file=sys.stderr)
            sys.exit(1)
        print(f"{count} entrées : {ACCENTS_PATH}")
        return
    try:
        analysis = analyze(args.sentence)
    except RebusError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
    if analysis.corrected is not None:
        print(f"Phrase lue : {analysis.corrected}")
    print("Phonèmes : " + " ".join(analysis.phonemes))
    print("Unités : " + ".".join("".join(unit) for unit in analysis.units))
    print(
        "Plan : "
        + " · ".join(
            segment.text if word is None else f"[{'≈' if count else ''}{word}]"
            for segment, word, count in zip(
                analysis.plan, analysis.words, analysis.approximations
            )
        )
    )
