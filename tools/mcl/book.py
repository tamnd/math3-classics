"""Build the books: web pages, an EPUB and a PDF for each work and language, with the state of the text at the top."""

from __future__ import annotations

import html
import json
import re
import shutil
import subprocess
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

from mcl import figure, scripts
from mcl.catalogue import Catalogue
from mcl.text import FOOTNOTE, PARTS, Block, Section, load_yaml, parse, sections, works
from mcl.words import LANGUAGE, SHORT, STATE, STEP, WORDS

DATA = Path(__file__).parent / "data"
SITE = "https://github.com/tamnd/math3-classics"
BABEL = {
    "deu": "german",
    "lat": "latin",
    "fra": "french",
    "ita": "italian",
    "vec": "italian",
    "en": "english",
    "vi": "vietnamese",
    "eng": "english",
}
NOTE_MARK = re.compile(r"\[\[\d+\]\([^)]*\)\]\{[^}]*\.note\}")
FORMATS = ("web", "epub", "pdf")
# pandoc has no words of its own for Sanskrit and Classical Chinese. The books do not use these words.
TRANSLATIONS = re.compile(r"\[WARNING\] (Could not load translations for \S+\s+\S+\.yaml|The term \S+ has no translation defined\.)")
MAKERS = {"author", "attributed"}
NUMBER = re.compile(r"\d|[ivxlc]+\b")  # 674, 12r, 138 and 139, xiv


class BuildError(Exception):
    """A tool failed, or it printed a warning that a reader would see in the book."""


@dataclass
class Book:
    """One work in one language."""

    folder: Path
    part: str
    work: dict[str, Any]
    record: dict[str, Any]
    people: list[str]
    notes: list[dict[str, Any]] = field(default_factory=list)
    words: str = "en"  # the language of our words around an original

    @property
    def id(self) -> str:
        return self.folder.name

    @property
    def name(self) -> str:
        return f"{self.id}-{self.part}"

    @property
    def frame(self) -> str:
        """The language of the words around the text."""
        return self.words if self.part == "orig" else self.part

    @property
    def lang(self) -> str:
        code = self.record["lang"][0]
        return self.part if self.part != "orig" else SHORT.get(code, code)

    @property
    def script(self) -> str | None:
        """The script of the text, if it is not the Latin, the Greek or the Cyrillic one."""
        return scripts.OF_LANGUAGE.get(self.record["lang"][0]) if self.part == "orig" else None

    @property
    def nom(self) -> bool:
        """A work in Hán and Nôm. It needs the characters that were made in Vietnam."""
        return {"lzh", "vie"} <= set(self.record["lang"])

    @property
    def title(self) -> str:
        return self.work["title"][self.part]

    @property
    def state(self) -> str:
        return self.work["state"].get(self.part, "none")


def books(root: Path, cat: Catalogue, only: str | None = None) -> list[Book]:
    """All books that have a text."""
    found = []
    for folder in works(root):
        if only and folder.name != only:
            continue
        work, record = load_yaml(folder / "work.yaml"), cat.works[folder.name]
        people = [cat.people[e["who"]]["name"] for e in record.get("people", []) if e["role"] in MAKERS]
        notes = load_yaml(folder / "notes.yaml") or []
        found += [
            Book(folder, part, work, record, people, notes)
            for part in PARTS
            if work["state"].get(part, "none") != "none" and sections(folder, part)
        ]
    return found


def block_text(block: Block, prefix: str, marks: str) -> str:
    """A block as Markdown for pandoc, with the numbers of our notes at its end."""
    anchor = f"[]{{#{prefix}{block.name}}}" if block.name else ""
    text = FOOTNOTE.sub(rf"[^{prefix}\1]", block.text)
    if block.kind == "formula":
        return f"[$${block.text}$$]{{#{prefix}{block.name}}}{marks}"
    if block.kind == "heading":
        return f"{'#' * block.level} {text}{marks} {{#{prefix}{block.name}}}"
    if block.kind == "footnote":
        return f"[^{prefix}{block.name}]: {text}"
    if block.kind == "verse":
        lines = [f"| {line}" for line in text.split("\n")]
        return "\n".join([f"| {anchor}{lines[0][2:]}", *lines[1:]]) + marks
    if block.kind == "table":
        # The first cell has the address and the last cell of the head has the notes. A line of their own could be on the page before.
        head, rows = text.split("\n", 1)
        cells = head.strip().removeprefix("|").removesuffix("|")
        numbers = NOTE_MARK.findall(marks)
        if len(numbers) > 3:
            # A cell has no line break, so the numbers go below the text of the head, three in a row.
            first, bar, last = cells.rpartition("|")
            lines = "".join(f"[{''.join(numbers[i : i + 3])}]{{.row}}" for i in range(0, len(numbers), 3))
            cells, marks = f"{first}{bar} [{last.strip()}{lines}]{{.stack}}", ""
        return f"|{anchor}{cells.rstrip()}{marks} |\n{rows}"
    if block.kind == "open":
        return f"::: {{{block.attributes}}}"
    if block.kind == "close":
        return ":::"
    for name in ("center", "right"):
        if name in block.classes:
            return f"::: centered\n{anchor}{text}{marks}\n:::"
    return f"{anchor}{text}{marks}"


