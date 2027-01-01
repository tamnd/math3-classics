"""The gate must give the code that the law gives, and stop a text when a fact is wrong or missing."""

import pytest
import yaml

from mcl import catalogue, cli, gate, lists

PEOPLE = {
    "old": {"id": "old", "name": "Old Author", "born": 1826, "died": 1866},
    "in-1956": {"id": "in-1956", "name": "Died in 1956", "died": 1956},
    "in-1957": {"id": "in-1957", "name": "Died in 1957", "died": 1957},
    "nobody-knows": {"id": "nobody-knows", "name": "Nobody Knows"},
    "scribe": {"id": "scribe", "name": "Scribe", "active": "c. 1550 BCE"},
}


def record(year=1900, *people, last=None, **more):
    return {
        "id": "work",
        "tier": "A",
        "title": {"orig": "Werk", "en": "Work"},
        "date": str(year),
        "years": [year, last or year],
        "author": "Somebody",
        "people": [{"who": who, "role": role} for who, role in people],
        "lang": ["deu"],
        "why": "It is a test.",
        "size": "1p",
        "claim": "P",
        "group": "Tests",
        **more,
    }


AUTHOR = ("in-1956", "author")


@pytest.mark.parametrize(
    ("work", "code"),
    [
        (record(1900, AUTHOR), "P"),
        (record(1931, AUTHOR), "P"),
        (record(1932, AUTHOR), "L"),
        (record(1900, ("in-1957", "author")), "U"),
        (record(1932, ("in-1957", "author")), "C"),
        (record(1900, AUTHOR, ("in-1957", "translator")), "U"),
        (record(1900, AUTHOR, ("in-1957", "related")), "P"),
        (record(1900, ("nobody-knows", "author")), "?"),
        (record(1950, ("nobody-knows", "author")), "C"),
        (record(1870, ("nobody-knows", "author")), "P"),
        (record(1900), "?"),
        (record(1950, AUTHOR, basis="not_renewed"), "P"),
        (record(1964, AUTHOR, basis="not_renewed"), "L"),
        (record(1970, ("in-1957", "author"), basis="us_government"), "U"),
        (record(2010, ("in-1957", "author"), licence="CC-BY-4.0"), "O"),
        (record(-300, ("old", "editor")), "?"),
        (record(-300, ("old", "editor"), edition={"year": 1860}), "P"),
        (record(-300, edition={"year": 1900}), "?"),
        (record(-300, ("in-1957", "editor"), edition={"year": 1900}), "U"),
        (record(1819, ("old", "author"), edition={"manuscript": "Paris"}), "P"),
        (record(1940, ("in-1957", "author"), edition={"manuscript": "Paris"}), "C"),
        (record(1666, ("old", "author"), printed=False), "?"),
        (record(-1550, ("scribe", "author"), ("in-1956", "editor"), edition={"year": 1929}), "P"),
        (record(1900, ("in-1956", "editor"), last=1910), "P"),
    ],
)
def test_codes_in_2027(work, code):
    result = gate.gate(work, PEOPLE, 2027)
    assert result.code == code, result
    assert bool(result.missing) == (code == "?")


def test_each_january_moves_the_limits():
    assert gate.gate(record(1900, ("in-1957", "author")), PEOPLE, 2028).code == "P"
    assert gate.gate(record(1932, AUTHOR), PEOPLE, 2028).code == "P"
    assert gate.gate(record(1931, AUTHOR), PEOPLE, 2026).code == "C"


def test_an_editor_who_was_not_born_shows_a_later_print():
    people = PEOPLE | {"late": {"id": "late", "name": "Late", "born": 1880, "died": 1940}}
    assert gate.gate(record(1500, ("late", "editor")), people, 2027).missing == ["the year of the edition that we read from"]


def test_the_words_for_a_time_of_work():
    assert gate.last_active({"active": "9th century"}) == 900
    assert gate.last_active({"active": "c. 830"}) == 830
    assert gate.last_active({"active": "3rd century BCE"}) == 0
    assert gate.last_active({}) is None


def library(root, work, area="e19", folder="works/e19/work"):
    used = {e["who"] for e in work["people"]}
    for name, data in ((f"catalogue/{area}.yaml", [work]), ("people/o.yaml", [PEOPLE[w] for w in used])):
        (root / name).parent.mkdir(exist_ok=True)
        (root / name).write_text(yaml.safe_dump(data), encoding="utf-8")
    (root / folder).mkdir(parents=True)
    assert cli.main(["--root", str(root), "lists", "--year", "2027"]) == 0
    return cli.main(["--root", str(root), "gate", "--year", "2027"])


def test_a_free_text_passes(tmp_path):
    assert library(tmp_path, record(1859, ("old", "author"))) == 0


@pytest.mark.parametrize(
    ("work", "words"),
    [
        (record(1900, ("in-1957", "author")), "the code is U"),
        (record(1900, ("nobody-knows", "author")), "the year of death of Nobody Knows"),
        (record(1900, ("old", "author"), claim="?"), "the research gave ?"),
        (record(1900, ("old", "author"), community="asked"), "the community did not agree"),
        (record(1950, ("old", "author"), basis="not_renewed"), "no title_search"),
    ],
)
def test_a_text_that_is_not_free_stops(tmp_path, capsys, work, words):
    assert library(tmp_path, work) == 1
    assert words in capsys.readouterr().out


def test_a_text_in_a_wrong_folder_stops(tmp_path, capsys):
    assert library(tmp_path, record(1859, ("old", "author")), folder="works/e20/work") == 1
    assert "the record is in the area e19" in capsys.readouterr().out
    (tmp_path / "works/e19/other").mkdir(parents=True)
    cli.main(["--root", str(tmp_path), "gate"])
    assert "no record in the catalogue" in capsys.readouterr().out


def test_old_lists_stop(tmp_path):
    library(tmp_path, record(1859, ("old", "author")))
    path = tmp_path / "docs/lists/free-tier-a.md"
    path.write_text(path.read_text(encoding="utf-8") + "x", encoding="utf-8")
    assert len(lists.check(tmp_path, catalogue.load(tmp_path))) == 1


def test_status_counts(tmp_path, capsys):
    library(tmp_path, record(1859, ("old", "author")))
    assert cli.main(["--root", str(tmp_path), "status", "--year", "2027"]) == 0
    out = capsys.readouterr().out
    assert "| `e19` | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |" in out
    assert "1 works, 1 people, 1 texts" in out
