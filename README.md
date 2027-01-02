# Math 3.0 Classics

Math 3.0 Classics is a public library of the works that made mathematics. It starts with clay tablets and goes to modern papers, and it covers all regions of the world. Each work has the original text in good type, a translation into English and a translation into Vietnamese.

The name in Vietnamese is *Tủ sách Toán học kinh điển*.

## What is in the repository

- **The catalogue** lists the important works. It has the author, the date, the language, the size, the rights, and a link to a scan where we know one. A work in copyright is in the catalogue too, but its text is not in the library. See [the fields of a record](docs/catalogue.md).
- **The library** has the texts. A text is in the library only when the law permits it. See [the rules for rights](docs/rights.md).
- **The tools** check the catalogue, the rights and the texts. They also make the books and the web pages.

## Read the books

Each [release](https://github.com/tamnd/math3-classics/releases/latest) has all books as PDF and EPUB files. A new release comes each week when a text changed.

| Work | Original | English | Vietnamese |
| --- | --- | --- | --- |
| Riemann, *On the number of primes below a given size*, 1859 | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/riemann-primes-orig.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/riemann-primes-orig.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/riemann-primes-en.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/riemann-primes-en.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/riemann-primes-vi.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/riemann-primes-vi.epub) |
| Euler, *Solution of a problem that belongs to the geometry of position* (the bridges of Königsberg), 1741 | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/euler-e053-koenigsberg-orig.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/euler-e053-koenigsberg-orig.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/euler-e053-koenigsberg-en.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/euler-e053-koenigsberg-en.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/euler-e053-koenigsberg-vi.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/euler-e053-koenigsberg-vi.epub) |
| The tablet YBC 7289, a square with its diagonal, Old Babylonian | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/ybc-7289-square-root-orig.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/ybc-7289-square-root-orig.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/ybc-7289-square-root-en.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/ybc-7289-square-root-en.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/ybc-7289-square-root-vi.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/ybc-7289-square-root-vi.epub) |
| The tablet Plimpton 322, a table of 15 right triangles, Old Babylonian | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/plimpton-322-orig.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/plimpton-322-orig.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/plimpton-322-en.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/plimpton-322-en.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/plimpton-322-vi.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/plimpton-322-vi.epub) |
| al-Khwarizmi, *Algebra*, the introduction and the six cases, edition of 1831 | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/khwarizmi-algebra-orig.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/khwarizmi-algebra-orig.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/khwarizmi-algebra-en.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/khwarizmi-algebra-en.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/khwarizmi-algebra-vi.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/khwarizmi-algebra-vi.epub) |
| *Treviso Arithmetic*, leaves 1 to 12, 1478 | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/treviso-arithmetic-orig.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/treviso-arithmetic-orig.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/treviso-arithmetic-en.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/treviso-arithmetic-en.epub) | [PDF](https://github.com/tamnd/math3-classics/releases/latest/download/treviso-arithmetic-vi.pdf), [EPUB](https://github.com/tamnd/math3-classics/releases/latest/download/treviso-arithmetic-vi.epub) |

## How much is checked

A program or a language model makes the first version of each text. That is fast, but it makes errors. So each text shows its state.

| State | Meaning |
| --- | --- |
| `none` | The work on the text did not start |
| `draft` | The text exists |
| `checked` | A second reading compared the text with the source, or the translation with the original, and the checks by program passed |
| `signed` | A person compared a sample with the page and signed |
| `read` | A person who knows the subject and the language read all of the text |

Do not cite a text in the state `draft` or `checked` without a look at the page of the source. Each text has a link to that page.

## Plan

Each [milestone](https://github.com/tamnd/math3-classics/milestones) has one tracking issue with a checklist. The file [docs/plan.md](docs/plan.md) gives the reason for the order, and [docs/first-shelf.md](docs/first-shelf.md) has the 50 works that come next.

## Help

You can help with one page. The most useful work is to read a text in Vietnamese, to compare a text with its scan, or to find a scan that the catalogue does not have. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Related work

- [Math 3.0 Handbook](https://github.com/tamnd/math3-handbook) teaches the mathematics from the start to the research level.
- [Math 3.0 Tales](https://github.com/tamnd/math3-tales) tells the handbook as stories.

## Licences

Our texts, translations, notes and data have the [CC0 1.0](LICENSE) dedication. You can use them for all purposes. Some works come from a source that has a different licence, for example CC BY-SA 4.0. The file `work.yaml` of such a work gives the licence. The tools have the [MIT licence](LICENSE-CODE).
