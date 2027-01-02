"""The glossary must name a place where the term and both translations stand."""

import pytest
import yaml

from mcl import glossary, text

HEAD = "---\nsection: 1\n---\n\n"
GOOD = {"term": "Primzahl", "en": "prime number", "vi": "số nguyên tố", "see": "riemann-test/b1", "seen": {"orig": "Primzahlen"}}


@pytest.fixture
def root(tmp_path):
    folder = tmp_path / "works" / "e19" / "riemann-test"
    words = {"orig": "Die *Primzahlen* $p$.", "en": "The prime numbers $p$.", "vi": "Các số nguyên\u0020tố $p$."}
    for part in text.PARTS:
        (folder / part).mkdir(parents=True)
        (folder / part / "01-text.md").write_text(f"{HEAD}[]{{#b1}} {words[part]}\n", encoding="utf-8")
    (folder / "work.yaml").write_text("id: riemann-test\n", encoding="utf-8")
    (tmp_path / "glossary").mkdir()
    return tmp_path


def write(root, *entries, lang="deu"):
    (root / "glossary" / f"{lang}.yaml").write_text(yaml.safe_dump(list(entries), allow_unicode=True), encoding="utf-8")
    return glossary.check(root)


def test_good_entry_has_no_faults(root):
    assert write(root, GOOD) == []
    page = glossary.page(root)
    assert "| Primzahl |  | prime number | số nguyên tố | [riemann-test/b1](../../works/e19/riemann-test/orig/01-text.md) |" in page


@pytest.mark.parametrize(
    ("change", "fault"),
    [
        ({"seen": None}, None),
        ({"en": "prime element"}, "in en does not have 'prime element'"),
        ({"vi": "số nguyên"}, None),
        ({"vi": "nguyên tử"}, "in vi does not have 'nguyên tử'"),
        ({"see": "riemann-test/b9"}, "no place riemann-test/b9 in orig"),
        ({"see": "nobody/b1"}, "no place nobody/b1"),
        ({"vi": ""}, "no vi"),
        ({"colour": "red"}, "unknown key colour"),
        ({"note": {"en": "A word."}}, "the note has no vi"),
        ({"term": "素数"}, "no roman"),
    ],
)
def test_entry(root, change, fault):
    faults = write(root, {**GOOD, **change})
    assert faults == [] if fault is None else any(fault in f for f in faults)


def test_same_pair_two_times(root):
    assert any("two times" in f for f in write(root, GOOD, GOOD))


def test_unknown_language(root):
    assert any("unknown language" in f for f in write(root, GOOD, lang="xyz"))


def test_marks_do_not_hide_a_word():
    assert glossary.plain("[]{.pb n=3}  وَالْجَبْرُ [x]{.doubt}[^1]") == "والجبر x"


def test_latin_letters_with_a_dot_need_no_roman(root):
    assert not any("no roman" in f for f in write(root, {**GOOD, "term": "ṣiliptum"}, lang="akk"))
