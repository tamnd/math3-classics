# Decisions

This file records the decisions that shape the repository. Each row has the date and the state. "Decided" means that the owner decided. "Default" means that we work by this rule until the owner changes it.

| No. | Question | Answer | State |
| --- | --- | --- | --- |
| 1 | One repository or many? | One public repository for the catalogue, the texts and the tools | Default, 1 January 2027 |
| 2 | Can we use the good open editions of other projects? | Yes, with credit and with the licence of the source | Default, 1 January 2027 |
| 3 | Which licence do our texts have? | CC0 1.0 for texts and data, MIT for the tools | Default, 1 January 2027 |
| 4 | Can we publish a work that is free in the United States but not in Europe? | No, not in the first year | Default, 1 January 2027 |
| 5 | Can we publish a text that no person has read? | Yes, in all languages, Vietnamese included, if the label says so clearly | Decided, 1 January 2027 |
| 6 | What is the source format? | Markdown with LaTeX formulas. Web pages, PDF and EPUB are made from it | Default, 1 January 2027 |
| 7 | Do we modernise the notation? | No. The old notation stays, and a note gives the modern formula | Default, 1 January 2027 |
| 8 | Do we translate into Vietnamese from English? | No. Both translations are made from the original | Default, 1 January 2027 |
| 9 | Where do scans and books go? | Scans do not go into git. Books are files of a release | Default, 1 January 2027 |
| 10 | What is the name in Vietnamese? | *Tủ sách Toán học kinh điển* | Default, 1 January 2027 |
| 11 | Where can people read the library? | In a tab of [math3.tamnd.com](https://math3.tamnd.com), and in the files of each release | Decided, 1 January 2027 |
| 12 | How often do we make a release? | A patch release each week when texts changed, and a minor release for each milestone | Decided, 1 January 2027 |
| 13 | Which program makes the PDF files? | Tectonic, which is XeLaTeX in one file with a fixed version. So each build on each host gives the same pages | Default, 1 January 2027 |

## The label of a text that no person has read

Decision 5 has a condition: the label must be clear. So each text shows one of these sentences at the top, in the language of the text.

| State | Sentence |
| --- | --- |
| `draft` | This text is a first version. Nobody has compared it with the source. |
| `checked` | This text was checked by program and by a second reading. No person has read it yet. |
| `signed` | A person compared a part of this text with the source. |
| `read` | A person who knows the subject and the language read all of this text. |

The label also names the program or the model that made the text. The word "person" in a label always means a human being.
