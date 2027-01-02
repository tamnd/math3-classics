"""The texts of the works: read a section file into blocks, and check the format, the translations and the states."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from mcl import docs, figure
from mcl.catalogue import Catalogue, read_yaml

PARTS = ("orig", "en", "vi")
STATES = ("none", "draft", "checked", "signed", "read")
STEPS = {"transcribe", "import", "translate", "note", "compare", "correct", "score", "sign", "read"}
KINDS = {"model", "program", "person"}
ROUTES = {"scan", "import", "typed", "hand"}
NEEDS = {"checked": "compare", "signed": "sign", "read": "read"}  # the step that a state needs in the log

CLASSES = {"pb", "ab", "doubt", "gap", "supplied", "reading", "cont", "sc", "center", "right", "comm", "verse", "figure", "table", "sign"}
NAME = r"[bfhtvg]\d+[a-z]?\d*"
ANCHOR = re.compile(rf"^\[\]\{{#({NAME})((?: \.[a-z]+| [a-z]+=\"[^\"]*\")*)\}}(?: |\n|$)")
TAIL = re.compile(rf"\{{#({NAME})((?: \.[a-z]+| [a-z]+=\"[^\"]*\")*)\}}$")
PAGE = re.compile(r"\[\]\{\.pb n=(\"[^\"]+\"|[^\s}]+)\}")
SPAN = re.compile(r"(?<!\\)\{([#.][^{}$]*|lang=[^{}$]*)\}")
FENCED = re.compile(r"^(:{3,})\s*(?:\{([^}]*)\})?\s*$")
FOOTNOTE = re.compile(r"\[\^([^\]\s]+)\]")
DISPLAY = re.compile(r"^\$\$\n(.*?)\n\$\$(?: (\{[^}]*\}))?$", re.S)
INLINE = re.compile(r"(?<!\\)\$([^$]+?)(?<!\\)\$")
WORDS = re.compile(r"\\text\{[^{}]*\}")
COMMAND = re.compile(r"\\([A-Za-z]+)")

# Commands that KaTeX, LaTeX and the MathML writer of pandoc all know. Add a command here after a test in the three outputs.
KNOWN = """
alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa varkappa lambda mu nu xi pi varpi rho varrho sigma tau upsilon
phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega frac tfrac dfrac binom sqrt sum prod int oint
iint lim limsup liminf max min sup inf log ln lg exp sin cos tan cot sec csc arcsin arccos arctan sinh cosh tanh arg deg det dim
gcd ker mod pmod bmod infty partial nabla cdot cdots ldots dots vdots ddots times div pm mp ast star circ bullet oplus otimes cap
cup setminus subset supset subseteq supseteq in ni notin forall exists neg land lor to gets mapsto rightarrow leftarrow Rightarrow
Leftarrow leftrightarrow Leftrightarrow longrightarrow iff implies le leq leqq ge geq geqq ne neq equiv sim simeq approx cong propto ll gg
prec succ mid parallel perp angle triangle square left right big Big bigg Bigg bigl bigr Bigl Bigr biggl biggr langle rangle
lfloor rfloor lceil rceil vert Vert lbrace rbrace overline underline bar hat tilde vec dot ddot widehat widetilde overbrace
underbrace mathrm mathfrak mathbf mathcal mathbb mathit mathsf operatorname mathbin text tag limits nolimits displaystyle textstyle
scriptstyle quad qquad begin end hline prime ell Re Im wp aleph hbar emptyset varnothing not stackrel overset underset substack
phantom rlap colon bigcup bigcap bigoplus smallsmile smallfrown asymp therefore because dagger ddagger hfill boxed
"""
COMMANDS = set(KNOWN.split())
ENVIRONMENTS = {"aligned", "gathered", "array", "matrix", "pmatrix", "vmatrix", "bmatrix", "cases", "split"}


@dataclass
class Block:
    """One block of a section: a paragraph, a formula, a heading, a table, a verse, or the edge of a fenced part."""

    kind: str  # prose, formula, heading, table, verse, open, close, footnote
    name: str
    text: str
    line: int
    classes: list[str] = field(default_factory=list)
    attributes: str = ""
    level: int = 0


@dataclass
class Section:
    path: Path
    head: dict[str, Any]
    body: str
    blocks: list[Block]
    faults: list[str]

    @property
    def footnotes(self) -> dict[str, str]:
        return {b.name: b.text for b in self.blocks if b.kind == "footnote"}


def source_hash(body: str) -> str:
    """The hash of an original section. A translation keeps it, so a later change of the original is visible."""
    return hashlib.sha256(body.strip().encode()).hexdigest()[:16]


def split_head(text: str) -> tuple[dict[str, Any], str, int]:
    """The front matter, the body, and the line number where the body starts."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}, text, 1
    return read_yaml(match[1]) or {}, text[match.end() :], match[0].count("\n") + 1


