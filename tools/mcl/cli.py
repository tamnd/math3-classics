"""The command `mcl`."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from mcl import catalogue, docs


def report(name: str, faults: list[str]) -> int:
    for fault in faults:
        print(fault)
    print(f"{name}: {len(faults)} faults")
    return 1 if faults else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mcl", description="The tools of Math 3.0 Classics.")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="the folder of the repository")
    commands = parser.add_subparsers(dest="command", required=True)

    group = commands.add_parser("docs", help="the documents").add_subparsers(dest="action", required=True)
    group.add_parser("check", help="check lines, dashes and links").set_defaults(run=lambda a: report("docs", docs.check(a.root)))

    group = commands.add_parser("catalogue", help="the records of works and people").add_subparsers(dest="action", required=True)
    group.add_parser("check", help="check each record").set_defaults(run=lambda a: report("catalogue", catalogue.check(a.root)))

    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
