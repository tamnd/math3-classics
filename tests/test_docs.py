"""The check of the documents must find the faults that we put in."""

import subprocess

import pytest

from mcl import cli, docs


@pytest.mark.parametrize(
    ("text", "fault"),
    [
        ("One line\u2014and a dash.", "em dash"),
        ("1821\u20131847", "en dash"),
        ("A paragraph that goes on\non a second line.", "a paragraph is broken into two lines"),
        ("- an item that goes on\n  on a second line", "a paragraph is broken into two lines"),
    ],
)
def test_finds_a_fault(text, fault):
    faults = docs.check_text(text, "a.md")
    assert len(faults) == 1
    assert fault in faults[0]


@pytest.mark.parametrize(
    "text",
    [
        "# Title\n\nOne paragraph on one line.\n\n- item\n- item\n\n1. one\n2. two\n",
        "| a | b |\n| --- | --- |\n| 1 | 2 |\n",
        "```\ncode \u2014 with a dash\nand a second line\n```\n",
    ],
)
def test_accepts_good_text(text):
    assert docs.check_text(text, "a.md") == []


def test_dead_link(tmp_path):
    (tmp_path / "there.md").write_text("x", encoding="utf-8")
    page = tmp_path / "a.md"
    text = "[good](there.md#part) [bad](not-there.md) [web](https://example.org) `[code](no.md)`"
    assert docs.check_links(page, text, "a.md") == ["a.md:1: dead link not-there.md"]


def test_command_gives_exit_code(tmp_path, capsys):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)  # noqa: S603, S607
    (tmp_path / "a.md").write_text("Good.\n", encoding="utf-8")
    assert cli.main(["--root", str(tmp_path), "docs", "check"]) == 0
    (tmp_path / "b.md").write_text("Bad\u2014line.\n", encoding="utf-8")
    assert cli.main(["--root", str(tmp_path), "docs", "check"]) == 1
    assert "b.md:1: em dash" in capsys.readouterr().out


def test_the_words_of_the_shelf():
    assert docs.check_why("A short proof. It is close to the square root of 2.", "en") == []
    assert docs.check_why("It is VERY close, and in\u2014short\u2014elegant.", "en")[1:] == [
        "the word 'VERY' is not for the page of the shelf",
        "the word 'elegant' is not for the page of the shelf",
    ]
    assert docs.check_why("Con số này \u2014 very.", "vi") == ["em dash"]