def chunks(body: str, start: int) -> list[tuple[int, str]]:
    """The parts of the body between empty lines, each with its line number. A formula keeps its own lines together."""
    out: list[tuple[int, str]] = []
    lines: list[str] = []
    first = start
    formula = False
    for number, line in enumerate(body.split("\n"), start):
        if line.startswith("$$"):
            if not formula and lines:
                out.append((first, "\n".join(lines)))
                lines = []
            if not lines:
                first = number
            lines.append(line)
            formula = not formula
            if not formula:
                out.append((first, "\n".join(lines)))
                lines = []
        elif formula or line.strip():
            if not lines:
                first = number
            lines.append(line)
        elif lines:
            out.append((first, "\n".join(lines)))
            lines = []
    if lines:
        out.append((first, "\n".join(lines)))
    return out


def attributes(text: str) -> tuple[list[str], str]:
    return re.findall(r"\.([A-Za-z]+)", re.sub(r"\"[^\"]*\"", "", text)), text.strip()


def parse(path: Path, where: str) -> Section:
    """Read one section file. A line that is no known form becomes a fault and not a guess."""
    head, body, start = split_head(path.read_text(encoding="utf-8"))
    blocks: list[Block] = []
    faults: list[str] = []
    if not head:
        faults.append(f"{where}:1: no front matter")
    for line, text in chunks(body, start):
        at = f"{where}:{line}"
        if text.startswith("$$"):
            match = DISPLAY.match(text)
            tail = TAIL.search(text) if match else None
            if not match or not tail:
                faults.append(f"{at}: a formula needs $$ on its own lines and a name such as {{#f1}}")
                continue
            classes, extra = attributes(tail[2])
            blocks.append(Block("formula", tail[1], match[1], line, classes, extra))
        elif fence := FENCED.match(text):
            classes, extra = attributes(fence[2] or "")
            blocks.append(Block("open" if fence[2] else "close", "", "", line, classes, extra))
        elif heading := re.match(r"^(#{2,5}) (.*?) ?\{#(h\d+[a-z]?)\}$", text):
            blocks.append(Block("heading", heading[3], heading[2], line, level=len(heading[1])))
        elif note := re.match(r"^\[\^([^\]\s]+)\]: (.+)$", text):
            blocks.append(Block("footnote", note[1], note[2], line))
        elif re.fullmatch(r"(\[\]\{\.pb n=[^}]+\}\s*)+", text):
            blocks.append(Block("page", "", text, line))
        elif anchor := ANCHOR.match(text):
            classes, extra = attributes(anchor[2])
            rest = text[anchor.end() :].lstrip("\n")
            kind = {"v": "verse", "t": "table", "g": "figure"}.get(anchor[1][0], "prose")
            if kind == "prose" and "\n" in rest:
                faults.append(f"{at}: a paragraph is broken into two lines")
            blocks.append(Block(kind, anchor[1], rest, line, classes, extra))
        else:
            faults.append(f"{at}: a block without a name: {text[:50]}")
    return Section(path, head, body, blocks, faults)


