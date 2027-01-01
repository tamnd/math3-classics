"""The lists in `docs/lists`, made from the catalogue by the gate. Nobody edits them by hand."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from typing import Any

from mcl.catalogue import AREAS, TIERS, Catalogue
from mcl.gate import Result, differences, january, permitted, run

MADE = "The command `mcl lists` made this file from the catalogue."
ORDER = "POULC?"
FIRST_LIST = "free-tier-a.md"


def _name(record: dict[str, Any]) -> str:
    title = record["title"]
    return title.get("en") or title.get("roman") or title["orig"]


def _row(*cells: object) -> str:
    return "| " + " | ".join(str(cell).replace("|", "\\|") for cell in cells) + " |"


def _table(head: list[str], rows: list[list[object]]) -> list[str]:
    return [_row(*head), _row(*["---"] * len(head)), *(_row(*row) for row in rows)]


def _why(result: Result) -> str:
    return "; ".join(result.reasons + [f"missing: {fact}" for fact in result.missing])


def status(cat: Catalogue, results: dict[str, Result]) -> list[str]:
    """Works by area, tier and rights."""
    rows: list[list[object]] = []
    for area in AREAS:
        keys = [key for key in cat.works if cat.area[key] == area]
        tiers = Counter(cat.works[key]["tier"] for key in keys)
        codes = Counter(results[key].code for key in keys)
        rows.append([f"`{area}`", len(keys), *(tiers[t] for t in TIERS), *(codes[c] for c in ORDER)])
    total = ["All", *(sum(int(str(row[i])) for row in rows) for i in range(1, 2 + len(TIERS) + len(ORDER)))]
    return _table(["Area", "Works", *(f"Tier {t}" for t in TIERS), *(f"`{c}`" for c in ORDER)], [*rows, total])


def free_tier_a(cat: Catalogue, results: dict[str, Result], year: int) -> str:
    lines = ["# The free works of tier A", ""]
    lines.append(f"{MADE} The rights are those of 1 January {year}.")
    lines += ["", "A work is here if the research and the gate both found that it is free."]
    for area, name in AREAS.items():
        keys = [k for k in cat.works if cat.area[k] == area and cat.works[k]["tier"] == "A" and permitted(cat.works[k], results[k])]
        if keys:
            lines += ["", f"## {name}", "", f"{len(keys)} works in the area `{area}`.", ""]
            rows = [[f"`{k}`", cat.works[k]["date"], _name(cat.works[k]), cat.works[k]["size"], results[k].code] for k in keys]
            lines += _table(["Record", "Date", "Title", "Size", "Code"], rows)
    return "\n".join(lines) + "\n"


def different(cat: Catalogue, results: dict[str, Result], year: int) -> str:
    found = differences(cat, results)
    lines = ["# Where the research and the gate do not agree", ""]
    lines.append(f"{MADE} The rights are those of 1 January {year}.")
    lines += ["", "The research gave each work a code by hand. The gate calculates the code from facts. The code of the gate counts."]
    lines += [
        "",
        f"The codes are different for {len(found)} of {len(results)} works. Most of them have the code `?`, because a fact is missing.",
    ]
    lines += [
        "",
        "To correct a row, add the missing fact and its source to the record. Do not change the code `claim` to make the row go away.",
    ]
    pairs = Counter((claim, result.code) for _, claim, result in found)
    lines += ["", "| Research | Gate | Works |", "| --- | --- | --- |"]
    lines += [_row(f"`{a}`", f"`{b}`", n) for (a, b), n in pairs.most_common()]
    for area, name in AREAS.items():
        rows = [[f"`{k}`", f"`{claim}`", f"`{r.code}`", _why(r)] for k, claim, r in found if cat.area[k] == area]
        if rows:
            lines += ["", f"## {name}", "", *_table(["Record", "Research", "Gate", "Facts"], rows)]
    return "\n".join(lines) + "\n"


def next_january(cat: Catalogue, year: int) -> str:
    found = january(cat, year)
    lines = [f"# What changes on 1 January {year + 1}", ""]
    lines.append(MADE)
    lines += [
        "",
        f"{len(found)} works get a different code on that day. A work with the new code `P` can go into the library from then on.",
        "",
    ]
    rows = [[f"`{k}`", cat.works[k]["date"], _name(cat.works[k]), f"`{now}`", f"`{then}`"] for k, now, then in found]
    lines += _table(["Record", "Date", "Title", "Now", "Then"], rows)
    return "\n".join(lines) + "\n"


def make(cat: Catalogue, year: int) -> dict[str, str]:
    """The name and the content of each list."""
    results = run(cat, year)
    return {
        FIRST_LIST: free_tier_a(cat, results, year),
        "differences.md": different(cat, results, year),
        "january.md": next_january(cat, year),
    }


def write(root: Path, cat: Catalogue, year: int) -> list[str]:
    folder = root / "docs" / "lists"
    folder.mkdir(parents=True, exist_ok=True)
    lists = make(cat, year)
    for name, content in lists.items():
        (folder / name).write_text(content, encoding="utf-8")
    return list(lists)


def check(root: Path, cat: Catalogue) -> list[str]:
    """The lists must be those that the catalogue gives for the year that they name."""
    first = root / "docs" / "lists" / FIRST_LIST
    found = re.search(r"1 January (\d{4})", first.read_text(encoding="utf-8")) if first.exists() else None
    if not found:
        return ["docs/lists: the lists are missing, run `mcl lists`"]
    faults = []
    for name, content in make(cat, int(found[1])).items():
        path = root / "docs" / "lists" / name
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            faults.append(f"docs/lists/{name}: the catalogue changed, run `mcl lists`")
    return faults
