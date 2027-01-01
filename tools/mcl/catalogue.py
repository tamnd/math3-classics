"""The catalogue: one record for each work in `catalogue/<area>.yaml`, one for each person in `people/<letter>.yaml`."""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

# The loader in C reads the same language and is ten times faster. Some Python packages of PyYAML do not have it.
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def read_yaml(source: str) -> Any:
    return yaml.load(source, Loader=LOADER)  # noqa: S506


AREAS = {
    "anc": "Mesopotamia, Egypt, Greece, Rome, Byzantium",
    "eas": "China, Japan, Korea",
    "vnm": "Vietnam",
    "sas": "South Asia, Tibet, Southeast Asia",
    "isl": "The Islamic world, Hebrew works, Africa",
    "lat": "Latin Europe to 1600",
    "amo": "The Americas and Oceania",
    "e17": "1600 to 1800",
    "e19": "1800 to 1900",
    "e20": "1900 to 1931",
    "mod": "1932 to today",
}
CODES = "POULC?"
TIERS = "ABC"
ROLES = {"author", "attributed", "editor", "translator", "editor and translator", "commentator", "copyist", "artist", "related"}
COMMUNITY = {"needed", "asked", "agreed", "refused"}
BASES = {"not_renewed", "us_government"}
ID = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")

RECORD = {
    "id": str,
    "tier": str,
    "title": dict,
    "date": str,
    "years": list,
    "author": str,
    "people": list,
    "lang": list,
    "why": str,
    "size": str,
    "pages": int,
    "claim": str,
    "licence": str,
    "basis": str,
    "title_search": str,
    "edition": dict,
    "printed": bool,
    "sources": list,
    "source_note": str,
    "community": str,
    "group": str,
}
NEEDED = ("id", "tier", "title", "date", "years", "author", "lang", "why", "size", "claim", "group")
PERSON = {"id": str, "name": str, "native": str, "born": int, "died": int, "active": str, "years": str, "wikidata": str, "doubt": str}


@dataclass
class Catalogue:
    """All records and all people, with the area of each record."""

    works: dict[str, dict[str, Any]] = field(default_factory=dict)
    area: dict[str, str] = field(default_factory=dict)
    people: dict[str, dict[str, Any]] = field(default_factory=dict)
    elsewhere: dict[str, tuple[list[int], list[int]]] = field(default_factory=dict)  # the years of birth and death in Wikidata
    faults: list[str] = field(default_factory=list)


def _records(path: Path, faults: list[str]) -> list[dict[str, Any]]:
    try:
        data = read_yaml(path.read_text(encoding="utf-8")) or []
    except yaml.YAMLError as error:
        faults.append(f"{path.name}: not YAML: {str(error).splitlines()[0]}")
        return []
    if not isinstance(data, list):
        faults.append(f"{path.name}: the file is not a list of records")
        return []
    good = [r for r in data if isinstance(r, dict) and isinstance(r.get("id"), str)]
    if len(good) < len(data):
        faults.append(f"{path.name}: {len(data) - len(good)} records have no id")
    return good


def load(root: Path) -> Catalogue:
    """Read all files. A file with a wrong name and an id that is there two times are faults."""
    cat = Catalogue()
    for path in sorted((root / "catalogue").glob("*.yaml")):
        if path.stem not in AREAS:
            cat.faults.append(f"{path.name}: no area has the name {path.stem}")
        for record in _records(path, cat.faults):
            key = record["id"]
            if key in cat.works:
                cat.faults.append(f"{path.name}: {key}: the id is also in {cat.area[key]}.yaml")
            cat.works[key] = record
            cat.area[key] = path.stem
    for path in sorted((root / "people").glob("*.yaml")):
        for person in _records(path, cat.faults):
            key = person["id"]
            if key in cat.people:
                cat.faults.append(f"{path.name}: {key}: the person is there two times")
            if key[0] != path.stem:
                cat.faults.append(f"{path.name}: {key}: the person belongs in {key[0]}.yaml")
            cat.people[key] = person
    _read_wikidata(root / "people" / "wikidata.csv", cat)
    return cat


def _read_wikidata(path: Path, cat: Catalogue) -> None:
    """The copy of the years in Wikidata. It must have the same identifiers as the records of the people."""
    if not path.exists():
        return
    owner: dict[str, str] = {}
    with path.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            key, item = row["id"], row["wikidata"]
            if cat.people.get(key, {}).get("wikidata") != item:
                cat.faults.append(f"{path.name}: {key}: the record of the person does not have {item}")
            if item in owner:
                cat.faults.append(f"{path.name}: {key}: {owner[item]} has the same identifier {item}")
            owner[item] = key
            cat.elsewhere[key] = ([int(y) for y in row["born"].split()], [int(y) for y in row["died"].split()])