def first_note(section: Section) -> int:
    """The number of the first note of the author. A paper can count its notes from the start to the end, through all sections."""
    return min((int(name) for name in section.footnotes if name.isdecimal()), default=1)


def number_notes(page: str, first: int) -> str:
    """The notes of the author with the numbers of the source. pandoc counts from 1 in each page, and an EPUB has no number at the note."""

    def moved(found: re.Match[str]) -> str:
        return f"{found[1]}{int(found[2]) + first - 1}{found[3]}"

    page = re.sub(r'(<a href="#fn\d+" class="footnote-ref"[^>]*>(?:<sup>)?)(\d+)((?:</sup>)?</a>)', moved, page)
    page = re.sub(r'(<section id="footnotes"[^>]*>\s*<hr />\s*<ol)>', rf'\1 start="{first}">', page)
    return re.sub(r'(<aside epub:type="footnote"[^>]* id="fn)(\d+)(">\s*<p>)', lambda m: f"{m[0]}{int(m[2]) + first - 1}. ", page)


def section_text(book: Book, path: Path, prefix: str, heading: bool) -> tuple[str, str]:
    """The title and the Markdown of one section, with our notes at its end."""
    section = parse(path, path.name)
    if section.faults:
        raise BuildError(section.faults[0])
    alone = len(sections(book.folder, book.part)) == 1
    number = path.name.split("-")[0]
    here = [n for n in book.notes if (n["at"] if alone else n["at"].removeprefix(f"{number}/")) in {b.name for b in section.blocks}]
    here = here if alone else [n for n in here if n["at"].startswith(f"{number}/")]
    order = {b.name: i for i, b in enumerate(section.blocks)}
    here.sort(key=lambda n: order[n["at"].split("/")[-1]])
    marks: dict[str, str] = {}
    for index, note in enumerate(here, 1):
        name = note["at"].split("/")[-1]
        marks[name] = marks.get(name, "") + f"[[{index}](#{prefix}n{index})]{{#{prefix}r{index} .note}}"
    out: list[str] = []
    joined = False  # a formula and the text after it stay in the paragraph before them
    after_formula = False
    page = ""  # a page mark that stands alone goes to the start of the next paragraph, or it would make an empty line
    for block in section.blocks:
        if block.kind == "page":
            page += block.text
            continue
        mark = marks.get(block.name, "")
        if block.kind == "formula":
            # The number of a note stands before the formula, in the line that leads to it. After it, it would start a line.
            text, page = f"{mark}{page}{block_text(block, prefix, '')}", ""
        else:
            if page and block.kind in ("prose", "verse"):
                block, page = replace(block, text=page + block.text), ""
            text = block_text(block, prefix, mark)
            if block.kind == "figure" and (image := figure.IMAGE.fullmatch(block.text)):
                text = figure.block(book.folder / image[2], image[1], f"{prefix}{block.name}", mark)
        if joined and out and (block.kind == "formula" or "cont" in block.classes):
            # No space after a formula, because LaTeX would start the next line with it.
            out[-1] += text if after_formula or mark else f"\n{text}"
        else:
            out.append(text)
        after_formula = block.kind == "formula"
        joined = block.kind in ("prose", "formula") and not {"center", "right"} & set(block.classes)
    if page:
        out.append(page)
    out = [scripts.mark("\n\n".join(out), book.script)]
    if book.script:
        out = [f":::::: {{.body .{book.script}{scripts.script(book.script, book.nom).attributes}}}", *out, "::::::"]
    if heading:
        first = first_note(section)
        count = f" data-first-note={first}" if first > 1 else ""
        out.insert(0, f"# {scripts.mark(section.head['title'])} {{#{prefix}top{count}}}")
    if here:
        items = [f"{i}.  []{{#{prefix}n{i}}}{n[book.frame]} [↩](#{prefix}r{i}){{.back}}" for i, n in enumerate(here, 1)]
        out.append(f"::: {{.notes lang={book.frame}}}\n**{WORDS[book.frame]['notes']}**\n\n" + scripts.mark("\n".join(items)) + "\n:::")
    return section.head["title"], "\n\n".join(out) + "\n"


