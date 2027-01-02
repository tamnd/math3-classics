# The format of a text

A text is Markdown with LaTeX formulas. You can read it on GitHub, compare it line by line, and make a web page, a PDF and an EPUB from it. `mcl check` reads each file and reports each line that does not follow these rules.

## The folder of a work

```
works/<area>/<work-id>/
  work.yaml      the edition, the route, the licence and the state of each language
  orig/01-....md the text in the original language, one file for each section
  en/01-....md   English, with the same file names
  vi/01-....md   Vietnamese, with the same file names
  notes.yaml     our notes, in English and in Vietnamese
  errata.yaml    the misprints and the slips of the source
  log.yaml       each step: what was done, by which person or program, and when
```

The name of the folder is the `id` of the record in the catalogue.

## A section

```markdown
---
work: riemann-primes
section: 1
title: Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse
lang: deu
---

[]{.pb n=671}

[]{#b1} Bei dieser Untersuchung diente mir als Ausgangspunkt die von Euler gemachte Bemerkung, dass das Product

$$
\prod \frac{1}{1-\frac{1}{p^s}} = \sum \frac{1}{n^s},
$$ {#f1}

[]{#b2 .cont} wenn für $p$ alle Primzahlen, für $n$ alle ganzen Zahlen gesetzt werden.
```

The file of a translation has the same blocks with the same names. Its front matter also has `translator` and `source_hash`. The command `mcl check riemann-primes` prints the hash. If the original changes later, the hash is different and the check reports the translation.

The title is the heading of the section in the book and on the web page. Do not write it again as a block. If the source counts the notes of its author through the whole work, keep these numbers, so that a section can start with `[^7]`.

## Blocks

Each block stands between empty lines and has a name. A name never changes, because links and notes use it. A block that comes later between `b2` and `b3` gets the name `b2a`.

| Block | Form |
| --- | --- |
| Paragraph | `[]{#b1} Text on one line` |
| Paragraph that goes on after a formula | `[]{#b2 .cont} Text on one line` |
| Displayed formula | `$$`, the formula, and `$$ {#f1}`, each on its own line. A printed number is `\tag{5}` |
| Heading | `## Title {#h1}` |
| Verse | `[]{#v1}`, then one line for each line of the verse |
| Table | `[]{#t1}`, then a Markdown table |
| Figure | `[]{#g1}`, then `![What the figure shows](figures/g1.svg)` on the next line |
| Commentary inside the old text | `::: {.comm by="liu-hui"}`, the blocks, and `:::` |
| Note of the author | `[^1]` in the text and `[^1]: Text` at the end of the file |

## Figures

We draw each figure again as lines and do not use the image of the scan. The file is in the folder `figures` of the work. Keep the letters, and the shape, of the source. All languages use the same file, and the words in the square brackets are in the language of the text. For an original they are in English. A person who cannot see the figure hears these words, so say what the figure shows.

The file is SVG with few parts, because a web page, an EPUB and LaTeX must all show it. The root is `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200">`. Inside it only `line`, `polyline`, `polygon`, `circle`, `ellipse`, `path` and `text` are permitted, with `fill`, `stroke`, `stroke-width`, `stroke-dasharray`, `text-anchor`, `font-style` and `font-size`. The colours are `none`, `currentColor`, `#888` and `#ddd`. A width of 300 is a good size.

## Marks inside a paragraph

| Mark | Meaning |
| --- | --- |
| `[]{.pb n=672}` | Page 672 of the source starts here, also in the middle of a sentence |
| `*word*` | The source sets the word apart with italics or with wide spaces |
| `[word]{.sc}` | Small capitals |
| `[quam]{.ab o="qᵃ"}` | An abbreviation that we wrote in full, with the form of the source |
| `[word]{.doubt}` | We are not sure of the reading |
| `[...]{.gap}` | The source is damaged or empty here |
| `[word]{.supplied}` | The word is not in the source. The editor or we added it |
| `[Cửu cửu bát thập nhất]{.reading}` | Only in a translation: how the old text sounds, in the letters of today. It stands at the start of the block, before the translation. In a verse, each line of the sound is a line of its own |
| `[word]{lang=lat}` | A word in a different language |

## Other writing systems

Write Arabic, Sanskrit, Chinese and the letters of old abbreviations as they are, in all languages and in the notes. You need no mark for them. The builder finds these words and gives them a font, the language and the direction. An original in Arabic runs from right to left, and its notes do not.

| Script | Font |
| --- | --- |
| Latin, Greek, Cyrillic, Hebrew | Libertinus |
| Arabic | Amiri |
| Devanagari | Shobhika |
| Chinese | Noto Serif CJK TC |
| Hán and Nôm, if the record has both languages `lzh` and `vie` | Nom Na Tong |
| Letters of abbreviations, for example ꝑ and ꝓ | Junicode |

A letter without a font stops the build. Then add a font to `tools/mcl/scripts.py`.

## Rules for the original

- Keep the spelling, the signs and the misprints of the source. Put each misprint into `errata.yaml` with the block, the printed form, the correct form and the reason. The key `page` has the page number. If the source has no pages, for example a tablet, write a short sign that is the same in both languages, such as `I 2` for column I, line 2, and explain the sign in a note.
- Change only the long s, the joined letters and the line breaks to the usual form of today.
- Write a text that runs from right to left in the order in which a person reads it. Do not put hidden marks for the direction into the file.
- Put the old notation into the text and the modern notation into a note.

## Rules for a translation

- Translate from the original and not from another translation.
- Keep each formula. Only the words inside `\text{...}` can change.
- Keep words as words. "The square and ten roots" does not become a formula.
- Explain in a note, not in the text.

## The log and the states

Each entry of `log.yaml` has `date`, `step`, `part`, `by`, `kind` and `what`. The kind is `model`, `program` or `person`.

| State | The log must have |
| --- | --- |
| `draft` | Nothing more |
| `checked` | The step `compare`: a second reading against the source that starts without the first one |
| `signed` | The step `sign`, by a person |
| `read` | The step `read`, by a person |

`mcl check` stops a state that has no such step. It also stops the steps `sign` and `read` if the kind is not `person`.
