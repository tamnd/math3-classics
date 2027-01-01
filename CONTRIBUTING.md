# Contributing

Thank you for your help. You do not need to know how the tools work. An issue about one wrong letter is useful.

## Report something

- **An error in a text or a translation**: use the form "Error".
- **A work that is missing, or a better scan**: use the form "Work".
- **A problem with rights**: use the form "Rights".

## Read a text

The work that we need most is a person who reads. Take one page of a text in a language that you know, compare it with the page of the source, and write what you found in [the issue for readers](https://github.com/tamnd/math3-classics/issues/9). "I found no error on this page" is a useful report too.

## Make a text

The steps from a scan to a book in three languages are in [docs/make-a-text.md](docs/make-a-text.md). Say in the issue of the milestone which work you take, so that two persons do not do the same one.

## Change something

1. Make a branch.
2. Run `scripts/ci.sh`. It needs [uv](https://docs.astral.sh/uv/) and nothing else.
3. Open a pull request. Say what changed, and say what nobody has checked.

One pull request has one subject. The title is the message of the commit, so write it as a short sentence.

## Rules for facts

- A date, a year of death or a claim about history needs a source that you opened.
- If you do not know a fact, leave the field empty. An empty field is better than a guess.
- Do not copy a modern edition, a modern translation or its notes, unless the licence permits it. See [docs/rights.md](docs/rights.md).

## Rules for documents

- Use plain English. One sentence has one idea.
- One paragraph is one line in the file. Do not break a sentence into two lines.
- Do not use long dashes in our own text. Write "1821 to 1847" for a range. An old text keeps its own marks.

## Licence of your work

Texts and data that you add have the [CC0 1.0](LICENSE) dedication, and code has the [MIT licence](LICENSE-CODE). A work that comes from a source with a different licence keeps that licence.
