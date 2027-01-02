"""Planted errors must be real errors at known places, and the score must count only the right places."""

import pytest
import yaml
from test_text import FIGURE, ORIG

from mcl import plant
from mcl.text import Block, parse, split_head


@pytest.fixture
def folder(tmp_path):
    place = tmp_path / "riemann-test"
    (place / "orig").mkdir(parents=True)
    (place / "orig" / "01-text.md").write_text(ORIG, encoding="utf-8")
    (place / "figures").mkdir()
    (place / "figures" / "g1.svg").write_text(FIGURE, encoding="utf-8")
    return place


@pytest.mark.parametrize("seed", range(20))
def test_each_error_is_in_the_copy_and_the_format_stays_good(folder, tmp_path, seed):
    copy, key = plant.write(folder, "orig", 4, seed, tmp_path / "out")
    errors = yaml.safe_load(key.read_text(encoding="utf-8"))["errors"]
    assert len({e["at"] for e in errors}) == len(errors) == 4
    section = parse(copy / "01-text.md", "01-text.md")
    assert section.faults == []
    blocks = {b.name: b.text for b in section.blocks}
    before = {b.name: b.text for b in parse(folder / "orig" / "01-text.md", "01-text.md").blocks}
    for e in errors:
        text = blocks[e["at"]]
        assert text[e["start"] : e["end"]] == e["now"]
        assert text[: e["start"]] + e["was"] + text[e["end"] :] == before[e["at"]]
    assert split_head((copy / "01-text.md").read_text(encoding="utf-8"))[0]["title"] == "Ueber die Anzahl der Primzahlen"


def test_the_same_seed_gives_the_same_errors(folder):
    assert plant.plant(folder, "orig", 4, 7) == plant.plant(folder, "orig", 4, 7)


def test_the_marks_of_the_format_are_not_changed():
    block = Block("prose", "b1", "[werden]{.supplied} $\\sin x$ []{.pb n=17}[^1]", 1)
    for changes in plant.candidates(block).values():
        for c in changes:
            text = block.text[: c.start] + c.now + block.text[c.end :]
            assert "]{.supplied}" in text and "[]{.pb n=17}[^1]" in text
            assert "\\sin" in text or "\\cos" in text


def test_the_scripts_without_spaces_have_errors_too():
    assert {"letter", "order"} <= set(
        plant.candidates(Block("prose", "b1", "今有人共買物", 1)) | plant.candidates(Block("prose", "b2", "二日", 1))
    )
    assert "letter" in plant.candidates(Block("prose", "b1", "العدد", 1)) or "letter" in plant.candidates(
        Block("prose", "b1", "المقابلة", 1)
    )


def test_the_score_needs_the_right_place(tmp_path):
    copy, key, report = tmp_path / "copy", tmp_path / "key.yaml", tmp_path / "report.yaml"
    copy.mkdir()
    (copy / "01-text.md").write_text(
        "---\nwork: x\n---\n\n[]{#b1} wenn für alle Zahlen gesetzt\n\n[]{#b2} ein Wort und ein Wort\n", encoding="utf-8"
    )
    errors = [
        {"section": "01-text.md", "at": "b1", "kind": "lost word", "was": "nicht ", "now": "", "start": 9, "end": 9},
        {"section": "01-text.md", "at": "b2", "kind": "letter", "was": "d", "now": "b", "start": 11, "end": 12},
    ]
    key.write_text(yaml.safe_dump({"errors": errors}), encoding="utf-8")

    def score(*entries):
        report.write_text(yaml.safe_dump([{"at": at, "text": text} for at, text in entries]), encoding="utf-8")
        result = plant.score(copy, key, report)
        return result["found"], len(result["other"])

    assert score(("b1", "für alle"), ("01/b2", "und")) == (2, 0)
    assert score(("b1", "für"), ("b1", "Zahlen gesetzt"), ("b2", "ein Wort")) == (0, 3)
    assert score(("b1", "für  alle"), ("b1", "wenn für alle")) == (1, 0)
    assert score() == (0, 0)

    (copy / "01-text.md").write_text("---\nwork: x\n---\n\n[]{#b1} लब्धं द्विगुणेन । वर्गात् मूलं\n", encoding="utf-8")
    at = "लब्धं द्विगुणेन । वर्गात् मूलं".index("।")
    errors = [{"section": "01-text.md", "at": "b1", "kind": "lost word", "was": "वर्गमूलेन ", "now": "", "start": at, "end": at}]
    key.write_text(yaml.safe_dump({"errors": errors}), encoding="utf-8")
    assert score(("b1", "लब्धं द्विगुणेन")) == (1, 0)
    assert score(("b1", "लब्धं")) == (0, 1)
    assert score(("b1", "वर्गात् मूलं")) == (0, 1)


