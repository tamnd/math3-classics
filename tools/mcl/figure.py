"""The figures of the texts: a small part of SVG that web pages, EPUB and LaTeX can all show."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from mcl.scripts import mark_latex

SPACE = "{http://www.w3.org/2000/svg}"
LINE = {"stroke-width", "stroke-dasharray", "fill", "stroke"}
ELEMENTS = {
    "line": {"x1", "y1", "x2", "y2"} | LINE,
    "polyline": {"points"} | LINE,
    "polygon": {"points"} | LINE,
    "circle": {"cx", "cy", "r"} | LINE,
    "ellipse": {"cx", "cy", "rx", "ry"} | LINE,
    "path": {"d"} | LINE,
    "text": {"x", "y", "text-anchor", "font-style", "font-size"},
}
COLOURS = {"none", "currentColor", "#888", "#ddd"}
ANCHOR = {"start": "base west", "middle": "base", "end": "base east"}
IMAGE = re.compile(r"!\[([^\]]+)\]\((figures/[a-z0-9-]+\.svg)\)")
NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


def check(path: Path) -> list[str]:
    """The reasons why a figure cannot be shown in one of the outputs."""
    if not path.exists():
        return [f"no figure {path.name}"]
    text = path.read_text(encoding="utf-8")
    if "<!" in text.replace("<!--", ""):
        return [f"{path.name}: no document type is permitted"]
    try:
        root = ET.fromstring(text)  # noqa: S314, the document type is excluded above
    except ET.ParseError as error:
        return [f"{path.name}: {error}"]
    faults = []
    if root.tag != f"{SPACE}svg" or set(root.attrib) != {"viewBox"} or len(NUMBER.findall(root.get("viewBox", ""))) != 4:
        faults.append(f"{path.name}: the root must be <svg> with a viewBox of four numbers and nothing else")
    for item in root:
        name = str(item.tag).removeprefix(SPACE)
        if name not in ELEMENTS or len(item):
            faults.append(f"{path.name}: <{name}> is not permitted")
            continue
        faults += [f"{path.name}: {key} is not permitted in <{name}>" for key in sorted(set(item.attrib) - ELEMENTS[name])]
        faults += [f"{path.name}: unknown colour {item.get(k)}" for k in ("fill", "stroke") if item.get(k, "none") not in COLOURS]
        if name == "text" and not (item.text or "").strip():
            faults.append(f"{path.name}: a <text> is empty")
    return faults


def box(root: ET.Element) -> list[float]:
    return [float(n) for n in NUMBER.findall(root.get("viewBox", ""))]


def web(path: Path, title: str) -> str:
    """The figure as SVG inside a page. Lines have the colour of the text, so a dark page works too."""
    root = ET.fromstring(path.read_text(encoding="utf-8"))  # noqa: S314, checked by check()
    _, _, width, height = box(root)
    ET.register_namespace("", SPACE[1:-1])
    for key, value in {"width": f"{width:g}", "height": f"{height:g}", "role": "img", "aria-label": title, "class": "figure"}.items():
        root.set(key, value)
    for item in root:
        item.tail = None
        if not item.tag.endswith("text"):
            item.set("fill", item.get("fill", "none"))
            item.set("stroke", item.get("stroke", "currentColor"))
        else:
            item.set("fill", "currentColor")
            item.set("font-size", item.get("font-size", "13"))
    root.text = None
    return ET.tostring(root, encoding="unicode")


def options(item: ET.Element) -> str:
    """The line and the colour of a shape for TikZ."""
    names = {"none": "none", "currentColor": "black", "#888": "black!47", "#ddd": "black!13"}
    out = [f"draw={names[item.get('stroke', 'currentColor')]}", f"line width={float(item.get('stroke-width', 1)) * 0.7:g}pt"]
    if item.get("fill", "none") != "none":
        out.append(f"fill={names[item.get('fill', 'none')]}")
    if dash := NUMBER.findall(item.get("stroke-dasharray", "")):
        out.append("dash pattern=" + " ".join(f"{'on' if i % 2 == 0 else 'off'} {n}pt" for i, n in enumerate(dash * (1 + len(dash) % 2))))
    return ", ".join(out)


def escape(text: str) -> str:
    return mark_latex(re.sub(r"([&%#_{}$])", r"\\\1", text))


def latex(path: Path) -> str:
    """The figure as TikZ, so that its letters have the type of the book."""
    root = ET.fromstring(path.read_text(encoding="utf-8"))  # noqa: S314, checked by check()
    _, _, width, height = box(root)
    scale = min(1, 340 / width, 480 / height)
    out = [f"\\begin{{tikzpicture}}[yscale=-{scale:g}, xscale={scale:g}, line join=round, line cap=round]"]
    for item in root:
        name = item.tag.removeprefix(SPACE)
        of = {key: item.get(key, "0") for key in ELEMENTS[name]}
        if name == "text":
            size = float(item.get("font-size", 13)) / 13 * 10
            style = "\\itshape" if item.get("font-style") == "italic" else ""
            place = ANCHOR[item.get("text-anchor", "start")]
            font = f"\\fontsize{{{size:g}}}{{{size:g}}}\\selectfont{style}"
            out.append(f"\\node[anchor={place}, inner sep=0pt, font={font}] at ({of['x']}pt,{of['y']}pt) {{{escape(item.text or '')}}};")
            continue
        if name == "line":
            shape = f"({of['x1']}pt,{of['y1']}pt) -- ({of['x2']}pt,{of['y2']}pt)"
        elif name in ("polyline", "polygon"):
            numbers = NUMBER.findall(of["points"])
            shape = " -- ".join(f"({x}pt,{y}pt)" for x, y in zip(numbers[::2], numbers[1::2], strict=True))
            shape += " -- cycle" if name == "polygon" else ""
        elif name == "circle":
            shape = f"({of['cx']}pt,{of['cy']}pt) circle [radius={of['r']}pt]"
        elif name == "ellipse":
            shape = f"({of['cx']}pt,{of['cy']}pt) ellipse [x radius={of['rx']}pt, y radius={of['ry']}pt]"
        else:
            shape = f'svg "{" ".join(of["d"].split())}"'
        out.append(f"\\path[{options(item)}] {shape};")
    return "\n".join([*out, "\\end{tikzpicture}"])


def block(path: Path, title: str, name: str, notes: str = "") -> str:
    """Both forms. pandoc keeps the one that the output can use. The numbers of the notes stand under the figure."""
    parts = [
        f'```{{=html}}\n<figure id="{name}">{web(path, title)}\n```',
        f"```{{=latex}}\n\\begin{{center}}\n\\classicsdraw\n{latex(path)}\n\\classicsdrawn\n```",
    ]
    if notes:
        parts += ["```{=html}\n<figcaption>\n```", "```{=latex}\n\\nopagebreak\n\n```", notes, "```{=html}\n</figcaption>\n```"]
    return "\n\n".join([*parts, "```{=html}\n</figure>\n```", "```{=latex}\n\\end{center}\n```"])
