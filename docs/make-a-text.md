# How to make a text

This is the way from a scan to a book in three languages. One work is one pull request. Use the format of [text.md](text.md).

## Before you start

1. Look at the record in the catalogue. Run `uv run mcl gate`. The work must have the code `P` or `O`. Then run `uv run mcl claim`. It looks for the work in two other projects and in Wikisource. If a good open edition exists, use the route `import`, or write in the pull request why not.
2. Find two copies of the same print, or one scan and one free typed text. A scan often has a damaged page, and you see it too late if you have only one copy. Take a scan in grey or in colour if there is one. A scan with only black and white loses thin strokes, and then one letter looks like another. Read the terms of the library before you download the first file. If a person did not read them yet, take the scan from a different library.
3. Write down which edition it is, with the pages, and give the link in `work.yaml`. The text must be the edition that you name there.
4. If you start from a typed text, find out which print it was typed from. A typed text of an old work can come from a modern edition in copyright, and then you must not use it. Compare each block with the images, because the typed text also has errors.

## The first version

1. Make images of the pages with a high resolution. Cut each page into three or four parts. Small signs in formulas, for example an index or a minus sign, are not readable on the image of a whole page.
2. Write the original. Copy the page and not your memory of the work. A famous text in your memory has the spelling and the corrections of later editions.
3. Put each page mark at the exact place. A new page can start inside a sentence or between two lines of a formula. In the second case make two formulas.
4. Translate the original into English. Then translate the original, and not the English, into Vietnamese.
5. Write notes. A note explains an old sign, names a source, or says that a statement is false or was proved later. Each statement about history needs a source that you opened. About one note for each page is enough.
6. Test a formula with numbers if it looks wrong. Put a slip of the printer into `errata.yaml`, and an error of the author into a note. The text keeps both. Look at a second scan before you call a sign a slip. In the paper of Noether we listed a wrong letter that was only a lost stroke in the scan.
7. Put the terms of the work into `glossary/<language>.yaml`, with the English and the Vietnamese word and the block where they stand. Look into [the glossary](lists/glossary.md) before you choose a word, because another work can have the term already. `mcl check` looks if the block has the term and both words, and `mcl lists` writes the page.
8. Set the states to `draft`, write the log, and run `uv run mcl check <work>`.

## The second reading

A reader who did not make the text does this step. If a model does it, it starts in a new session and does not get your conclusions. One reader compares the original with the images, letter by letter. One reader compares each translation with the original. The readers write a list, and they do not change the files.

Correct all errors, write into the log how many there were, and set the states to `checked`.

## Test the reader

A second reading that finds few errors does not prove that the text is good. Perhaps the reader was bad. So we test the reader with errors that we know.

1. `uv run mcl plant <work> --part orig --count 20` writes a copy of the text with 20 errors to `build/plant/copy` and the list of these errors to `build/plant/key`. An error is a letter that looks the same, a lost word, a lost "not" or "only", two words that changed places, or a changed sign in a formula. The option `--seed` gives other errors.
2. Give a new reader the copy and the images of the source, or the copy of a translation and the original. Do not say that the errors are planted, how many there are, or where the key is. If the reader is a person, tell them after the test.
3. The reader writes a YAML list. Each entry has the block in `at` and the wrong words in `text`, as they are in the copy, with one more word on each side. For a footnote, `at` has the number of the note, for example `11/45`.
4. `uv run mcl score <report>` counts the planted errors that the reader found and shows the others. It also counts the other places in the report. They can be real errors of the text, so look at each of them.
5. Write the result into `log.yaml` with the step `score`, and add a line to the table in [reading-tests.md](reading-tests.md).

The test needs a reader who has not seen the text before. It measures these five kinds of errors only. It does not measure a wrong meaning in a translation.

## Errors that came back again and again

- Small words that carry the logic. In Vietnamese *sao cho* gives a condition and *khi đó* or *do đó* gives a result. In English "so that" can mean both.
- A lost word such as "only", "inside", "at least" or "positive".
- A word that is more modern than the source, for example "range" for a region of the plane.
- One term with two translations in the same work.
- A pronoun that points to the wrong noun after the sentence has a new order.
- Words that the source does not have. They belong in a note.
- A note that says more than is true, for example "is not zero" for "can be different from zero".
