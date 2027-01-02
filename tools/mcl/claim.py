"""Look for an open edition of a work in other projects, before anybody starts a text."""

from __future__ import annotations

import json
import re
import unicodedata
import urllib.parse
import urllib.request
from collections.abc import Callable
from typing import Any

from mcl.catalogue import Catalogue

AGENT = "classics-catalogue/0.1"
GITHUB = "https://api.github.com"
EDITIONS = "KokunoYumeto"  # one repository for each author or work
MASTERS = "Davidwiskundige/readthemasters"  # one folder for each work
# The Wikisource of each language. The common one has the languages without their own.
WIKISOURCE = {
    "ara": "ar", "deu": "de", "eng": "en", "fra": "fr", "grc": "el", "heb": "he", "ita": "it", "lat": "la", "lzh": "zh",
    "nld": "nl", "por": "pt", "rus": "ru", "san": "sa", "spa": "es", "vec": "vec", "vie": "vi",
}  # fmt: skip
SMALL = {"about", "after", "against", "books", "letters", "other", "their", "these", "theory", "works"}
Fetch = Callable[[str], Any]


def fetch(url: str) -> Any:
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})  # noqa: S310
    with urllib.request.urlopen(request, timeout=30) as answer:  # noqa: S310
        return json.load(answer)


def plain(text: str) -> str:
    """Small letters without accents, so that Poincaré and poincare are the same."""
    letters = unicodedata.normalize("NFKD", text.casefold())
    return re.sub(r"[^\w]+", " ", "".join(c for c in letters if not unicodedata.combining(c))).strip()


def words(record: dict[str, Any], cat: Catalogue) -> tuple[set[str], set[str]]:
    """The family names of the authors, and the long words of the titles."""
    who = [cat.people[p["who"]]["name"] for p in record.get("people", []) if p["role"] == "author" and p["who"] in cat.people]
    # In East Asia and in Vietnam the family name comes first.
    place = 0 if cat.area[record["id"]] in ("eas", "vnm") else -1
    names = {plain(name).split()[place] for name in who}
    titles = " ".join(str(title) for title in record["title"].values())
    return names, {word for word in plain(titles).split() if len(word) > 4 and word not in SMALL} - names


def hits(names: set[str], title: set[str], places: list[tuple[str, str]]) -> list[tuple[int, str, str]]:
    """The places with a name of an author or with two words of the title. The best place comes first."""
    found = []
    for text, link in places:
        there = plain(text).split()
        by_name = len(names & set(there))
        by_title = len(title & set(there))
        if by_name or by_title >= min(2, len(title) or 2):
            found.append((3 * by_name + by_title, text, link))
    return sorted(found, key=lambda hit: -hit[0])


def places(get: Fetch) -> dict[str, list[tuple[str, str]]]:
    """All editions of the two projects, each with its words and its address."""
    editions: list[tuple[str, str]] = []
    for page in range(1, 10):
        part = get(f"{GITHUB}/users/{EDITIONS}/repos?per_page=100&page={page}")
        editions += [(f"{r['name']}: {r['description'] or 'no description'}", r["html_url"]) for r in part]
        if len(part) < 100:
            break
    corpus = [(r["name"], r["html_url"]) for r in get(f"{GITHUB}/repos/{MASTERS}/contents/corpus") if r["type"] == "dir"]
    return {EDITIONS: editions, "ReadTheMasters": corpus}


def wikisource(record: dict[str, Any], names: set[str], get: Fetch) -> list[tuple[str, str]]:
    """The first five pages that the search of Wikisource gives for the original title."""
    site = WIKISOURCE.get(record["lang"][0])
    host = f"{site}.wikisource.org" if site else "wikisource.org"
    title = re.split(r"[;,.*]", record["title"]["orig"].strip("*"))[0]
    query = {"action": "query", "list": "search", "format": "json", "srlimit": 5, "srsearch": " ".join([title, *sorted(names)])}
    answer = get(f"https://{host}/w/api.php?{urllib.parse.urlencode(query)}")
    pages = [page["title"] for page in answer.get("query", {}).get("search", [])]
    return [(page, f"https://{host}/wiki/{urllib.parse.quote(page.replace(' ', '_'))}") for page in pages]


def look(key: str, cat: Catalogue, get: Fetch = fetch) -> list[str]:
    """The lines of the report. A project that does not answer is named, because silence would look like a free work."""
    record = cat.works[key]
    names, title = words(record, cat)
    lines = [f"{key}: {record['title']['orig']}, {record['author']}"]
    lines += [f"  in the catalogue: {source['name']}, {source['url']}" for source in record.get("sources", [])]
    found = 0
    try:
        for project, editions in places(get).items():
            best = hits(names, title, editions)
            found += len(best)
            lines += [f"  {project}: {text[:160]}, {link}" for _, text, link in best[:12]] or [f"  {project}: nothing"]
    except OSError as error:
        lines.append(f"  GitHub did not answer, so look there by hand: {error}")
    try:
        pages = wikisource(record, names, get)
        found += len(pages)
        lines += [f"  Wikisource: {text}, {link}" for text, link in pages] or ["  Wikisource: nothing"]
    except OSError as error:
        lines.append(f"  Wikisource did not answer, so look there by hand: {error}")
    lines.append(f"{found} places. The program compares names and words only, so open each place and read its licence.")
    return lines
