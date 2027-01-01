"""The catalogue as JSON and CSV, for people who want to use it in other programs."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from mcl.catalogue import AREAS, Catalogue
from mcl.gate import run, texts

COLUMNS = (
    "id",
    "area",
    "tier",
    "rights",
    "date",
    "first_year",
    "last_year",
    "title",
    "title_en",
    "author",
    "lang",
    "size",
    "text",
    "source",
)


def data(root: Path, cat: Catalogue, year: int, version: str) -> dict[str, Any]:
    """All records, each one with its area and the result of the gate."""
    results = run(cat, year)
    library = texts(root)
    works = []
    for key, record in cat.works.items():
        result = results[key]
        rights = {"code": result.code, "reasons": result.reasons, "missing": result.missing}
        works.append(record | {"area": cat.area[key], "rights": rights, "text": key in library})
    return {"version": version, "rights_year": year, "areas": AREAS, "works": works, "people": list(cat.people.values())}


def write(root: Path, cat: Catalogue, folder: Path, year: int, version: str) -> list[Path]:
    folder.mkdir(parents=True, exist_ok=True)
    content = data(root, cat, year, version)
    full = folder / f"math3-classics-catalogue-{version}.json"
    full.write_text(json.dumps(content, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    table = folder / f"math3-classics-catalogue-{version}.csv"
    # The mark at the start tells spreadsheet programs that the file is UTF-8.
    with table.open("w", encoding="utf-8-sig", newline="") as file:
        rows = csv.writer(file)
        rows.writerow(COLUMNS)
        for work in content["works"]:
            title, sources = work["title"], work.get("sources") or [{"url": ""}]
            first, last = work["years"]
            row = [work["id"], work["area"], work["tier"], work["rights"]["code"], work["date"], first, last]
            row += [title["orig"], title.get("en", ""), work["author"], " ".join(work["lang"]), work["size"]]
            rows.writerow([*row, "yes" if work["text"] else "no", sources[0]["url"]])
    return [full, table]
