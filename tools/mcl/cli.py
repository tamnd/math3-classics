"""The command `mcl`."""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from mcl import book, catalogue, claim, docs, export, gate, glossary, lists, plant, text


def report(name: str, faults: list[str]) -> int:
    for fault in faults:
        print(fault)
    print(f"{name}: {len(faults)} faults")
    return 1 if faults else 0


def show_gate(args: argparse.Namespace) -> int:
    """One work with its facts, or the check of all texts and lists."""
    cat = catalogue.load(args.root)
    results = gate.run(cat, args.year)
    if args.work:
        if args.work not in results:
            return report("gate", [f"no record {args.work}"])
        result = results[args.work]
        print(f"{args.work}: {result.code}")
        for fact in result.reasons:
            print(f"  {fact}")
        for fact in result.missing:
            print(f"  missing: {fact}")
        return 0
    return report("gate", gate.check_texts(args.root, cat, results) + lists.check(args.root, cat))


def claim_work(args: argparse.Namespace) -> int:
    cat = catalogue.load(args.root)
    if args.work not in cat.works:
        return report("claim", [f"no record {args.work}"])
    print("\n".join(claim.look(args.work, cat)))
    return 0


def show_status(args: argparse.Namespace) -> int:
    cat = catalogue.load(args.root)
    print("\n".join(lists.status(cat, gate.run(cat, args.year))))
    print(f"\n{len(cat.works)} works, {len(cat.people)} people, {len(gate.texts(args.root))} texts, rights of 1 January {args.year}")
    return 0


def write_lists(args: argparse.Namespace) -> int:
    for name in lists.write(args.root, catalogue.load(args.root), args.year):
        print(f"docs/lists/{name}")
    return 0


def write_export(args: argparse.Namespace) -> int:
    for path in export.write(args.root, catalogue.load(args.root), args.out, args.year, args.version):
        print(path)
    return 0


def check_texts(args: argparse.Namespace) -> int:
    """All texts, or one work with the hashes that its translations need."""
    cat = catalogue.load(args.root)
    if not args.work:
        return report("texts", text.check(args.root, cat) + glossary.check(args.root))
    folders = [f for f in text.works(args.root) if f.name == args.work]
    if not folders:
        return report("texts", [f"no text {args.work}"])
    for path in text.sections(folders[0], "orig"):
        print(f"{path.name}: source_hash {text.source_hash(text.split_head(path.read_text(encoding='utf-8'))[1])}")
    return report("texts", text.check_work(folders[0], cat, folders[0].relative_to(args.root).as_posix()))


def build_books(args: argparse.Namespace) -> int:
    formats = tuple(args.formats.split(","))
    try:
        made = book.build(args.root, catalogue.load(args.root), args.out, args.version, args.work, formats)
    except book.BuildError as error:
        return report("build", [str(error)])
    for path in made:
        print(f"{path} {path.stat().st_size:,} bytes")
    return 0


def plant_errors(args: argparse.Namespace) -> int:
    folders = [f for f in text.works(args.root) if f.name == args.work]
    if not folders:
        return report("plant", [f"no text {args.work}"])
    copy, key = plant.write(folders[0], args.part, args.count, args.seed, args.out)
    made = len(text.load_yaml(key)["errors"])
    print(f"{made} errors in {copy}. The key is {key}")
    return report("plant", [f"only {made} of {args.count} errors have a place"] if made < args.count else [])


def score_report(args: argparse.Namespace) -> int:
    result = plant.score(args.out / "copy", args.out / "key" / "key.yaml", args.report)
    for error in result["missed"]:
        print(f"missed: {error['at']}, {error['kind']}: {error['was']!r} became {error['now']!r}")
    for kind, (found, planted) in sorted(result["kinds"].items()):
        print(f"{kind}: {found} of {planted}")
    print(f"found {result['found']} of {result['planted']} planted errors, and {len(result['other'])} other places")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mcl", description="The tools of Math 3.0 Classics.")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="the folder of the repository")
    commands = parser.add_subparsers(dest="command", required=True)

    group = commands.add_parser("docs", help="the documents").add_subparsers(dest="action", required=True)
    group.add_parser("check", help="check lines, dashes and links").set_defaults(run=lambda a: report("docs", docs.check(a.root)))

    group = commands.add_parser("catalogue", help="the records of works and people").add_subparsers(dest="action", required=True)
    group.add_parser("check", help="check each record").set_defaults(run=lambda a: report("catalogue", catalogue.check(a.root)))

    command = commands.add_parser("check", help="check the texts, their translations and the glossary")
    command.add_argument("work", nargs="?", help="check one work, and show the hash of each original section")
    command.set_defaults(run=check_texts)

    year = argparse.ArgumentParser(add_help=False)
    year.add_argument("--year", type=int, default=date.today().year, help="the rights on 1 January of this year")
    command = commands.add_parser("gate", parents=[year], help="calculate the rights, and stop texts that are not free")
    command.add_argument("work", nargs="?", help="show the facts of one record")
    command.set_defaults(run=show_gate)
    command = commands.add_parser("claim", help="look for an open edition of a work in other projects")
    command.add_argument("work")
    command.set_defaults(run=claim_work)
    commands.add_parser("status", parents=[year], help="count the works").set_defaults(run=show_status)
    commands.add_parser("lists", parents=[year], help="write the lists in docs/lists").set_defaults(run=write_lists)

    command = commands.add_parser("export", parents=[year], help="write the catalogue as JSON and CSV")
    command.add_argument("--out", type=Path, default=Path("dist"), help="the folder for the files")
    command.add_argument("--version", default="draft", help="the version in the names of the files")
    command.set_defaults(run=write_export)

    command = commands.add_parser("build", help="make the web pages, the EPUB files and the PDF files")
    command.add_argument("work", nargs="?", help="build one work")
    command.add_argument("--out", type=Path, default=Path("build"), help="the folder for the files")
    command.add_argument("--version", default="draft", help="the version that is printed in the books")
    command.add_argument("--formats", default=",".join(book.FORMATS), help="some of web, epub and pdf, with commas between them")
    command.set_defaults(run=build_books)

    command = commands.add_parser("plant", help="write a copy of a text with known errors, to test a reader")
    command.add_argument("work")
    command.add_argument("--part", choices=text.PARTS, default="orig")
    command.add_argument("--count", type=int, default=20, help="how many errors")
    command.add_argument("--seed", type=int, default=1, help="the same number gives the same errors")
    command.add_argument("--out", type=Path, default=Path("build/plant"), help="the folder for the copy and the key")
    command.set_defaults(run=plant_errors)
    command = commands.add_parser("score", help="count the planted errors that are in the report of a reader")
    command.add_argument("report", type=Path, help="a YAML list with `at` and `text`")
    command.add_argument("--out", type=Path, default=Path("build/plant"), help="the folder of mcl plant")
    command.set_defaults(run=score_report)

    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
