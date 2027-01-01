# Rights

This file says which texts can be in the library. It is a working rule and not legal advice.

## The codes

| Code | Meaning on 1 January 2027 | In the library |
| --- | --- | --- |
| `P` | Free in the United States, and all contributors died in 1956 or before | The full text |
| `O` | The holder gave an open licence that permits copies and translations | The full text, with that licence |
| `U` | Free in the United States, but a contributor died after 1956 | A record and a link |
| `L` | Free where the term is life plus 70 years, but not in the United States | A record and a link |
| `C` | In copyright | A record and a link |
| `?` | Not known | A record and a link, until somebody finds the facts |

A contributor is the author, the editor whose notes we copy, the translator whose words we copy, or the artist of a figure.

## The reasons

- **United States.** A work that was published in 1931 or before is free since 1 January 2027. A work that was first published in the United States from 1932 to 1963 is free if nobody renewed the copyright after 28 years ([Circular 15a](https://www.copyright.gov/circs/circ15a.pdf)). A work that came out first in a different country can have its rights back ([Circular 38B](https://www.copyright.gov/circs/circ38b.pdf)), so we do not use that rule for it. A work that an employee of the United States government wrote as part of the job is free.
- **Europe and most other countries.** The term is the life of the author plus 70 years.
- **Vietnam.** The term is the life of the author plus 50 years. The name of the author and the integrity of the work have protection without an end. So each page names the author and marks each change.
- **Modern critical editions.** The choices of a modern editor can have their own protection. So we use the old edition or the manuscript, and we do not copy a modern text that an editor reconstructed.
- **Typed texts.** The printed page and a typed text of it have different rights. If a typed text has a closed licence, we do not use it, and we type our own text from the page.

## The gate

The command `mcl gate` calculates the code. Nobody types it. It needs these facts, each one with a source:

1. the year and the country of first publication;
2. the year of death of each contributor;
3. the edition that we use, with its year and its editor;
4. for an open licence, the address of the licence;
5. for a work that is free because nobody renewed it, the lists that we searched.

If a fact is missing, the answer is `?`, and the gate says which fact. The command `mcl gate <id>` shows the facts of one work. These rules are in the program:

- An unknown year of death is enough only if the edition is 150 years old or more, or if the person worked so long ago that the person cannot have died after the limit.
- If we read an old work from a later edition, the record must name the editor of that edition.
- If we read directly from a manuscript, the country of the print does not matter, and the term of life plus 70 years counts.
- A work that nobody renewed needs a search for its title before the text goes into the library. The field `title_search` says who searched, where and when.

A text goes into the branch `main` only if the gate gives `P` or `O` and the research gave `P` or `O` too. If the two do not agree, somebody must find the reason first.

Each January the gate uses the new year. The command `mcl lists` writes these lists:

- [free works of tier A](lists/free-tier-a.md);
- [works where the research and the gate do not agree](lists/differences.md);
- [works that get a different code next January](lists/january.md);
- [people whose years are not the same in Wikidata](lists/years.md).

## Knowledge that belongs to a community

Some records are free in law because the law protects the collector and not the people who had the knowledge. Examples are khipu from graves, winter counts, and sea charts of the Marshall Islands. For such a work, the field `community` has one of the values `needed`, `asked`, `agreed` or `refused`. The full text needs the value `agreed`. The record names the maker first and the collector second.

## Removal

If you hold rights to a text here, open an issue with the form "Rights". We remove the text in 48 hours and look at the facts after that.
