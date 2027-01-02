"""The lists in `docs/lists`, made from the catalogue, the gate and the glossary. Nobody edits them by hand."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from typing import Any

from mcl import glossary
from mcl.catalogue import AREAS, TIERS, Catalogue
from mcl.gate import Result, differences, january, permitted, run

MADE = "The command `mcl lists` made this file from the catalogue."
ORDER = "POULC?"
FIRST_LIST = "free-tier-a.md"
GLOSSARY = "glossary.md"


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


def _years(values: list[int]) -> str:
    return " or ".join(f"{-y} BCE" if y < 0 else str(y) for y in values) or "no year"


def years_elsewhere(cat: Catalogue) -> str:
    """The people whose years are not the same in Wikidata."""
    rows: list[list[object]] = []
    for key, (born, died) in cat.elsewhere.items():
        person = cat.people[key]
        pairs = [(person[name], years) for name, years in (("born", born), ("died", died)) if name in person and years]
        if any(ours not in theirs for ours, theirs in pairs):
            ours = " to ".join(_years([person[name]] if name in person else []) for name in ("born", "died"))
            item = person["wikidata"]
            rows.append([person["name"], ours, f"{_years(born)} to {_years(died)}", f"[{item}](https://www.wikidata.org/wiki/{item})"])
    lines = ["# Where our years and the years of Wikidata are not the same", "", MADE, ""]
    found = f"{len(cat.elsewhere)} of {len(cat.people)} people have an identifier of Wikidata."
    lines.append(f"{found} {len(rows)} of them have different years.")
    doubt = "A row does not say who is right. Many old dates are only an estimate."
    repair = "To correct a row, find a source, and change our record or Wikidata."
    origin = "A program found the identifiers by the name and the years on 1 January 2027."
    lines += ["", f"{doubt} {repair}", "", f"{origin} A model looked at the matches that were not clear.", ""]
    return "\n".join([*lines, *_table(["Person", "Our years", "Wikidata", "Identifier"], rows)]) + "\n"


def make(cat: Catalogue, year: int) -> dict[str, str]:
    """The name and the content of each list."""
    results = run(cat, year)
    return {
        FIRST_LIST: free_tier_a(cat, results, year),
        "differences.md": different(cat, results, year),
        "january.md": next_january(cat, year),
        "years.md": years_elsewhere(cat),
    }


def write(root: Path, cat: Catalogue, year: int) -> list[str]:
    folder = root / "docs" / "lists"
    folder.mkdir(parents=True, exist_ok=True)
    lists = {**make(cat, year), GLOSSARY: glossary.page(root)}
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
    for name, content in {**make(cat, int(found[1])), GLOSSARY: glossary.page(root)}.items():
        path = root / "docs" / "lists" / name
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            faults.append(f"docs/lists/{name}: the source changed, run `mcl lists`")
    return faults
