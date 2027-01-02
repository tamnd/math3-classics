# Releases

The version has the form `v0.x.y`.

| Kind | When | How |
| --- | --- | --- |
| Patch, `v0.x.y` | Each Monday, if a text or the catalogue changed, and after some pull requests | The workflow "Release" runs on a schedule. A maintainer can also start it by hand |
| Minor, `v0.x.0` | At the end of a milestone | A maintainer starts the workflow "Release" with the value `minor` |

The workflow finds the next version, builds the files, writes the checksums, signs a record of the build, and makes the release. The list of changes comes from the titles and the labels of the pull requests.

## The files

| File | Content |
| --- | --- |
| `math3-classics-<version>.zip` | The repository at this version |
| `math3-classics-catalogue-<version>.json` | All works and people, with the rights code of each work and the facts behind it |
| `math3-classics-catalogue-<version>.csv` | The works as a table for a spreadsheet program |
| `<work>-orig.pdf`, `<work>-en.pdf`, `<work>-vi.pdf` | Each work as a PDF: the original, the English translation and the Vietnamese translation |
| `<work>-orig.epub`, `<work>-en.epub`, `<work>-vi.epub` | The same texts for a reading device |
| `math3-classics-web.zip` | The texts as pieces of HTML, and the list `works.json`. The website uses this file. An original is there two times, with the notes in English and with the notes in Vietnamese (`01.html` and `01.vi.html`) |
| `SHA256SUMS` | The checksums of the other files |

The names of the PDF and EPUB files have no version, so a link to the latest release always works, for example `https://github.com/tamnd/math3-classics/releases/latest/download/riemann-primes-en.pdf`. The version is printed in the book. Each book shows the state of its text on the first page and has a last chapter that says where the text comes from and who or what made it.

Each pull request builds all books too. The build stops if a letter is not in the font, if a line is too wide, or if epubcheck finds a fault in an EPUB file.

## Check a file

Each release has the file `SHA256SUMS`. To see that GitHub built a file from this repository, use this command:

```sh
gh attestation verify math3-classics-v0.1.0.zip -R tamnd/math3-classics
```