def check_formula(text: str) -> list[str]:
    """The reasons why one of the outputs cannot set a formula."""
    faults = []
    bare = text.replace("\\{", "").replace("\\}", "")
    depth = 0
    for char in bare:
        depth += (char == "{") - (char == "}")
        if depth < 0:
            break
    if depth:
        faults.append("the braces do not match")
    if len(re.findall(r"\\left(?![A-Za-z])", text)) != len(re.findall(r"\\right(?![A-Za-z])", text)):
        faults.append("\\left and \\right do not match")
    faults += [f"unknown command \\{name}" for name in sorted(set(COMMAND.findall(text)) - COMMANDS)]
    begins, ends = re.findall(r"\\begin\{(\w+)\}", text), re.findall(r"\\end\{(\w+)\}", text)
    if sorted(begins) != sorted(ends):
        faults.append("\\begin and \\end do not match")
    return faults + [f"unknown environment {name}" for name in sorted(set(begins) - ENVIRONMENTS)]


def page_order(number: str) -> tuple[int, int]:
    """A value to compare page numbers: 12, 12r, 12v, xiv."""
    if match := re.fullmatch(r"(\d+)([rvab]?)", number):
        return int(match[1]), " ravb".index(match[2]) if match[2] else 0
    roman = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}
    values = [roman.get(c, 0) for c in number.lower()]
    return sum(-v if v < max([*values[i:], 0]) else v for i, v in enumerate(values)) - 10_000, 0


def check_section(section: Section, where: str) -> list[str]:
    """The faults inside one file."""
    faults = list(section.faults)
    seen: set[str] = set()
    last: dict[str, tuple[int, str]] = {}
    depth = 0
    for block in section.blocks:
        at = f"{where}:{block.line}"
        if block.name and block.kind != "footnote":
            if block.name in seen:
                faults.append(f"{at}: the name {block.name} is there twice")
            seen.add(block.name)
            order = re.match(r"([a-z])(\d+)(.*)", block.name)
            assert order
            value = (int(order[2]), order[3])
            if value <= last.get(order[1], (0, "")):
                faults.append(f"{at}: the name {block.name} is out of order")
            last[order[1]] = value
        depth += (block.kind == "open") - (block.kind == "close")
        if depth < 0:
            faults.append(f"{at}: ::: closes nothing")
            depth = 0
        if block.kind == "formula":
            faults += [f"{at}: {fault}" for fault in check_formula(block.text)]
            continue
        faults += [f"{at}: unknown mark .{name}" for name in block.classes if name not in CLASSES]
        bare = INLINE.sub("", block.text)
        if re.search(r"(?<!\\)\$", bare):
            faults.append(f"{at}: a formula has no second $")
        for formula in INLINE.findall(block.text):
            faults += [f"{at}: {fault}" for fault in check_formula(formula)]
        for mark in SPAN.findall(bare):
            faults += [f"{at}: unknown mark .{name}" for name in attributes(mark)[0] if name not in CLASSES]
        if block.kind in ("prose", "verse", "footnote", "heading") and not PAGE.sub("", block.text).strip() and not block.classes:
            faults.append(f"{at}: the block {block.name} is empty")
        if block.kind == "figure":
            image = figure.IMAGE.fullmatch(block.text)
            faults += (
                [f"{at}: {f}" for f in figure.check(section.path.parent.parent / image[2])]
                if image
                else [f"{at}: a figure needs ![Title](figures/g1.svg)"]
            )
        if block.kind == "table":
            widths = {len(re.split(r"(?<!\\)\|", INLINE.sub("x", row).strip().strip("|"))) for row in block.text.split("\n")}
            if len(widths) > 1:
                faults.append(f"{at}: the rows of the table have different lengths")
    if depth:
        faults.append(f"{where}: ::: is not closed")
    repeated = [b.name for b in section.blocks if b.kind == "heading" and b.text == section.head.get("title")]
    faults += [f"{where}: the heading {name} repeats the title" for name in repeated]
    used = [name for b in section.blocks if b.kind != "footnote" for name in FOOTNOTE.findall(b.text)]
    faults += [f"{where}: the footnote {name} has no text" for name in used if name not in section.footnotes]
    faults += [f"{where}: the footnote {name} has no mark in the text" for name in section.footnotes if name not in used]
    numbers = [int(name) for name in used if name.isdecimal()]
    if numbers != [numbers[0] + i for i in range(len(numbers))]:
        faults.append(f"{where}: the numbers of the footnotes are not in sequence")
    return faults