def _types(item: dict[str, Any], form: dict[str, type]) -> list[str]:
    faults = [f"unknown field {name}" for name in item if name not in form]
    for name, kind in form.items():
        if name in item and (not isinstance(item[name], kind) or (isinstance(item[name], bool) and kind is not bool)):
            faults.append(f"{name} must be {kind.__name__}")
        elif name in item and item[name] in ("", [], {}):
            faults.append(f"{name} is empty")
    return faults


def check_work(record: dict[str, Any], people: dict[str, dict[str, Any]]) -> list[str]:
    """The faults of one record."""
    faults = _types(record, RECORD)
    faults += [f"{name} is missing" for name in NEEDED if name not in record]
    if faults:
        return faults
    if not ID.fullmatch(record["id"]) or len(record["id"]) > 40:
        faults.append("the id must have small letters, digits and hyphens, 40 at most")
    if record["tier"] not in TIERS:
        faults.append(f"no tier {record['tier']}")
    if record["claim"] not in CODES:
        faults.append(f"no rights code {record['claim']}")
    if (record["claim"] == "O") != ("licence" in record):
        faults.append("the code O and the field licence must be there together")
    if not record["title"].get("orig") or set(record["title"]) - {"orig", "roman", "en", "vi"}:
        faults.append("title needs orig, and can have roman, en and vi")
    years = record["years"]
    if len(years) != 2 or not all(isinstance(y, int) for y in years) or years[0] > years[1]:
        faults.append("years must be the first and the last year")
    faults += [f"no language code {code}" for code in record["lang"] if not re.fullmatch(r"[a-z]{3}", str(code))]
    if record.get("basis", "not_renewed") not in BASES:
        faults.append(f"no basis {record['basis']}")
    if record.get("community", "needed") not in COMMUNITY:
        faults.append(f"no community state {record['community']}")
    edition = record.get("edition", {"year": 1})
    if not isinstance(edition.get("year"), int) and not edition.get("manuscript"):
        faults.append("edition needs a year or a manuscript")
    for entry in record.get("people", []):
        if not isinstance(entry, dict) or set(entry) != {"who", "role"}:
            faults.append("each entry of people needs who and role")
            continue
        if entry["who"] not in people:
            faults.append(f"no person {entry['who']}")
        if entry["role"] not in ROLES:
            faults.append(f"no role {entry['role']}")
    for source in record.get("sources", []):
        if not isinstance(source, dict) or not source.get("name") or not re.match(r"https?://\S+$", str(source.get("url"))):
            faults.append("each source needs a name and an address")
    return faults


def check_person(person: dict[str, Any]) -> list[str]:
    """The faults of one person."""
    faults = _types(person, PERSON)
    if "name" not in person:
        faults.append("name is missing")
    if faults:
        return faults
    if not ID.fullmatch(person["id"]):
        faults.append("the id must have small letters, digits and hyphens")
    if "born" in person and "died" in person and not 0 <= person["died"] - person["born"] <= 115:
        faults.append(f"a life from {person['born']} to {person['died']} is not possible")
    if "wikidata" in person and not re.fullmatch(r"Q[1-9]\d*", person["wikidata"]):
        faults.append(f"no Wikidata identifier {person['wikidata']}")
    return faults


def _dashes(value: Any) -> bool:
    return any(mark in str(value) for mark in "\u2013\u2014\u2026")


def check(root: Path) -> list[str]:
    """The faults of the catalogue and of the people."""
    cat = load(root)
    faults = list(cat.faults)
    for key, record in cat.works.items():
        where = f"{cat.area[key]}.yaml: {key}"
        faults += [f"{where}: {fault}" for fault in check_work(record, cat.people)]
        if _dashes(record):
            faults.append(f"{where}: a long dash or an ellipsis character")
    for key, person in cat.people.items():
        faults += [f"people: {key}: {fault}" for fault in check_person(person)]
    used = {entry["who"] for r in cat.works.values() for entry in r.get("people") or [] if isinstance(entry, dict) and "who" in entry}
    faults += [f"people: {key}: no record uses this person" for key in cat.people if key not in used]
    return faults
