"""The builder of the books. The tests with pandoc and Tectonic run where these tools are installed."""

import json
import shutil
import zipfile
import zlib

import pytest
import yaml
from test_text import FIGURE, LOG, ORIG, RECORD, WORK, english

from mcl import book, catalogue
from mcl.text import Block, source_hash, split_head

SECOND = ORIG.replace("section: 1", "section: 2")
NOTES = [{"at": "b1", "en": "The product of Euler, $x^2$.", "vi": "Tích Euler, $x^2$."}, {"at": "f1", "en": "Two.", "vi": "Hai."}]
ERRATA = [{"at": "f1", "page": 671, "printed": "$m$", "correct": "$n$", "why": "The sum is over $n$."}]
PERSON = {"name": "Bernhard Riemann"}


@pytest.fixture
def library(tmp_path):
    """A folder with one small work in two languages, and its catalogue."""
    folder = tmp_path / "works" / "e19" / "riemann-test"
    vietnamese = english().replace("lang: en", "lang: vi").replace("where $n$ takes all whole", "với mọi số nguyên $n$, *Ừ Ơ ệ*")
    for part, text in (("orig", ORIG), ("en", english()), ("vi", vietnamese)):
        (folder / part).mkdir(parents=True)
        (folder / part / "01-text.md").write_text(text, encoding="utf-8")
    (folder / "figures").mkdir()
    (folder / "figures" / "g1.svg").write_text(FIGURE, encoding="utf-8")
    work = WORK | {"state": {"orig": "checked", "en": "draft", "vi": "draft"}, "why": {"en": "First.", "vi": "Đầu tiên."}}
    for name, data in {"work": work, "log": LOG, "notes": NOTES, "errata": ERRATA}.items():
        (folder / f"{name}.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    cat = catalogue.Catalogue()
    cat.people["riemann"] = PERSON
    cat.works["riemann-test"] = RECORD | {"people": [{"who": "riemann", "role": "author"}], "date": "1859", "years": [1859, 1859]}
    cat.area["riemann-test"] = "e19"
    return tmp_path, cat


def first(library, part="en"):
    root, cat = library
    return next(b for b in book.books(root, cat) if b.part == part)


def test_all_languages_with_a_text_are_books(library):
    root, cat = library
    found = book.books(root, cat)
    assert [b.name for b in found] == ["riemann-test-orig", "riemann-test-en", "riemann-test-vi"]
    assert [b.lang for b in found] == ["de", "en", "vi"]
    assert book.books(root, cat, "other") == []


def test_a_section_has_its_notes_and_page_marks(library):
    one = first(library)
    title, text = book.section_text(one, one.folder / "en" / "01-text.md", "s01-", heading=True)
    assert title == "Ueber die Anzahl der Primzahlen"
    assert text.startswith("# Ueber die Anzahl der Primzahlen {#s01-top}")
    assert "[]{#s01-b1}[]{.pb n=671}Das Product" in text  # the page mark is not alone in a paragraph
    assert "*gleich*[^s01-1][[1](#s01-n1)]{#s01-r1 .note}[[2](#s01-n2)]{#s01-r2 .note}[$$" in text  # the formula stays in the paragraph
    assert "{#s01-f1}[]{#s01-b2}where" in text  # and no space comes after it
    assert "2.  []{#s01-n2}Two." in text


def test_a_page_mark_before_a_verse_stays_there(library):
    one = first(library, "orig")
    path = one.folder / "orig" / "01-text.md"
    path.write_text(path.read_text(encoding="utf-8").replace("[]{#v1}", "[]{.pb n=673}\n\n[]{#v1}"), encoding="utf-8")
    assert "| []{#s01-v1}[]{.pb n=673}Erste Zeile\n| Zweite Zeile" in book.section_text(one, path, "s01-", heading=True)[1]


def test_a_long_work_finds_the_notes_of_its_section(library):
    root, cat = library
    folder = root / "works" / "e19" / "riemann-test"
    (folder / "orig" / "02-more.md").write_text(SECOND, encoding="utf-8")
    (folder / "notes.yaml").write_text(yaml.safe_dump([{"at": "02/b1", "en": "Here.", "vi": "Ở đây."}]), encoding="utf-8")
    one = first((root, cat), "orig")
    assert "Here." not in book.section_text(one, folder / "orig" / "01-text.md", "", heading=False)[1]
    assert "Here." in book.section_text(one, folder / "orig" / "02-more.md", "", heading=False)[1]


def test_the_sections_of_a_long_work_are_in_their_order(library):
    root, cat = library
    folder = root / "works" / "e19" / "riemann-test"
    for number in (2, 3):
        (folder / "orig" / f"0{number}-more.md").write_text(ORIG.replace("section: 1", f"section: {number}"), encoding="utf-8")
    text = book.whole(first((root, cat), "orig"))
    assert [line.split("#")[-1] for line in text.split("\n") if line.startswith("# ")] == ["s01-top}", "s02-top}", "s03-top}", "about}"]
    assert text.index("{.state") < text.index("{#s02-top}")


def later(library):
    """A work whose second section has the note 2 of the author, because the source counts its notes through all sections."""
    root, cat = library
    folder = root / "works" / "e19" / "riemann-test"
    for path in folder.glob("*/01-text.md"):
        text = path.read_text(encoding="utf-8").replace("section: 1", "section: 2").replace("[^1]", "[^2]")
        (path.parent / "02-more.md").write_text(text, encoding="utf-8")
    return root, cat


def test_a_heading_has_the_number_of_the_first_note(library):
    text = book.whole(first(later(library), "orig"))
    assert "{#s01-top}" in text
    assert "{#s02-top data-first-note=2}" in text


def test_the_notes_of_the_author_have_their_numbers():
    web = '<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>'
    web += '<section id="footnotes" class="x">\n<hr />\n<ol>\n<li id="fn1">'
    assert "<sup>7</sup>" in book.number_notes(web, 7)
    assert '<ol start="7">\n<li id="fn1">' in book.number_notes(web, 7)
    epub = '<a href="#fn2" class="footnote-ref" id="fnref2" epub:type="noteref">2</a>'
    epub += '<aside epub:type="footnote" role="doc-footnote" id="fn2">\n<p>So.</p>'
    assert 'epub:type="noteref">8</a>' in book.number_notes(epub, 7)
    assert 'id="fn2">\n<p>8. So.</p>' in book.number_notes(epub, 7)


def test_the_state_stands_under_the_first_heading(library):
    lines = book.whole(first(library)).split("\n")
    assert lines[0].startswith("# ")
    assert lines[2:4] == ["::: {.state lang=en}", book.STATE["en"]["draft"]]


def test_the_page_about_the_text_names_the_source_and_the_maker(library):
    for part, words in (("en", "From the scan."), ("vi", "a model")):
        text = book.about(first(library, part))
        assert "Monatsberichte, 1859" in text
        assert words in text
        assert "$m$" in text


def test_the_place_of_an_error_is_a_page_or_a_sign():
    assert book.place("674", "Page") == "Page 674"
    assert book.place("xiv", "Page") == "Page xiv"
    assert book.place("I 2", "Page") == "I 2"


def test_the_notes_of_a_table_are_in_its_head():
    table = Block("table", "t1", "| a | b |\n| --- | --- |\n| 1 | 2 |", 1)
    assert book.block_text(table, "s01-", "[N]").split("\n")[0] == "|[]{#s01-t1} a | b[N] |"
    four = "".join(f"[[{i}](#n{i})]{{#r{i} .note}}" for i in range(1, 5))
    head = book.block_text(table, "s01-", four).split("\n")[0]
    assert head.startswith("|[]{#s01-t1} a | [b[[[1](#n1)]{#r1 .note}")
    assert head.endswith("[[[4](#n4)]{#r4 .note}]{.row}]{.stack} |")


def test_a_build_shows_all_its_faults(library, tmp_path, monkeypatch):
    def fail(one, out, version):
        raise book.BuildError(f"{one.name}: no")

    monkeypatch.setattr(book, "make_epub", fail)
    root, cat = library
    with pytest.raises(book.BuildError, match=r"(?s)riemann-test-en: no.*riemann-test-orig: no"):
        book.build(root, cat, tmp_path / "out", "v0.0.1", formats=("epub",))


def test_the_hash_of_the_sample_is_right():
    assert source_hash(split_head(ORIG)[1]) in english()


@pytest.mark.skipif(not shutil.which("pandoc"), reason="pandoc is not installed")
def test_web_pages_and_epub(library, tmp_path):
    root, cat = library
    made = book.build(root, cat, tmp_path / "out", "v0.0.1", formats=("web", "epub"))
    assert sorted(p.name for p in made) == ["math3-classics-web.zip"] + [f"riemann-test-{x}.epub" for x in ("en", "orig", "vi")]
    with zipfile.ZipFile(tmp_path / "out" / "math3-classics-web.zip") as pack:
        index = json.loads(pack.read("works.json"))
        page = pack.read("riemann-test/vi/01.html").decode()
        sides = [book.plain(pack.read(f"riemann-test/orig/{x}.html").decode()) for x in ("01", "01.vi", "about", "about.vi")]
    assert index["version"] == "v0.0.1"
    assert set(index["works"]["riemann-test"]["parts"]) == {"orig", "en", "vi"}
    assert "với mọi số nguyên" in book.plain(page)
    assert 'id="p672"' in page
    assert '<span class="math display">' in page
    assert '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200" width="300"' in page
    assert "tikz" not in page
    # The notes at an original are in the language of each side of the site.
    assert [("Two." in x, "Hai." in x) for x in sides[:2]] == [(True, False), (False, True)]
    assert sides[2] != sides[3]


@pytest.mark.skipif(not shutil.which("pandoc"), reason="pandoc is not installed")
def test_all_formats_keep_the_numbers_of_the_notes(library, tmp_path):
    one = first(later(library), "orig")
    book.make_web(one, tmp_path)
    page = (tmp_path / "web" / "riemann-test" / "orig" / "02.html").read_text(encoding="utf-8")
    assert "<sup>2</sup></a>" in page
    assert '<ol start="2">' in page
    with zipfile.ZipFile(book.make_epub(one, tmp_path, "v0.0.1")) as pack:
        assert pack.infolist()[0].filename == "mimetype"
        assert pack.infolist()[0].compress_type == zipfile.ZIP_STORED
        pages = [pack.read(name).decode() for name in pack.namelist() if "/ch" in name]
    assert ["1. Eine Note." in book.plain(p) for p in pages] == [True, False, False]
    assert ["2. Eine Note." in book.plain(p) for p in pages] == [False, True, False]
    latex = book.pandoc(one, "latex", book.whole(one), "--top-level-division=chapter")
    assert latex.count("\\setcounter{footnote}{1}") == 1
    assert latex.index("s02-top") < latex.index("\\setcounter{footnote}{1}")


def test_a_page_in_the_wrong_order_is_found():
    def page(drawing):
        return b"stream\n" + zlib.compress(drawing) + b"\nendstream"

    assert not book.disordered(page(b" q 1 0 0 1 72 720 cm q 0 g Q Q"))
    assert book.disordered(page(b" q 1 0 0 1 72 720 cm Q 0 g Q q"))
    assert not book.disordered(page(b"Q is a letter here") + b"stream\nnot packed\nendstream")


@pytest.mark.skipif(not shutil.which("tectonic"), reason="Tectonic is not installed")
def test_pdf(library, tmp_path):
    root, cat = library
    made = book.build(root, cat, tmp_path / "out", "v0.0.1", formats=("pdf",))
    assert len(made) == 3
    assert all(p.read_bytes().startswith(b"%PDF") for p in made)


@pytest.mark.skipif(not shutil.which("tectonic"), reason="Tectonic is not installed")
def test_pdf_with_a_page_mark_in_a_heading_and_notes_in_another_language(library, tmp_path):
    one = first(library, "orig")
    path = one.folder / "orig" / "01-text.md"
    path.write_text(
        path.read_text(encoding="utf-8").rstrip("\n") + "\n\n## Der []{.pb n=674}Beweis {#h9}\n\n[]{#b9} Ende.\n", encoding="utf-8"
    )
    assert book.make_pdf(one, tmp_path, "v0.0.1").read_bytes().startswith(b"%PDF")
    source = (tmp_path / "tex" / "riemann-test-orig" / "riemann-test-orig.tex").read_text(encoding="utf-8")
    assert "\\usepackage[english,german]{babel}" in source
    assert "\\begin{classicsnotes}\\begin{otherlanguage*}{english}" in source
    # The list of chapters of an EPUB has the words of the heading, without the number of the page.
    with zipfile.ZipFile(book.make_epub(one, tmp_path, "v0.0.1")) as pack:
        assert "Der Beweis</a>" in pack.read("EPUB/nav.xhtml").decode()
        assert "674" not in pack.read("EPUB/toc.ncx").decode()
