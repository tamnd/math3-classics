"""Words in other writing systems get a font, a language and a direction."""

import shutil

import pytest
import yaml
from test_text import FIGURE, LOG, RECORD, WORK

from mcl import book, catalogue, scripts
from mcl.text import source_hash

ARABIC = "وجدت الأعداد التي يحتاج إليها في حساب الجبر والمقابلة على ثلاثة ضروب وهي جذور وأموال وعدد مفرد لا ينسب إلى جذر ولا إلى مال."
SAMPLES = {
    "ara": (ARABIC, "كتاب الجبر"),
    "san": ("चतुरधिकं शतमष्टगुणं द्वाषष्टिस्तथा सहस्राणाम्।", "आर्यभटीयम्"),
    "lzh": ("凡算之法，先識其位，一從十橫，百立千僵，千十相望，萬百相當。", "孫子算經"),
    "nom": ("𤾓𢆥𥪝𡎝𠊛些，𡦂才𡦂命窖羅恄饒。", "𡦂喃"),
}
CODES = {"nom": ["lzh", "vie"]}
READING = "[Trăm năm trong cõi người ta]{.reading}"


@pytest.mark.parametrize(
    ("text", "want"),
    [
        ("the word مال means", "the word [مال]{.arab lang=ar dir=rtl} means"),
        ("حساب الجبر", "[حساب الجبر]{.arab lang=ar dir=rtl}"),
        ("the 九章 book", "the [九章]{.hani lang=zh-Hant} book"),
        ("ज्या, sine", "[ज्या]{.deva lang=sa}, sine"),
        ("$\\text{مال}$ and [x](九.md)", "$\\text{مال}$ and [x](九.md)"),
        ('[quam]{.ab o="ꝙ"} and ꝙ', '[quam]{.ab o="ꝙ"} and [ꝙ]{.abbr}'),
        ("[quod]{lang=lat}", "[quod]{lang=la}"),
        ("Ừ, ἀριθμός, 1;24,51,10", "Ừ, ἀριθμός, 1;24,51,10"),
    ],
)
def test_a_word_in_another_script_gets_a_span(text, want):
    assert scripts.mark(text) == want


def test_the_text_in_its_own_script_has_no_spans():
    assert scripts.mark("مال and 九", "arab") == "مال and [九]{.hani lang=zh-Hant}"
    assert scripts.used("مال and 九") == ["arab", "hani"]


@pytest.fixture(params=SAMPLES)
def library(tmp_path, request):
    """A small work in another script, with an English translation that quotes it."""
    lang = request.param
    text, title = SAMPLES[lang]
    folder = tmp_path / "works" / "e19" / "riemann-test"
    codes = CODES.get(lang, [lang])
    marked = f"{text}[]{{.pb n=2}} {text} [{title}]{{.doubt}} {text} [{title}]{{.supplied}} {text}"
    body = f"\n[]{{.pb n=1}}\n\n## {title} {{#h1}}\n\n[]{{#b1}} {' '.join([text] * 4)}\n\n[]{{#b2}} {marked}\n"
    body += f"\n[]{{#g1}}\n![A figure](figures/g1.svg)\n\n[]{{#b3}} {text}\n"
    english = (
        body.replace("[]{#b3} ", f"[]{{#b3}} {READING} ")
        .replace(title, f"On {title}")
        .replace(text, f"The source has *{title}* here, and the words go on to the end of the line.")
    )
    for part, content, more in (("orig", body, ""), ("en", english, f"translator: Claude\nsource_hash: {source_hash(body)}\n")):
        (folder / part).mkdir(parents=True)
        code = codes[-1] if part == "orig" else "en"
        (folder / part / "01-text.md").write_text(
            f"---\nwork: riemann-test\nsection: 1\ntitle: {title}\nlang: {code}\n{more}---\n{content}", encoding="utf-8"
        )
    (folder / "figures").mkdir()
    (folder / "figures" / "g1.svg").write_text(FIGURE.replace("A &amp; Ö", title), encoding="utf-8")
    notes = [{"at": "b1", "en": f"The word {title} is a title, and {title} again, and ꝙ.", "vi": f"Chữ {title}."}]
    work = WORK | {"title": {"orig": title, "en": title, "vi": title}, "state": {"orig": "draft", "en": "draft", "vi": "none"}}
    for name, data in {"work": work, "log": LOG, "notes": notes}.items():
        (folder / f"{name}.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    cat = catalogue.Catalogue()
    cat.works["riemann-test"] = RECORD | {"lang": codes, "people": [], "date": "1859", "years": [1859, 1859]}
    cat.area["riemann-test"] = "e19"
    return tmp_path, cat, lang


@pytest.mark.skipif(not shutil.which("pandoc"), reason="pandoc is not installed")
def test_the_page_has_the_language_and_the_direction(library, tmp_path):
    root, cat, lang = library
    book.build(root, cat, tmp_path / "out", "v0.0.1", formats=("web", "epub"))
    page = (tmp_path / "out" / "web" / "riemann-test" / "orig" / "01.html").read_text(encoding="utf-8")
    page = " ".join(page.split())
    assert ('dir="rtl"' in page) == (lang == "ara")
    assert ('lang="vi-Hani"' in page) == (lang == "nom")
    assert page.count('lang="en"') == 1  # our notes
    assert SAMPLES[lang][0] in page
    english = (tmp_path / "out" / "web" / "riemann-test" / "en" / "01.html").read_text(encoding="utf-8")
    assert '<span class="reading">Trăm năm trong cõi người ta</span>' in " ".join(english.split())


@pytest.mark.skipif(not shutil.which("tectonic"), reason="Tectonic is not installed")
def test_pdf_in_another_script(library, tmp_path):
    root, cat, _ = library
    if any(not f.exists() for f in scripts.font_files(["hani"]) + scripts.font_files(["hani"], nom=True)):
        pytest.skip("the Chinese font is not installed")
    assert len(book.build(root, cat, tmp_path / "out", "v0.0.1", formats=("pdf",))) == 2
