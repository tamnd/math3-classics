"""The check of the catalogue must find each fault that we put into good records."""

import copy

import pytest
import yaml

from mcl import catalogue, cli, lists

WORK = {
    "id": "riemann-primzahlen",
    "tier": "A",
    "title": {"orig": "Ueber die Anzahl der Primzahlen", "en": "On the number of primes"},
    "date": "1859",
    "years": [1859, 1859],
    "author": "Bernhard Riemann (1826 to 1866)",
    "people": [{"who": "bernhard-riemann", "role": "author"}],
    "lang": ["deu"],
    "why": "It connects the primes with the zeros of the zeta function.",
    "size": "10p",
    "pages": 10,
    "claim": "P",
    "sources": [{"name": "archive.org", "url": "https://archive.org/details/x"}],
    "group": "Number theory",
}
PERSON = {"id": "bernhard-riemann", "name": "Bernhard Riemann", "born": 1826, "died": 1866}


def write(root, works, people, area="e19"):
    for name, file, data in (("catalogue", area, works), ("people", "b", people)):
        (root / name).mkdir(exist_ok=True)
        (root / name / f"{file}.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")


def test_good_records_pass(tmp_path):
    write(tmp_path, [WORK], [PERSON])
    assert catalogue.check(tmp_path) == []
    assert cli.main(["--root", str(tmp_path), "catalogue", "check"]) == 0


@pytest.mark.parametrize(
    ("change", "fault"),
    [
        ({"id": "Riemann 1859"}, "the id must have small letters"),
        ({"tier": "D"}, "no tier D"),
        ({"claim": "X"}, "no rights code X"),
        ({"claim": "O"}, "the code O and the field licence"),
        ({"licence": "CC0-1.0"}, "the code O and the field licence"),
        ({"title": {"en": "On the number of primes"}}, "title needs orig"),
        ({"years": [1859]}, "years must be"),
        ({"years": [1859, 1826]}, "years must be"),
        ({"date": 1859}, "date must be str"),
        ({"lang": ["german"]}, "no language code german"),
        ({"why": ""}, "why is empty"),
        ({"basis": "old"}, "no basis old"),
        ({"community": "yes"}, "no community state yes"),
        ({"edition": {"note": "first print"}}, "edition needs a year or a manuscript"),
        ({"printed": "no"}, "printed must be bool"),
        ({"people": [{"who": "nobody", "role": "author"}]}, "no person nobody"),
        ({"people": [{"who": "bernhard-riemann", "role": "writer"}]}, "no role writer"),
        ({"people": [{"who": "bernhard-riemann"}]}, "needs who and role"),
        ({"sources": [{"name": "archive.org"}]}, "needs a name and an address"),
        ({"colour": "red"}, "unknown field colour"),
        ({"why": "Primes \u2014 and zeros."}, "a long dash"),
    ],
)
def test_finds_a_fault_in_a_work(tmp_path, change, fault):
    write(tmp_path, [copy.deepcopy(WORK) | change], [PERSON])
    faults = catalogue.check(tmp_path)
    assert any(fault in line for line in faults), faults


@pytest.mark.parametrize("name", catalogue.NEEDED)
def test_finds_a_missing_field(name):
    work = {k: v for k, v in WORK.items() if k != name}
    assert f"{name} is missing" in catalogue.check_work(work, {"bernhard-riemann": PERSON})


@pytest.mark.parametrize(
    ("change", "fault"),
    [
        ({"died": 1726}, "is not possible"),
        ({"died": 1966}, "is not possible"),
        ({"wikidata": "42299"}, "no Wikidata identifier"),
        ({"born": "1826"}, "born must be int"),
    ],
)
def test_finds_a_fault_in_a_person(change, fault):
    faults = catalogue.check_person(PERSON | change)
    assert any(fault in line for line in faults), faults


def test_finds_faults_between_files(tmp_path):
    write(tmp_path, [WORK, WORK], [PERSON, PERSON, {"id": "alan-turing", "name": "Alan Turing"}], area="old")
    faults = "\n".join(catalogue.check(tmp_path))
    for fault in ("no area has the name old", "the id is also in", "two times", "belongs in a.yaml", "no record uses this person"):
        assert fault in faults


def test_the_years_of_wikidata(tmp_path):
    write(tmp_path, [WORK], [PERSON | {"wikidata": "Q42299"}])
    table = tmp_path / "people" / "wikidata.csv"
    table.write_text("id,wikidata,born,died\nbernhard-riemann,Q42299,1826,1866\n", encoding="utf-8")
    assert catalogue.check(tmp_path) == []
    assert "| Bernhard Riemann |" not in lists.years_elsewhere(catalogue.load(tmp_path))
    table.write_text("id,wikidata,born,died\nbernhard-riemann,Q42299,1827 -5,1866\n", encoding="utf-8")
    assert "| 1826 to 1866 | 1827 or 5 BCE to 1866 |" in lists.years_elsewhere(catalogue.load(tmp_path))
    table.write_text("id,wikidata,born,died\nbernhard-riemann,Q1,1826,1866\n", encoding="utf-8")
    assert any("does not have Q1" in fault for fault in catalogue.check(tmp_path))


def test_two_people_cannot_have_one_identifier(tmp_path):
    other = {"id": "b-riemann", "name": "B. Riemann", "wikidata": "Q42299"}
    write(tmp_path, [WORK], [PERSON | {"wikidata": "Q42299"}, other])
    rows = "id,wikidata,born,died\nbernhard-riemann,Q42299,1826,1866\nb-riemann,Q42299,,\n"
    (tmp_path / "people" / "wikidata.csv").write_text(rows, encoding="utf-8")
    assert any("bernhard-riemann has the same identifier" in fault for fault in catalogue.check(tmp_path))