def pages(section: Section) -> list[str]:
    return [n.strip('"') for n in PAGE.findall(section.body)]


def check_translation(orig: Section, other: Section, where: str) -> list[str]:
    """The translation has the same blocks, the same formulas, the same pages and the same footnotes as the original."""
    faults = []
    if other.head.get("source_hash") != source_hash(orig.body):
        faults.append(f"{where}: source_hash is not {source_hash(orig.body)}, so the original changed after the translation")
    shape = [[(b.kind, b.name) for b in s.blocks if b.name] for s in (orig, other)]
    if shape[0] != shape[1]:
        missing = [n for _, n in shape[0] if n not in {m for _, m in shape[1]}]
        extra = [n for _, n in shape[1] if n not in {m for _, m in shape[0]}]
        faults.append(f"{where}: the blocks are not the same: missing {missing or 'nothing'}, extra {extra or 'nothing'}")
        return faults
    if pages(orig) != pages(other):
        faults.append(f"{where}: the page marks are not the same")
    theirs = {b.name: b for b in other.blocks if b.name}
    for block in orig.blocks:
        if not block.name:
            continue
        twin = theirs[block.name]
        at = f"{where}:{twin.line}"
        if block.kind == "formula":
            if WORDS.sub("", block.text) != WORDS.sub("", twin.text):
                faults.append(f"{at}: the formula {block.name} is not the same as in the original")
            continue
        ours = sorted(WORDS.sub("", f) for f in INLINE.findall(block.text))
        if ours != sorted(WORDS.sub("", f) for f in INLINE.findall(twin.text)):
            faults.append(f"{at}: the formulas inside {block.name} are not the same as in the original")
        if sorted(FOOTNOTE.findall(block.text)) != sorted(FOOTNOTE.findall(twin.text)):
            faults.append(f"{at}: the footnotes of {block.name} are not the same as in the original")
    return faults


def load_yaml(path: Path) -> Any:
    return read_yaml(path.read_text(encoding="utf-8")) if path.exists() else None


def check_log(log: list[dict[str, Any]], state: dict[str, str], where: str) -> list[str]:
    """The log is complete, and each state has a step that permits it. Only a person can sign or read."""
    faults = []
    for number, entry in enumerate(log, 1):
        at = f"{where}/log.yaml: entry {number}"
        missing = {"date", "step", "part", "by", "kind", "what"} - set(entry)
        if missing:
            faults.append(f"{at}: no {', '.join(sorted(missing))}")
            continue
        if entry["step"] not in STEPS:
            faults.append(f"{at}: unknown step {entry['step']}")
        if entry["kind"] not in KINDS:
            faults.append(f"{at}: unknown kind {entry['kind']}")
        if entry["part"] not in (*PARTS, "notes"):
            faults.append(f"{at}: unknown part {entry['part']}")
        if entry["step"] in ("sign", "read") and entry["kind"] != "person":
            faults.append(f"{at}: only a person can {entry['step']} a text")
    for part, value in state.items():
        step = NEEDS.get(value)
        if step and not any(e.get("step") == step and e.get("part") == part for e in log):
            faults.append(f"{where}/work.yaml: the state {value} of {part} needs the step {step} in log.yaml")
    return faults


def check_notes(folder: Path, names: set[str], where: str) -> list[str]:
    """Each note and each misprint leads to a block that exists, and each note has both languages."""
    faults = []
    for number, note in enumerate(load_yaml(folder / "notes.yaml") or [], 1):
        at = f"{where}/notes.yaml: note {number}"
        if note.get("at") not in names:
            faults.append(f"{at}: no block {note.get('at')}")
        faults += [f"{at}: no text in {lang}" for lang in ("en", "vi") if not note.get(lang)]
        for lang in ("en", "vi"):
            faults += [f"{at}: {fault}" for f in INLINE.findall(note.get(lang) or "") for fault in check_formula(f)]
    for number, slip in enumerate(load_yaml(folder / "errata.yaml") or [], 1):
        at = f"{where}/errata.yaml: entry {number}"
        if slip.get("at") not in names:
            faults.append(f"{at}: no block {slip.get('at')}")
        faults += [f"{at}: no {key}" for key in ("printed", "correct", "why") if not slip.get(key)]
    return faults