def place(where: str, page: str) -> str:
    """Where an error of the source is: a page number, or a sign such as I 2 for column I, line 2 of a tablet."""
    return f"{page} {where}" if NUMBER.match(where) else where


def about(book: Book) -> str:
    """The page that says where the text comes from and who or what made it."""
    w, work = WORDS[book.frame], book.work
    edition = work["edition"]
    lines = [f"{w['source']}: {edition.get('vi', edition['what']) if book.frame == 'vi' else edition['what']}"]
    if edition.get("url"):
        lines.append(f"{w['online']}: <{edition['url']}>")
    paged = any("{.pb" in path.read_text(encoding="utf-8") for path in sections(book.folder, book.part))
    lines += [f"{w['licence']}: {work['licence']}", f"{w['marks']} {w['outside']}" if paged else w["outside"], f"**{w['steps']}**"]
    for entry in load_yaml(book.folder / "log.yaml") or []:
        if entry["part"] in (book.part, "orig", "notes"):
            what = f". {entry['what']}" if book.frame == "en" else "."
            part = {"orig": w["original"], "notes": w["notes"]}.get(entry["part"], w["translation"])
            lines.append(f"{entry['date']}. {part}: {STEP[book.frame][entry['step']]}, {w['made_by']} {entry['by']}{what}")
    slips = load_yaml(book.folder / "errata.yaml") or []
    if slips:
        lines += [f"**{w['misprints']}**", w["misprints_intro"]]
        lines += [f"{place(str(s['page']), w['page'])}. {w['printed']}: {s['printed']}. {w['correct']}: {s['correct']}." for s in slips]
    lines.append(f"{w['report']} <{SITE}/issues>")
    return f"# {w['about']} {{#about}}\n\n::: {{.imprint lang={book.frame}}}\n" + scripts.mark("\n\n".join(lines)) + "\n:::\n"


def label(book: Book) -> str:
    return STATE[book.frame][book.state]


def whole(book: Book) -> str:
    """The Markdown of a book: the label, all sections, and the page about the text."""
    parts = [f"::: {{.state lang={book.frame}}}\n{label(book)}\n:::\n"]
    for index, path in enumerate(sections(book.folder, book.part)):
        number = path.name.split("-")[0]
        text = section_text(book, path, f"s{number}-", heading=True)[1]
        if index == 0:
            # The label stands under the first heading, so that it is a part of the first chapter.
            head, rest = text.split("\n", 1)
            text, parts = f"{head}\n\n{parts[0]}{rest}", []
        parts.append(text)
    return "\n".join([*parts, about(book)])


def run(*command: object, cwd: Path | None = None, text: str = "") -> str:
    """Start a tool. An error stops the build, and so does a warning of pandoc."""
    done = subprocess.run([str(c) for c in command], input=text, capture_output=True, text=True, cwd=cwd, check=False)  # noqa: S603
    if done.returncode or (str(command[0]).endswith("pandoc") and TRANSLATIONS.sub("", done.stderr).strip()):
        raise BuildError(f"{command[0]}: {(done.stderr or done.stdout).strip()[-2000:]}")
    return done.stdout + done.stderr


def pandoc(book: Book, to: str, text: str, *more: object, prefix: str = "") -> str:
    source = "markdown-implicit_figures-auto_identifiers"
    words = ["-M", f"page_word={WORDS[book.frame]['page']}", "-M", f"id_prefix={prefix}", "-M", f"lang={book.lang}"]
    return run("pandoc", "--from", source, "--to", to, "--lua-filter", DATA / "blocks.lua", *words, *more, text=text)


