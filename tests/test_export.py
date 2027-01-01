"""The exported files must have each work, with the code that the gate gives."""

import csv
import json

import yaml

from mcl import cli

WORK = {
    "id": "riemann-primzahlen",
    "tier": "A",
    "title": {"orig": "Ueber die Anzahl der Primzahlen", "en": "On the number of primes"},
    "date": "1859",
    "years": [1859, 1859],
    "author": "Bernhard Riemann, a man of Göttingen",
    "people": [{"who": "bernhard-riemann", "role": "author"}],
    "lang": ["deu"],
    "why": "It connects the primes with the zeros of the zeta function.",
    "size": "10p",
    "claim": "P",
    "sources": [{"name": "archive.org", "url": "https://archive.org/details/x"}],
    "group": "Number theory",
}
OTHER = WORK | {"id": "unknown", "people": [{"who": "b-nobody", "role": "author"}], "years": [1900, 1900], "sources": []}


def test_json_and_csv_have_each_work(tmp_path):
    people = [{"id": "bernhard-riemann", "name": "Bernhard Riemann", "died": 1866}, {"id": "b-nobody", "name": "B. Nobody"}]
    for name, content in (("catalogue/e19.yaml", [WORK, OTHER]), ("people/b.yaml", people)):
        (tmp_path / name).parent.mkdir()
        (tmp_path / name).write_text(yaml.safe_dump(content), encoding="utf-8")
    out = tmp_path / "dist"
    assert cli.main(["--root", str(tmp_path), "export", "--year", "2027", "--out", str(out), "--version", "v0.0.1"]) == 0

    content = json.loads((out / "math3-classics-catalogue-v0.0.1.json").read_text(encoding="utf-8"))
    assert [w["rights"]["code"] for w in content["works"]] == ["P", "?"]
    assert content["works"][1]["rights"]["missing"] == ["the year of death of B. Nobody"]
    assert len(content["people"]) == 2

    with (out / "math3-classics-catalogue-v0.0.1.csv").open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    assert rows[0]["author"] == "Bernhard Riemann, a man of Göttingen"
    assert rows[0]["rights"] == "P"
    assert rows[1]["source"] == ""