def works(root: Path) -> list[Path]:
    return sorted(p.parent for p in (root / "works").glob("*/*/work.yaml"))


def sections(folder: Path, part: str) -> list[Path]:
    return sorted((folder / part).glob("[0-9][0-9]*-*.md"))


def address(section: Path, name: str) -> str:
    """The address of a block in the data files: `b3` in a work with one section, `02/b3` in a longer one."""
    return name if len(list(section.parent.glob("*.md"))) == 1 else f"{section.name.split('-')[0]}/{name}"


def check_work(folder: Path, cat: Catalogue, where: str) -> list[str]:
    """The faults of one work with all its languages."""
    faults: list[str] = []
    work = load_yaml(folder / "work.yaml") or {}
    record = cat.works.get(folder.name)
    missing = {"id", "title", "edition", "route", "licence", "state"} - set(work)
    if missing:
        return [f"{where}/work.yaml: no {', '.join(sorted(missing))}"]
    if work["id"] != folder.name:
        faults.append(f"{where}/work.yaml: the id {work['id']} is not the name of the folder")
    if record is None:
        return [*faults, f"{where}: the catalogue has no work {folder.name}"]
    faults += [f"{where}/work.yaml: no title in {lang}" for lang in ("orig", "en", "vi") if not work["title"].get(lang)]
    for lang, text in (work.get("why") or {}).items():
        faults += [f"{where}/work.yaml: why, {lang}: {fault}" for fault in docs.check_why(text, lang)]
    if work["route"] not in ROUTES:
        faults.append(f"{where}/work.yaml: unknown route {work['route']}")
    state = work["state"]
    faults += [f"{where}/work.yaml: unknown state {v}" for v in state.values() if v not in STATES]
    log = load_yaml(folder / "log.yaml") or []
    faults += check_log(log, state, where)
    names: set[str] = set()
    last = (-100_000, 0)
    originals = sections(folder, "orig")
    if not originals:
        faults.append(f"{where}: no original text")
    for path in originals:
        here = f"{where}/orig/{path.name}"
        orig = parse(path, here)
        faults += check_section(orig, here)
        names |= {address(path, b.name) for b in orig.blocks if b.name}
        for key, value in (("work", folder.name), ("section", int(path.name.split("-")[0]))):
            if orig.head.get(key) != value:
                faults.append(f"{here}: {key} is not {value}")
        if orig.head.get("lang") not in record["lang"]:
            faults.append(f"{here}: the language {orig.head.get('lang')} is not in the catalogue")
        for number in pages(orig):
            if page_order(number) <= last:
                faults.append(f"{here}: the page mark {number} is out of order")
            last = page_order(number)
        for part in ("en", "vi"):
            twin = folder / part / path.name
            there = f"{where}/{part}/{path.name}"
            if not twin.exists():
                if state.get(part, "none") != "none":
                    faults.append(f"{there}: the file is missing")
                continue
            other = parse(twin, there)
            faults += check_section(other, there) + check_translation(orig, other, there)
            if other.head.get("lang") != part:
                faults.append(f"{there}: lang is not {part}")
            faults += [f"{there}: no {key}" for key in ("title", "translator") if not other.head.get(key)]
    for part in ("en", "vi"):
        known = {p.name for p in originals}
        faults += [f"{where}/{part}/{p.name}: the original has no such section" for p in sections(folder, part) if p.name not in known]
    return faults + check_notes(folder, names, where)


def check(root: Path, cat: Catalogue) -> list[str]:
    """The faults of all texts."""
    faults: list[str] = []
    for folder in works(root):
        faults += check_work(folder, cat, folder.relative_to(root).as_posix())
    return faults
