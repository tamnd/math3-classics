"""The writing systems that the main font of the books does not have: how to find them, their fonts and their direction."""

from __future__ import annotations

import os
import re
import shutil
from dataclasses import dataclass
from pathlib import Path

from mcl.words import SHORT


@dataclass(frozen=True)
class Script:
    """`letters` is the inside of a class of a regular expression, and `font` are the arguments of \\newfontfamily."""

    letters: str
    font: str
    attributes: str = ""
    file: str = ""


SCRIPTS = {
    "arab": Script(
        "\u0600-\u06ff\u0750-\u077f\u08a0-\u08ff\ufb50-\ufdff\ufe70-\ufefe",
        "{Amiri}[Extension=.ttf,UprightFont=*-Regular,ItalicFont=*-Regular,BoldFont=*-Bold,BoldItalicFont=*-Bold,Script=Arabic,Scale=1.15]",
        " lang=ar dir=rtl",
    ),
    "deva": Script(
        "\u0900-\u097f\u1cd0-\u1cff\ua8e0-\ua8ff",
        "{Shobhika}[Extension=.otf,UprightFont=*-Regular,ItalicFont=*-Regular,BoldFont=*-Bold,Script=Devanagari]",
        " lang=sa",
    ),
    "hani": Script(
        "\u2e80-\u2fdf\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff00-\uffef\U00020000-\U000323af",
        "{NotoSerifCJKtc}[Extension=.otf,UprightFont=*-Regular,ItalicFont=*-Regular,BoldFont=*-Regular,BoldFeatures={FakeBold=2}]",
        " lang=zh-Hant",
        "NotoSerifCJKtc-Regular.otf",
    ),
    "abbr": Script("\ua751-\ua75d\ua76b\ua770\ua76f", "{Junicode}[Extension=.ttf]"),  # letters of old abbreviations
}
# The Chinese font does not have the characters that were made in Vietnam, so a book in Hán and Nôm has a font of its own.
NOM = Script(
    SCRIPTS["hani"].letters,
    "{NomNaTong}[Extension=.otf,UprightFont=*-Regular,ItalicFont=*-Regular,BoldFont=*-Regular,BoldFeatures={FakeBold=2}]",
    " lang=vi-Hani",
    "NomNaTong-Regular.otf",
)
OF_LANGUAGE = {"ara": "arab", "san": "deva", "lzh": "hani", "zho": "hani"}
RUNS = "|".join(f"(?P<{name}>[{s.letters}]+(?:[ \u200c\u200d]+[{s.letters}]+)*)" for name, s in SCRIPTS.items())
RUN = re.compile(RUNS)
# Formulas, attributes, links, code and raw blocks stay as they are.
SKIP = r"(?P<skip>```.*?\n```|\$\$.*?\$\$|\$[^$\n]+\$|(?<=\])\{[^}\n]*\}|(?<=\])\([^)\n]*\)|<[^>\n]*>|`[^`\n]*`)"
MARKDOWN = re.compile(f"{SKIP}|{RUNS}", re.DOTALL)
LANG = re.compile(r"(?<=\{)lang=(\w+)(?=\})")


def mark(text: str, own: str | None = None) -> str:
    """Put a span around the words of another script. `own` is the script of the text, and it needs no span."""

    def one(match: re.Match[str]) -> str:
        name = str(match.lastgroup)
        if name == "skip":
            return LANG.sub(lambda m: f"lang={SHORT.get(m[1], m[1])}", match[0]) if match[0].startswith("{") else match[0]
        return match[0] if name == own else f"[{match[0]}]{{.{name}{SCRIPTS[name].attributes}}}"

    return MARKDOWN.sub(one, text)


def mark_latex(text: str) -> str:
    return RUN.sub(lambda m: f"\\classics{m.lastgroup}{{{m[0]}}}", text)


def used(text: str) -> list[str]:
    """The scripts that the text has."""
    return [name for name, script in SCRIPTS.items() if re.search(f"[{script.letters}]", text)]


def script(name: str, nom: bool = False) -> Script:
    return NOM if nom and name == "hani" else SCRIPTS[name]


def load(names: list[str], nom: bool = False) -> str:
    """The lines of LaTeX for the fonts. A book loads only the fonts that it needs."""
    return "\n".join(f"\\newfontfamily\\{name}font{script(name, nom).font}" for name in names)


def font_files(names: list[str], nom: bool = False) -> list[Path]:
    """The fonts that are not in the bundle of Tectonic. scripts/install-tools.sh puts them next to the tools."""
    default = Path(shutil.which("tectonic") or "/usr/local/bin/tectonic").parent.parent / "share" / "classics-fonts"
    folder = Path(os.environ.get("CLASSICS_FONTS", default))
    return [folder / script(name, nom).file for name in names if script(name, nom).file]
