"""The check of the texts must accept a good work and find each kind of fault."""

import pytest
import yaml

from mcl import catalogue, text

ORIG = """---
work: riemann-test
section: 1
title: Ueber die Anzahl der Primzahlen
lang: deu
---

## Erster Theil {#h1}

[]{.pb n=671}

[]{#b1} Das Product über alle Primzahlen $p$ ist *gleich*[^1]

$$
\\prod \\frac{1}{1-\\frac{1}{p^s}} = \\sum \\frac{1}{n^s}, \\tag{1}
$$ {#f1}

[]{#b2 .cont} wenn für $n$ alle ganzen []{.pb n=672} Zahlen gesetzt [werden]{.supplied}.

[]{#v1}
Erste Zeile
Zweite Zeile

[]{#t1}
| $a\\vert b$ | b |
|---|---|
| 1 | 2 |

[]{#g1}
![A circle](figures/g1.svg)

::: {.comm by="liu-hui"}

[]{#b3} Ein Commentar.

:::

[^1]: Eine Note.
"""
FIGURE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200">
<line x1="10" y1="10" x2="200" y2="100"/>
<polygon points="20,180 120,180 70,100" fill="#ddd"/>
<circle cx="200" cy="140" r="40" stroke-dasharray="4 3"/>
<path d="M 20 60 C 60 20 100 100 140 60 A 20 20 0 0 1 240 100"/>
<text x="70" y="95" text-anchor="middle" font-style="italic">A &amp; Ö</text>
</svg>
"""
WORK = {
    "id": "riemann-test",
    "title": {"orig": "Werk", "en": "Work", "vi": "Tác phẩm"},
    "edition": {"what": "Monatsberichte, 1859"},
    "route": "scan",
    "licence": "CC0-1.0",
    "state": {"orig": "checked", "en": "draft", "vi": "none"},
}
LOG = [
    {"date": "2027-01-01", "step": "transcribe", "part": "orig", "by": "a model", "kind": "model", "what": "From the scan."},
    {"date": "2027-01-01", "step": "compare", "part": "orig", "by": "a model", "kind": "model", "what": "A second reading."},
]
RECORD = {"id": "riemann-test", "lang": ["deu"]}


def english(orig=ORIG):
    digest = text.source_hash(text.split_head(orig)[1])
    head = f"lang: en\nsource_hash: {digest}\ntranslator: a model\n"
    return (
        orig.replace("lang: deu\n", head)
        .replace("wenn für $n$ alle ganzen", "where $n$ takes all whole")
        .replace("Ein Commentar", "A comment")
    )


def faults(tmp_path, orig=ORIG, en=None, work=WORK, log=LOG, drawing=FIGURE, **more):
    folder = tmp_path / "works" / "e19" / "riemann-test"
    for part, body in (("orig", orig), ("en", english() if en is None else en)):
        (folder / part).mkdir(parents=True)
        (folder / part / "01-text.md").write_text(body, encoding="utf-8")
    (folder / "figures").mkdir()
    (folder / "figures" / "g1.svg").write_text(drawing, encoding="utf-8")
    for name, data in {"work": work, "log": log, **more}.items():
        (folder / f"{name}.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    cat = catalogue.Catalogue()
    cat.works["riemann-test"], cat.area["riemann-test"] = RECORD, "e19"
    return text.check(tmp_path, cat)


def test_a_good_work_has_no_faults(tmp_path):
    note = [{"at": "b1", "en": "The product of Euler, $x^2$.", "vi": "Tích Euler, $x^2$."}]
    slip = [{"at": "f1", "printed": "$m$", "correct": "$n$", "why": "The sum is over $n$."}]
    assert faults(tmp_path, notes=note, errata=slip) == []


@pytest.mark.parametrize(
    ("old", "new", "fault"),
    [
        ("[]{#b1} ", "", "a block without a name"),
        ("{#b2 .cont}", "{#b1 .cont}", "is there twice"),
        ("{#b3}", "{#b1a}", "is out of order"),
        ("n=672", "n=670", "the page mark 670 is out of order"),
        ("{.supplied}", "{.invented}", "unknown mark .invented"),
        ("\\prod", "\\produkt", "unknown command \\produkt"),
        ("{1-\\frac{1}{p^s}}", "{1-\\frac{1}{p^s}", "the braces do not match"),
        ("[^1]: Eine Note.\n", "", "the footnote 1 has no text"),
        ("gleich*[^1]", "gleich*", "the footnote 1 has no mark"),
        ("## Erster Theil {", "## Ueber die Anzahl der Primzahlen {", "the heading h1 repeats the title"),
        ("Product über", "Product[^3] über", "the numbers of the footnotes are not in sequence"),
        ("| 1 | 2 |", "| 1 | 2 | 3 |", "the rows of the table have different lengths"),
        ("$p$ ist", "$p ist", "a formula has no second $"),
        ("$p$ ist *", "$p$\nist *", "broken into two lines"),
        ("\n:::\n\n[^1]", "\n[^1]", "::: is not closed"),
        ("g1.svg", "g2.svg", "no figure g2.svg"),
        ("![A circle](figures/g1.svg)", "A circle", "a figure needs ![Title]"),
        ("lang: deu", "lang: fra", "the language fra is not in the catalogue"),
        ("section: 1", "section: 2", "section is not 1"),
        ("$$ {#f1}", "$$", "a formula needs $$ on its own lines and a name"),
    ],
)
def test_faults_of_an_original(tmp_path, old, new, fault):
    assert old in ORIG
    assert any(fault in f for f in faults(tmp_path, orig=ORIG.replace(old, new)))


@pytest.mark.parametrize(
    ("old", "new", "fault"),
    [
        ("source_hash: ", "source_hash: 0", "the original changed after the translation"),
        ("[]{#b3} A comment.\n", "", "missing ['b3']"),
        ("\\frac{1}{n^s}", "\\frac{1}{n^2}", "the formula f1 is not the same"),
        ("where $n$", "where $m$", "the formulas inside b2 are not the same"),
        ("[]{.pb n=672} ", "", "the page marks are not the same"),
        ("gleich*[^1]", "gleich*", "the footnotes of b1 are not the same"),
        ("translator: a model\n", "", "no translator"),
    ],
)
def test_faults_of_a_translation(tmp_path, old, new, fault):
    assert old in english()
    assert any(fault in f for f in faults(tmp_path, en=english().replace(old, new)))


def test_words_inside_a_formula_can_be_translated(tmp_path):
    orig = ORIG.replace("\\tag{1}", "\\text{wo } n > 0")
    assert faults(tmp_path, orig=orig, en=english(orig).replace("\\text{wo }", "\\text{where }")) == []


@pytest.mark.parametrize(
    ("state", "log", "fault"),
    [
        ({"orig": "checked"}, LOG[:1], "the state checked of orig needs the step compare"),
        ({"orig": "read"}, LOG, "the state read of orig needs the step read"),
        ({"orig": "read"}, [*LOG, {**LOG[0], "step": "read"}], "only a person can read a text"),
        ({"orig": "perfect"}, LOG, "unknown state perfect"),
        ({"orig": "draft"}, [{"step": "transcribe"}], "no by, date"),
    ],
)
def test_a_state_needs_its_step(tmp_path, state, log, fault):
    assert any(fault in f for f in faults(tmp_path, work={**WORK, "state": state}, log=log))


def test_a_note_needs_a_block_and_both_languages(tmp_path):
    found = faults(tmp_path, notes=[{"at": "b9", "en": "Text"}])
    assert any("no block b9" in f for f in found) and any("no text in vi" in f for f in found)


def test_page_numbers_have_an_order():
    numbers = ["iv", "ix", "xl", "1", "12", "12r", "12v", "13"]
    assert sorted(numbers, key=text.page_order) == numbers


@pytest.mark.parametrize(
    ("old", "new", "fault"),
    [
        ("<circle ", "<image ", "<image> is not permitted"),
        ('r="40"', 'r="40" onclick="x"', "onclick is not permitted in <circle>"),
        ("#ddd", "red", "unknown colour red"),
        ("<svg ", "<!DOCTYPE svg><svg ", "no document type is permitted"),
        ('viewBox="0 0 300 200"', 'viewBox="0 0"', "a viewBox of four numbers"),
        ("</svg>", "", "no element found"),
    ],
)
def test_faults_of_a_figure(tmp_path, old, new, fault):
    assert old in FIGURE
    assert any(fault in f for f in faults(tmp_path, drawing=FIGURE.replace(old, new)))
