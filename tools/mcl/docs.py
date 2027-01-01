"""Checks of the documents: one line for each paragraph, no long dashes, no dead links."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

DASHES = {"\u2014": "em dash", "\u2013": "en dash", "\u2026": "ellipsis character"}
CODE = re.compile(r"`[^`]*`")
LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)\s]+)\)")
FENCE = re.compile(r"^\s*(```|~~~)")
# A line that starts a block of its own, so it may follow another line directly.
BLOCK = re.compile(r"^\s*([-*+] |\d+[.)] |#{1,6} |>|\||<|!\[|\[[^\]]+\]:|---\s*$|:::)")


def tracked(root: Path, *patterns: str) -> list[Path]:
    """The files that git knows, and the new files that git does not ignore."""
    command = ["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "--", *patterns]
    out = subprocess.run(command, capture_output=True, text=True, check=True).stdout  # noqa: S603
    return [root / name for name in sorted(set(out.splitlines())) if (root / name).is_file()]


def check_text(text: str, where: str) -> list[str]:
    """The faults of one Markdown text, each with its line number."""
    faults: list[str] = []
    fenced = False
    previous = ""
    for number, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            previous = ""
            continue
        if fenced:
            continue
        for mark, name in DASHES.items():
            if mark in line:
                faults.append(f"{where}:{number}: {name}")
        if line.strip() and previous.strip() and not BLOCK.match(line) and not re.match(r"^\s*(#|\||<)", previous):
            faults.append(f"{where}:{number}: a paragraph is broken into two lines")
        previous = line
    return faults


def check_links(path: Path, text: str, where: str) -> list[str]:
    """The relative links that lead to no file."""
    faults: list[str] = []
    for number, line in enumerate(text.splitlines(), 1):
        for match in LINK.finditer(CODE.sub("", line)):
            target = match[1].split("#")[0]
            if target and not (path.parent / target).exists():
                faults.append(f"{where}:{number}: dead link {match[1]}")
    return faults


def check(root: Path) -> list[str]:
    """The faults of all documents. The texts of works have their own check, because old print has long dashes."""
    faults: list[str] = []
    for path in tracked(root, "*.md"):
        where = path.relative_to(root).as_posix()
        if where.startswith("works/"):
            continue
        text = path.read_text(encoding="utf-8")
        faults += check_text(text, where)
        faults += check_links(path, text, where)
    return faults
