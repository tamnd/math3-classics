"""Plant known errors in a copy of a text, and count how many of them a reader found."""

from __future__ import annotations

import random
import re
import unicodedata
from collections.abc import Callable, Iterator
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import yaml

from mcl.text import ANCHOR, INLINE, TAIL, Block, load_yaml, parse, sections

# Letters that look the same on a bad scan, for each script.
SIMILAR = (
    "nu", "ce", "ft", "bh", "il", "oe", "ao", "vy", "3859", "17", "06", "24",
    "νυ", "οσ", "ηκ", "ἐἑ", "ἀἁ", "ὁὀ", "θϑ", "ρϱ",
    "بتثن", "جحخ", "دذ", "رز", "سش", "صض", "طظ", "عغ", "فق",
    "पष", "वब", "घध", "मभ", "डङ",
    "日曰", "士土", "己已巳", "大太", "未末", "十千", "人入", "二三", "四五", "六八",
)  # fmt: skip
NEGATIONS = ("not", "no", "never", "cannot", "only", "không", "chưa", "chẳng", "chỉ", "non", "nec", "nicht", "kein", "nur", "ne", "pas")
SIGNS = {"+": "-", "-": "+", "<": ">", ">": "<", "\\le": "\\ge", "\\ge": "\\le", "\\sin": "\\cos", "\\cos": "\\sin"}
# What an error must not touch: the anchor of a block, the attributes of a mark, footnote marks, comments and LaTeX commands.
FIXED = re.compile(rf"{ANCHOR.pattern}|{TAIL.pattern}|\[?\]\{{[^}}]*\}}|\[\^[^\]]+\]|\\[A-Za-z]+|!\[|\]\([^)]*\)|^\|[ :|-]+\|$", re.M)
# Signs inside a word that Python does not count as letters: accents, the soft hyphen, and the vowel signs of Arabic and Devanagari.
JOIN = r"\u00ad\u0300-\u036f\u064b-\u065f\u0670\u0900-\u0903\u093a-\u093c\u093e-\u094f\u0951-\u0957\u0962\u0963"
WORD = re.compile(rf"(?<![{JOIN}])[^\W_]+(?:[{JOIN}]+[^\W_]*)*")
# Two words side by side, each of two signs or more, without digits.
PAIR = re.compile(rf"(?<![{JOIN}\w])([^\W\d_](?:[^\W\d_]|[{JOIN}])+) ([^\W\d_](?:[^\W\d_]|[{JOIN}])+)(?![{JOIN}\w])")


@dataclass
class Error:
    """One planted error. The place is counted in the changed block, so that a report can be compared with it."""

    section: str
    at: str
    kind: str
    was: str
    now: str
    start: int
    end: int


@dataclass
class Change:
    """Characters of a block that get another form."""

    kind: str
    start: int
    end: int
    now: str


def free(text: str) -> Callable[[int, int], bool]:
    """Says if a part of a block is text of the author, and not a mark of our format."""
    shut = [m.span() for m in FIXED.finditer(text)]
    return lambda start, end: all(end <= a or start >= b for a, b in shut)


def letters(text: str) -> Iterator[Change]:
    """One letter becomes a letter that looks the same."""
    for i, letter in enumerate(text):
        for group in SIMILAR:
            if letter in group:
                yield from (Change("letter", i, i + 1, other) for other in group if other != letter)


def lost(text: str) -> Iterator[Change]:
    """A word is not there. A short word is a good test, because a reader completes the sentence without it."""
    for m in WORD.finditer(text):
        after = re.match(r" ", text[m.end() :])
        if after and not unicodedata.numeric(m[0][0], None):
            yield Change("negation" if m[0].lower() in NEGATIONS else "lost word", m.start(), m.end() + 1, "")


def swapped(text: str) -> Iterator[Change]:
    """Two words, or two letters of a script without spaces, change places."""
    for m in PAIR.finditer(text):
        if m[1] != m[2]:
            yield Change("order", m.start(), m.end(), f"{m[2]} {m[1]}")
    for m in re.finditer(r"([\u4e00-\u9fff])([\u4e00-\u9fff])", text):
        if m[1] != m[2]:
            yield Change("order", m.start(), m.end(), m[2] + m[1])


def signs(text: str) -> Iterator[Change]:
    """A sign in a formula becomes its opposite."""
    for formula in [*INLINE.finditer(text), *re.finditer(r"\A(?!.*\$).*\Z", text, re.S)]:
        if formula.re is not INLINE and not re.search(r"\\[a-z]+|[=^_]", text):
            continue
        for m in re.finditer(r"\\(?:le|ge|sin|cos)(?![A-Za-z])|[-+<>]", formula[0]):
            start = formula.start() + m.start()
            yield Change("sign", start, start + len(m[0]), SIGNS[m[0]])


KINDS = (letters, lost, swapped, signs)


