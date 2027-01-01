"""The gate calculates the rights code of a work from facts. Nobody types the code."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from mcl.catalogue import Catalogue

FREE = ("P", "O")  # the codes that permit a text in the library
US_TERM = 95  # years after the year of publication
LIFE_TERM = 70  # years after the year of death
OLD_PRINT = 150  # an unknown year of death passes only when the print is this old
LONG_LIFE = 120  # nobody lives longer than this
FIRST_PRINT = 1450  # before this year nothing was printed in Europe, so an edition is necessary
CONTRIBUTORS = {"author", "attributed", "editor", "translator", "editor and translator", "commentator", "copyist", "artist"}

MAKERS = {"author", "attributed"}  # they lived when the work was made, and an editor can be much later


@dataclass
class Result:
    """The code, the facts that gave it, and the facts that are missing."""

    code: str
    reasons: list[str] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)


def last_active(person: dict[str, Any]) -> int | None:
    """The last year in which the person can have worked, from words such as `c. 830` or `19th century`."""
    text = person.get("active", "")
    numbers = [int(n) for n in re.findall(r"\d+", text)]
    if not numbers:
        return None
    if "BCE" in text and not re.search(r"\bCE\b", text.replace("BCE", "")):
        return 0
    return max(numbers) * 100 if "centur" in text else max(numbers)


def dead_by(person: dict[str, Any], limit: int) -> bool | None:
    """True if the person died in the year `limit` or before, False if later or alive, None if nobody knows."""
    if "died" in person:
        return person["died"] <= limit
    if "born" in person:
        return True if person["born"] + LONG_LIFE <= limit else None
    active = last_active(person)
    return True if active is not None and active + LONG_LIFE <= limit else None


def state_of(record: dict[str, Any], person: dict[str, Any], role: str, limit: int) -> bool | None:
    """The same as `dead_by`, but the date of the work also counts for the people who made it at that time."""
    state = dead_by(person, limit)
    if state is None and role in MAKERS:
        first, last = record["years"]
        if last + LONG_LIFE <= limit:
            return True
        if first > limit:
            return False
    return state


def editor_missing(record: dict[str, Any], people: list[tuple[dict[str, Any], str]], year: int) -> bool:
    """True if a later edition of an old work names nobody who prepared it."""
    return "edition" in record and year - record["years"][1] > LONG_LIFE and not any(role not in MAKERS for _, role in people)


def published(record: dict[str, Any], people: list[tuple[dict[str, Any], str]]) -> int | None:
    """The year of the print that we read from, or None if the record does not say it."""
    if "edition" in record:
        return record["edition"].get("year")
    if record.get("printed") is False:
        return None
    year = record["years"][1]
    if year < FIRST_PRINT:
        return None
    # An editor who was not an adult when the work appeared shows that the print is a later one.
    for person, role in people:
        if role in {"editor", "translator", "editor and translator", "commentator", "copyist"}:
            born, died = person.get("born"), person.get("died")
            if (born is not None and born + 15 > year) or (born is None and died is not None and died - 90 > year):
                return None
    return year


def gate(record: dict[str, Any], persons: dict[str, dict[str, Any]], today: int) -> Result:
    """The rights code of one record on 1 January of the year `today`."""
    if "licence" in record:
        return Result("O", [f"open licence {record['licence']}"])
    people = [(persons[e["who"]], e["role"]) for e in record.get("people", []) if e["role"] in CONTRIBUTORS]
    result = Result("?")
    limit = today - LIFE_TERM - 1
    manuscript = record.get("edition", {}).get("manuscript")
    if manuscript:
        # A manuscript that nobody published has the term of life plus 70 years in the United States too.
        states = [(person, state_of(record, person, role, limit)) for person, role in people]
        old = record["years"][1] + OLD_PRINT <= today
        result.reasons.append(f"read from the manuscript: {manuscript}")
        if any(state is False for _, state in states):
            result.code = "C"
        elif old or (states and all(state for _, state in states)):
            result.code = "P"
            result.reasons.append(f"no contributor died after {limit}")
        else:
            result.missing += [f"the year of death of {p['name']}" for p, state in states if state is None] or ["the author"]
        return result
    year = published(record, people)
    if year is None:
        result.missing.append("the year of the edition that we read from")
        return result
    free_us = year + US_TERM < today
    if free_us:
        result.reasons.append(f"published in {year}, free in the United States since {year + US_TERM + 1}")
    elif record.get("basis") == "not_renewed" and year <= 1963:
        free_us = True
        result.reasons.append(f"published in {year}, and no renewal is in the lists for periodicals")
    elif record.get("basis") == "us_government":
        free_us = True
        result.reasons.append("work of the United States government")
    else:
        result.reasons.append(f"published in {year}, in copyright in the United States until the end of {year + US_TERM}")

    late, unknown = [], []
    for person, role in people:
        state = state_of(record, person, role, limit)
        if state is False:
            late.append(f"{person['name']} died in {person['died']}" if "died" in person else f"{person['name']} was alive after {limit}")
        elif state is None:
            unknown.append(person["name"])
    if not people and year + OLD_PRINT > today:
        unknown.append("the author")
    if editor_missing(record, people, year):
        unknown.append(f"the editor of the edition of {year}")
    if year + OLD_PRINT <= today:
        unknown = []
    result.reasons += late
    if late:
        result.code = "U" if free_us else "C"
    elif unknown:
        if free_us:
            result.missing += [f"the year of death of {name}" for name in unknown]
        else:
            result.code = "C"
            result.reasons += [f"no year of death for {name}" for name in unknown]
    else:
        result.code = "P" if free_us else "L"
        result.reasons.append(f"no contributor died after {limit}")
    return result


def run(cat: Catalogue, today: int) -> dict[str, Result]:
    return {key: gate(record, cat.people, today) for key, record in cat.works.items()}


def differences(cat: Catalogue, results: dict[str, Result]) -> list[tuple[str, str, Result]]:
    """The records where the research and the calculation give different codes."""
    return [(key, cat.works[key]["claim"], r) for key, r in results.items() if r.code != cat.works[key]["claim"]]


def january(cat: Catalogue, today: int) -> list[tuple[str, str, str]]:
    """The records that get a better code on 1 January of the next year."""
    now, then = run(cat, today), run(cat, today + 1)
    return [(key, now[key].code, then[key].code) for key in cat.works if now[key].code != then[key].code]


def permitted(record: dict[str, Any], result: Result) -> bool:
    """A text can go into the library only if the gate and the research both say that it is free."""
    return result.code in FREE and record["claim"] in FREE


def texts(root: Path) -> dict[str, str]:
    """The works that have a folder with text in `works/<area>/<id>`."""
    return {path.name: path.parent.name for path in sorted((root / "works").glob("*/*")) if path.is_dir()}


def check_texts(root: Path, cat: Catalogue, results: dict[str, Result]) -> list[str]:
    """Each text in the library must have a record, a free code and the facts behind that code."""
    faults = []
    for key, area in texts(root).items():
        where = f"works/{area}/{key}"
        if key not in cat.works:
            faults.append(f"{where}: no record in the catalogue")
            continue
        record, result = cat.works[key], results[key]
        if cat.area[key] != area:
            faults.append(f"{where}: the record is in the area {cat.area[key]}")
        if result.code not in FREE:
            faults.append(f"{where}: the code is {result.code}: {'; '.join(result.reasons + result.missing)}")
        elif not permitted(record, result):
            faults.append(f"{where}: the gate gives {result.code}, but the research gave {record['claim']}, and this needs an answer first")
        if record.get("community", "agreed") != "agreed":
            faults.append(f"{where}: the community did not agree, the state is {record['community']}")
        if record.get("basis") == "not_renewed" and "title_search" not in record:
            faults.append(f"{where}: no title_search, and a work that nobody renewed needs one")
    return faults