def tex(text: str) -> str:
    return scripts.mark_latex(re.sub(r"([&%#_{}])", r"\\\1", text))


def kind(book: Book) -> str:
    words = WORDS[book.frame]
    if book.part != "orig":
        return words["translation"]
    return f"{words['original']}, {LANGUAGE[book.frame].get(book.record['lang'][0], '')}".rstrip(", ")


def disordered(pdf: bytes) -> bool:
    """A page that gives a state back before it saved one. A reader then loses the rest of the page, or of the book."""
    for packed in re.findall(rb"stream\r?\n(.*?)endstream", pdf, re.DOTALL):
        try:
            drawing = zlib.decompress(packed)
        except zlib.error:
            continue
        depth = 0
        for sign in re.findall(rb"(?<!\S)[qQ](?!\S)", drawing) if re.match(rb"\s*q\s", drawing) else []:
            depth += 1 if sign == b"q" else -1
            if depth < 0:
                return True
    return False


def make_pdf(book: Book, out: Path, version: str) -> Path:
    folder = out / "tex" / book.name
    folder.mkdir(parents=True, exist_ok=True)
    for name in ("classics.sty", "LibertinusSerif-SemiboldItalic.otf"):
        shutil.copy(DATA / name, folder)
    words = WORDS[book.frame]
    content = whole(book)
    need = scripts.used(content + book.title + book.work["title"]["orig"] + "".join(book.people))
    for font in scripts.font_files(need, book.nom):
        if not font.exists():
            raise BuildError(f"{book.name}.pdf: no font {font}. Run scripts/install-tools.sh noto_serif_tc nom_na_tong")
        shutil.copy(font, folder)
    fields = {
        "fonts": scripts.load(need, book.nom),
        "title": tex(book.title),
        "author": tex(", ".join(book.people)),
        "subtitle": tex(book.work["title"]["orig"]) if book.part != "orig" else "",
        "head": tex(book.title),
        "kind": tex(kind(book)),
        "library": words["library"],
        "version": f"{words['version']} {version}",
        "babel": BABEL.get(book.record["lang"][0] if book.part == "orig" else book.part, "english"),
    }
    frame = BABEL[book.frame]
    if frame != fields["babel"]:
        fields["frame"] = frame
    more = [x for key, value in fields.items() if value for x in ("-V", f"{key}={value}")]
    more += ["-M", f"frame_language={frame}"] if "frame" in fields else []
    body = pandoc(book, "latex", content, "--template", DATA / "book.tex", "--top-level-division=chapter", *more)
    source = folder / f"{book.name}.tex"
    source.write_text(body, encoding="utf-8")
    log = run("tectonic", "--keep-logs", "--chatter", "minimal", source.name, cwd=folder)
    log += (folder / f"{book.name}.log").read_text(encoding="utf-8", errors="replace")
    lost = sorted(set(re.findall(r"Missing character: .*|could not represent character .*", log)))
    if lost:
        raise BuildError(f"{book.name}.pdf: {'; '.join(lost[:5])}")
    wide = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)]
    if wide and max(wide) > 12:
        raise BuildError(f"{book.name}.pdf: a line is {max(wide)} pt too wide")
    if disordered((folder / f"{book.name}.pdf").read_bytes()):
        raise BuildError(f"{book.name}.pdf: the drawing commands of a page are in the wrong order")
    target = out / f"{book.name}.pdf"
    shutil.copy(folder / f"{book.name}.pdf", target)
    return target


def make_epub(book: Book, out: Path, version: str) -> Path:
    target = out / f"{book.name}.epub"
    words = WORDS[book.frame]
    meta = [f"title={book.title}", f"publisher={words['library']}", "rights=" + book.work["licence"], f"identifier={SITE}/{book.name}"]
    meta += [f"author={name}" for name in book.people]
    flags = [x for item in meta for x in ("-M", item)]
    pandoc(book, "epub3", whole(book), "--math-method=mathml", "--css", DATA / "epub.css", "--toc", "--split-level=1", *flags, "-o", target)
    repack(target)
    return target