def candidates(block: Block) -> dict[str, list[Change]]:
    """All errors that are possible in a block."""
    ours = free(block.text)
    out: dict[str, list[Change]] = {}
    for make in KINDS:
        for change in make(block.text):
            command = make is signs and block.text[change.start] == "\\"
            if command or ours(change.start, change.end):
                out.setdefault(change.kind, []).append(change)
    return out


def plant(folder: Path, part: str, count: int, seed: int) -> tuple[dict[str, str], list[Error]]:
    """The changed sections and the list of errors, at most one error in a block."""
    dice = random.Random(seed)  # noqa: S311, a repeatable choice and not a secret
    texts = {p.name: p.read_text(encoding="utf-8") for p in sections(folder, part)}
    places = []
    for path in sections(folder, part):
        for block in parse(path, path.name).blocks:
            if block.name and block.kind in ("prose", "verse", "table", "formula", "footnote") and texts[path.name].count(block.text) == 1:
                places.append((path.name, block, candidates(block)))
    dice.shuffle(places)
    errors: list[Error] = []
    used: dict[str, int] = {}
    for name, block, possible in places:
        if len(errors) == count:
            break
        if not possible:
            continue
        kind = min(sorted(possible), key=lambda k: (used.get(k, 0), dice.random()))  # all kinds come equally often
        change = dice.choice(possible[kind])
        used[kind] = used.get(kind, 0) + 1
        now = block.text[: change.start] + change.now + block.text[change.end :]
        texts[name] = texts[name].replace(block.text, now)
        was = block.text[change.start : change.end]
        errors.append(Error(name, block.name, kind, was, change.now, change.start, change.start + len(change.now)))
    return texts, sorted(errors, key=lambda e: (e.section, e.at))


def write(folder: Path, part: str, count: int, seed: int, out: Path) -> tuple[Path, Path]:
    """The copy for the reader, and the key in a different folder, so that the reader does not see it by accident."""
    texts, errors = plant(folder, part, count, seed)
    copy, key = out / "copy", out / "key" / "key.yaml"
    for path in (copy, key.parent):
        path.mkdir(parents=True, exist_ok=True)
    for name, text in texts.items():
        (copy / name).write_text(text, encoding="utf-8")
    content = {"work": folder.name, "part": part, "seed": seed, "errors": [asdict(e) for e in errors]}
    key.write_text(yaml.safe_dump(content, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return copy, key


HAN_EDGE = re.compile(r"(?<=[\u3400-\u9fff\U00020000-\U0003ffff])(?=[\u3400-\u9fff\U00020000-\U0003ffff])")


def spans(text: str, words: str) -> Iterator[tuple[int, int]]:
    """Where the words of a report stand in a block. Spaces do not count.

    Chinese is written without spaces, so a new line between two Chinese characters does not count.
    """
    pattern = r"\s+".join(r"\s*".join(re.escape(part) for part in HAN_EDGE.split(w)) for w in words.split())
    if pattern:
        yield from (m.span() for m in re.finditer(pattern, text))


def around(text: str, at: int, x: int, y: int) -> bool:
    """A lost word leaves no letters, so a report must have the words on both sides of its place.

    At the edge of a cell, a formula text, a half verse or a block, one side is enough.
    """
    left = x < at or re.search(r"(?:^|[|{}\n।॥])\s*$", text[:at])
    right = y > at or re.match(r"\s*(?:$|[|{}\n।॥])", text[at:])
    touches = x <= at and not text[y:at].strip()
    return bool(touches and left and right)


def score(copy: Path, key: Path, report: Path) -> dict[str, Any]:
    """Compare a report with the key. Each entry has `at`, and `text` with the wrong place as it is in the copy and a word on each side."""
    content = load_yaml(key)
    blocks = {(p.name, b.name): b.text for p in sorted(copy.glob("*.md")) for b in parse(p, p.name).blocks}
    found: set[int] = set()
    other = []
    for entry in load_yaml(report) or []:
        address = re.sub(r"/\S+ \((?:foot)?note \^?(\w+)\)$", r"/\1", str(entry["at"]).strip())
        section, _, at = address.rpartition("/")
        hit = False
        for number, error in enumerate(content["errors"]):
            if error["at"] != at or (section and not error["section"].startswith(section)):
                continue
            a, b = error["start"], error["end"]
            text = blocks[error["section"], at]
            if any((x <= a and b <= y) if a != b else around(text, a, x, y) for x, y in spans(text, str(entry["text"]))):
                found.add(number)
                hit = True
        if not hit:
            other.append(entry)
    kinds: dict[str, list[int]] = {}
    for number, error in enumerate(content["errors"]):
        line = kinds.setdefault(error["kind"], [0, 0])
        line[0] += number in found
        line[1] += 1
    missed = [e for i, e in enumerate(content["errors"]) if i not in found]
    return {"found": len(found), "planted": len(content["errors"]), "kinds": kinds, "missed": missed, "other": other}
