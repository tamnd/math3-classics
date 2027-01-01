# The catalogue

The catalogue has one record for each work and one record for each person. The command `mcl catalogue check` reads all records and shows each fault. CI runs it for each pull request.

A record does not promise a text. It says what the work is, why it matters, where a copy is, and what we know about the rights.

## Files

The works are in `catalogue/<area>.yaml`. The people are in `people/<letter>.yaml`, and the letter is the first letter of the `id`.

| Area | Content |
| --- | --- |
| `anc` | Mesopotamia, Egypt, Greece, Rome, Byzantium |
| `eas` | China, Japan, Korea |
| `vnm` | Vietnam |
| `sas` | South Asia, Tibet, Southeast Asia |
| `isl` | The Islamic world, Hebrew works, Africa |
| `lat` | Latin Europe to 1600 |
| `amo` | The Americas and Oceania |
| `e17` | 1600 to 1800 |
| `e19` | 1800 to 1900 |
| `e20` | 1900 to 1931 |
| `mod` | 1932 to today |

The [notes on the areas](areas/README.md) say which translations we know, what makes the works hard to print, and what we did not find.

## A work

```yaml
- id: khwarizmi-algebra
  tier: A
  title:
    orig: الكتاب المختصر في حساب الجبر والمقابلة
    roman: al-Kitab al-mukhtasar fi hisab al-jabr wa-al-muqabala
    en: The short book on calculating by restoring and balancing
  date: c. 820
  years: [820, 820]
  author: Muhammad ibn Musa al-Khwarizmi (c. 780 to c. 850); ed. and tr. F. Rosen (d. 1837)
  people:
    - {who: muhammad-ibn-musa-al-khwarizmi, role: author}
    - {who: f-rosen, role: editor and translator}
  lang: [ara]
  why: Algebra takes its name from this book.
  size: 382p
  pages: 382
  claim: P
  sources:
    - name: archive.org
      url: https://archive.org/details/algebraofmohamme00khuwuoft
  group: Number and algebra in the East
```

| Field | Necessary | Meaning |
| --- | --- | --- |
| `id` | yes | The name of the record. It has small letters, digits and hyphens, 40 at most. It never changes, because links use it |
| `tier` | yes | `A`, `B` or `C`. The file [selection.md](selection.md) has the rules |
| `title` | yes | `orig` is the title in its own script. `roman` is the same title in Latin letters. `en` and `vi` are our translations of it |
| `date` | yes | The date in words, with the doubt that belongs to it |
| `years` | yes | The first and the last year that `date` names. A year before the common era is negative |
| `author` | yes | The people in words, as a reader wants to see them |
| `people` | no | The same people as links to `people/`, each one with a role. An anonymous work does not have this field |
| `lang` | yes | Language codes with three letters (ISO 639-3) |
| `why` | yes | The reason for the work to be here, in one or two sentences |
| `size` | yes | The size in words. The mark `~` shows an estimate |
| `pages` | no | The size in pages, when it is known |
| `claim` | yes | The rights code that the research gave. The gate calculates the code again from facts, and the calculation is what counts. See [rights.md](rights.md) |
| `licence` | with `O` | The open licence, as an SPDX name when there is one |
| `basis` | no | `not_renewed` or `us_government`: why a work after 1931 can be free in the United States |
| `title_search` | no | For `not_renewed`: who searched the records of renewals for this title, where, and on which date. The text cannot go into the library without it |
| `edition` | no | The edition that we read from, if it is not the first print. It has `year` for a print or `manuscript` for a manuscript that we read directly, and it can have `country` and `note` |
| `printed` | no | `false` if the work was not printed at its date and we do not know yet which print we use. The gate then asks for the edition |
| `sources` | no | Places with a copy. Each one has `name` and `url`, and `kind: text` if it is a typed text and not a scan |
| `source_note` | no | What we know about the sources in words, for example that no scan was found |
| `community` | no | `needed`, `asked`, `agreed` or `refused`, for knowledge that belongs to a community |
| `group` | yes | The subject group in the area |

The roles are `author`, `attributed`, `editor`, `translator`, `editor and translator`, `commentator`, `copyist`, `artist` and `related`. A person with the role `related` did not write a part of the edition that we use, so this person does not count for the rights.

## A person

```yaml
- id: muhammad-ibn-musa-al-khwarizmi
  name: Muhammad ibn Musa al-Khwarizmi
  born: 780
  died: 850
  years: c. 780 to c. 850
```

| Field | Meaning |
| --- | --- |
| `id` and `name` | The name in Latin letters |
| `native` | The name in its own script |
| `born` and `died` | Years. A year before the common era is negative |
| `active` | The time of work in words, when the years of life are not known |
| `years` | The years in words, when they have a doubt |
| `wikidata` | The identifier in Wikidata |
| `doubt` | What is not sure, for example two sources with different years |

The file `people/wikidata.csv` has a copy of the years that Wikidata gives for the people with an identifier. The command `mcl lists` compares them with our years and writes [the list of differences](lists/years.md). A person without an identifier is not in Wikidata, or we did not find a match that is sure.

## Where the records come from

A model wrote the records in December 2026 and January 2027 from library catalogues, scans and reference works. Many years of life and some page counts come from the memory of the model, and no person checked them against a source. So treat a record as a good start and not as a proof. If you find an error, open an issue with the form "Error" or send a pull request.