def repack(target: Path) -> None:
    """Write the numbers of the notes in the pages of an EPUB. The order of the files stays, because `mimetype` must be the first."""
    with zipfile.ZipFile(target) as pack:
        files = [(info, pack.read(info)) for info in pack.infolist()]
    with zipfile.ZipFile(target, "w") as pack:
        for info, data in files:
            if info.filename.endswith("nav.xhtml"):
                # A page mark inside a heading is not a part of its name in the list of chapters.
                data = re.sub(r'<span class="pb"[^>]*>[^<]*</span>', "", data.decode()).encode()
            elif info.filename.endswith(".xhtml"):
                page = data.decode()
                first = re.search(r'<section [^>]*data-first-note="(\d+)"', page)
                data = number_notes(page, int(first[1]) if first else 1).encode()
            pack.writestr(info, data, info.compress_type)


def make_web(book: Book, out: Path) -> dict[str, Any]:
    """One piece of HTML for each section, with the formulas as TeX. The website makes a page from it."""
    folder = out / "web" / book.id / book.part
    folder.mkdir(parents=True, exist_ok=True)
    pages = []
    # The website shows an original on its English side and on its Vietnamese side, so its pages are there with the notes in both languages.
    views = [(book, "")] + ([(replace(book, words="vi"), ".vi")] if book.part == "orig" else [])
    for path in sections(book.folder, book.part):
        number = path.name.split("-")[0]
        for view, mark in views:
            title, text = section_text(view, path, "", heading=False)
            page = number_notes(pandoc(view, "html5", text, "--math-method=katex"), first_note(parse(path, path.name)))
            (folder / f"{number}{mark}.html").write_text(page, encoding="utf-8")
        pages.append({"number": number, "title": title})
    for view, mark in views:
        (folder / f"about{mark}.html").write_text(pandoc(view, "html5", about(view), "--math-method=katex"), encoding="utf-8")
    return {
        "title": book.title,
        "lang": book.lang,
        "state": book.state,
        "label": {lang: STATE[lang][book.state] for lang in STATE},
        "files": {"pdf": f"{book.name}.pdf", "epub": f"{book.name}.epub"},
        "sections": pages,
    }


def write_index(found: list[tuple[Book, dict[str, Any]]], out: Path, version: str) -> Path:
    """`works.json` and the zip file for the website."""
    index: dict[str, dict[str, Any]] = {}
    for book, page in found:
        record = book.record
        entry = index.setdefault(
            book.id,
            {
                "area": book.folder.parent.name,
                "date": record["date"],
                "years": record["years"],
                "authors": book.people,
                "title": book.work["title"],
                "why": book.work.get("why", {}),
                "edition": book.work["edition"]["what"],
                "url": book.work["edition"].get("url", ""),
                "licence": book.work["licence"],
                "parts": {},
            },
        )
        entry["parts"][book.part] = page
    content = {"version": version, "works": index}
    (out / "web").mkdir(parents=True, exist_ok=True)
    (out / "web" / "works.json").write_text(json.dumps(content, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    target = out / "math3-classics-web.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as pack:
        for path in sorted((out / "web").rglob("*")):
            if path.is_file():
                pack.writestr(zipfile.ZipInfo(path.relative_to(out / "web").as_posix()), path.read_bytes(), zipfile.ZIP_DEFLATED)
    return target


def build(root: Path, cat: Catalogue, out: Path, version: str, only: str | None = None, formats: tuple[str, ...] = FORMATS) -> list[Path]:
    """All books in all formats. The books are independent, so some are built at the same time."""
    found = books(root, cat, only)
    out.mkdir(parents=True, exist_ok=True)
    made: list[Path] = []
    pages: list[tuple[Book, dict[str, Any]]] = []
    faults: list[str] = []  # all of them, so that one build is sufficient to see what is wrong

    def one(book: Book) -> tuple[list[Path], dict[str, Any]]:
        files = []
        for name, make in (("epub", make_epub), ("pdf", make_pdf)):
            if name in formats:
                try:
                    files.append(make(book, out, version))
                except BuildError as error:
                    faults.append(str(error))
        return files, make_web(book, out) if "web" in formats else {}

    with ThreadPoolExecutor(4) as pool:
        for book, (files, page) in zip(found, pool.map(one, found), strict=True):
            made += files
            pages.append((book, page))
    if faults:
        raise BuildError("\n".join(sorted(faults)))
    if "web" in formats and pages:
        made.append(write_index(pages, out, version))
    return made


def plain(text: str) -> str:
    """The words of a piece of HTML, for tests."""
    return html.unescape(re.sub(r"<[^>]+>", "", text))