def test_the_address_of_a_footnote_can_have_its_block(tmp_path):
    copy, key, report = tmp_path / "copy", tmp_path / "key.yaml", tmp_path / "report.yaml"
    copy.mkdir()
    (copy / "11-text.md").write_text("---\nwork: x\n---\n\n[]{#b9} Satz[^45].\n\n[^45]: da es die Teiler\n", encoding="utf-8")
    error = {"section": "11-text.md", "at": "45", "kind": "negation", "was": "nur ", "now": "", "start": 6, "end": 6}
    key.write_text(yaml.safe_dump({"errors": [error]}), encoding="utf-8")
    for at, found in (("11/45", 1), ("11/b9 (footnote 45)", 1), ("11/b9 (note 45)", 1), ("11/b9 (footnote 44)", 0), ("11/b9", 0)):
        report.write_text(yaml.safe_dump([{"at": at, "text": "es die"}]), encoding="utf-8")
        assert plant.score(copy, key, report)["found"] == found, at


def test_a_part_of_a_divided_word_is_not_a_word():
    block = Block("prose", "b1", "de mi\u00adlio\u00adne fia", 1)
    places = [(c.kind, block.text[c.start : c.end]) for c in plant.candidates(block).get("negation", [])]
    assert places == []
    assert all(block.text[c.start : c.end] != "ne " for c in plant.candidates(block).get("lost word", []))
    assert all(block.text[c.start : c.end] != "ne fia" for c in plant.candidates(block).get("order", []))


def test_the_vowel_signs_of_a_script_are_part_of_the_word():
    text = "वर्गस्त्रिपूर्वगुणितः शोध्यः प्रथमाद् घनश्च"
    changes = plant.candidates(Block("verse", "v1", text, 1))
    lost = [text[c.start : c.end] for c in changes["lost word"]]
    assert lost == [word + " " for word in text.split(" ")[:-1]]
    assert all(c.now.split(" ") == text[c.start : c.end].split(" ")[::-1] for c in changes["order"])
    assert {word for c in changes["order"] for word in c.now.split(" ")} <= set(text.split(" "))


@pytest.mark.parametrize(
    ("text", "start", "report", "found"),
    [
        ("\\text{resto.} 5", 6, "resto.", 1),  # the first word of a formula text is lost
        ("| a | resto |", 6, "resto", 1),  # the first word of a cell is lost
        ("resto fia", 0, "resto", 1),  # the first word of a block is lost
        ("नित्यं द्विगुणेन । वर्गात्", 17, "द्विगुणेन", 1),  # the last word of a half verse is lost
        ("questo resto", 7, "resto", 0),  # a word stands to the left, so the report must have it
        ("questo. resto", 8, "resto", 0),
    ],
)
def test_a_lost_word_at_an_edge_needs_one_side_only(text, start, report, found):
    assert plant.around(text, start, text.index(report), text.index(report) + len(report)) == bool(found)


def test_a_new_line_between_chinese_characters_does_not_count():
    assert list(plant.spans("荅曰\n兎一十二", "荅曰兎一十二")) == [(0, 7)]
    assert not list(plant.spans("荅曰\n兎一十二", "荅曰雉一十二"))
    assert not list(plant.spans("due parti", "dueparti"))
