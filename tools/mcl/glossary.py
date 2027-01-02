"""The glossary: for each language of a source, its terms with the English and the Vietnamese words that our translations use."""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Any

from mcl.text import load_yaml, parse, sections, works

LANGUAGES = {
    "akk": "Akkadian",
    "ara": "Arabic",
    "deu": "German",
    "fra": "French",
    "grc": "Greek",
    "lat": "Latin",
    "lzh": "Classical Chinese",
    "san": "Sanskrit",
    "vec": "Venetian",
    "vie": "Vietnamese in Nôm",
}
KEYS = {"term", "roman", "en", "vi", "see", "seen", "note"}
# The vowel signs of Arabic, the marks of emphasis, and the names of blocks are not part of a word.
IGNORED = re.compile("[\u064b-\u0652*]|\\[\\]\\{[^}]*\\}|\\[\\^[^\\]]*\\]")


def plain(text: str) -> str:
    """The words of a block in a form that is easy to compare."""
    words = re.sub(r"\[([^\]]*)\]\{[^}]*\}", r"\1", IGNORED.sub("", text))
    return " ".join(unicodedata.normalize("NFC", words).casefold().split())


def load(root: Path) -> dict[str, list[dict[str, Any]]]:
    return {path.stem: load_yaml(path) or [] for path in sorted((root / "glossary").glob("*.yaml"))}


def find(folder: Path, place: str) -> tuple[Path, str] | None:
    """The section file and the name of the block for an address such as `02/b3`, or `b3` in a work with one section."""
    number, _, name = place.rpartition("/")
    found = [p for p in sections(folder, "orig") if not number or p.name.split("-")[0] == number]
    return (found[0], name) if len(found) == 1 else None


def check_entry(entry: dict[str, Any], folders: dict[str, Path], at: str) -> list[str]:
    """The term stands in the block that the entry names, and both translations of this block have our words."""
    missing = [key for key in ("term", "en", "vi", "see") if not entry.get(key)]
    if missing:
        return [f"{at}: no {', '.join(missing)}"]
    faults = [f"{at}: unknown key {key}" for key in sorted(set(entry) - KEYS)]
    if not entry["term"].isascii() and not entry.get("roman") and not re.match(r"[A-Za-zÀ-ɏḀ-ỿ]", entry["term"]):
        faults.append(f"{at}: no roman, the term in Latin letters")
    faults += [f"{at}: the note has no {lang}" for lang in ("en", "vi") if entry.get("note") and not entry["note"].get(lang)]
    work, _, place = entry["see"].partition("/")
    spot = find(folders[work], place) if work in folders else None
    if not spot:
        return [*faults, f"{at}: no place {entry['see']}"]
    section, name = spot
    for part, key in (("orig", "term"), ("en", "en"), ("vi", "vi")):
        path = folders[work] / part / section.name
        block = next((b for b in parse(path, at).blocks if b.name == name), None) if path.exists() else None
        if block is None:
            faults.append(f"{at}: no place {entry['see']} in {part}")
            continue
        words = (entry.get("seen") or {}).get(part) or entry[key]
        if plain(words) not in plain(block.text):
            faults.append(f"{at}: {entry['see']} in {part} does not have {words!r}")
    return faults


def check(root: Path) -> list[str]:
    folders = {folder.name: folder for folder in works(root)}
    faults: list[str] = []
    for lang, entries in load(root).items():
        if lang not in LANGUAGES:
            faults.append(f"glossary/{lang}.yaml: unknown language")
        seen: set[tuple[str, str]] = set()
        for entry in entries:
            at = f"glossary/{lang}.yaml: {entry.get('term')}"
            faults += check_entry(entry, folders, at)
            pair = (str(entry.get("term")), str(entry.get("en")))
            if pair in seen:
                faults.append(f"{at}: this pair of words is there two times")
            seen.add(pair)
    return faults


def page(root: Path) -> str:
    """The glossary as one document."""
    folders = {folder.name: folder for folder in works(root)}
    total = load(root)
    lines = ["# Glossary", "", "The command `mcl lists` made this file from the files in `glossary`. Do not change it by hand.", ""]
    lines.append(
        "Each row gives the words that our translations use for a term, and a block of a text where a program found all three. "
        "An old term can mean something else in another work, so the row is a help and not a rule."
    )
    for lang, entries in total.items():
        lines += ["", f"## {LANGUAGES[lang]}", "", "| Term | In Latin letters | English | Vietnamese | See | Note |"]
        lines.append("| --- | --- | --- | --- | --- | --- |")
        for entry in entries:
            work, _, place = entry["see"].partition("/")
            spot = find(folders[work], place) if work in folders else None
            link = f"[{entry['see']}](../../{spot[0].relative_to(root).as_posix()})" if spot else entry["see"]
            cells = [entry["term"], entry.get("roman") or "", entry["en"], entry["vi"], link, (entry.get("note") or {}).get("en") or ""]
            lines.append("| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |")
    return "\n".join(lines) + "\n"
