# Tests of the second reading

A second reading can miss errors. We measure how many. A program puts known errors into a copy of a text, and a new reader compares this copy with the images of the source. The reader does not know that the errors are there. Then we count how many of them are in the list of the reader. [Make a text](make-a-text.md#test-the-reader) has the steps.

All readers in this table are the model Claude Opus 5.6. No person was tested yet.

| Date | Work | Script | Pages | Planted | Found | Letter | Lost word | Negation | Order | Sign | Other places | Time | Tokens for one page |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027-01-03 | al-Khwarizmi, *Algebra*, 1831 | Arabic | 15 | 20 | 18 | 6 of 7 | 7 of 7 | none | 5 of 6 | none | 3 | 3 min | 4,100 |
| 2027-01-03 | Euler, *Königsberg bridges*, 1741 | Latin | 13 | 20 | 18 | 5 of 5 | 5 of 6 | 4 of 4 | 4 of 5 | none | 0 | 2 min | 8,700 |
| 2027-01-03 | *Treviso Arithmetic*, 1478 | Latin, early print in Venetian | 23 | 20 | 20 | 6 of 6 | 5 of 5 | 3 of 3 | 6 of 6 | none | 0 | 4 min | 2,400 |
| 2027-01-03 | Aryabhata, *Aryabhatiya*, 1874 | Devanagari | 33 | 20 | 20 | 7 of 7 | 6 of 6 | none | 7 of 7 | none | 0 | 2 min | 2,600 |
| 2027-01-03 | *Sunzi suanjing*, 1084 | Chinese | 85 | 20 | 20 | 10 of 10 | 1 of 1 | none | 9 of 9 | none | 10 | 8 min | not known |
| 2027-01-03 | Noether, *Idealtheorie in Ringbereichen*, 1921 | Latin, German with many formulas | 43 | 20 | 20 | 6 of 6 | 3 of 3 | 4 of 4 | 3 of 3 | 4 of 4 | 4 | 6 min | 3,500 |

"Other places" are places in the list of the reader that we did not plant. We look at each of them. Some are real errors of our text, and the log of the work says what we did.

## What the numbers say

- The readers found 116 of 120 planted errors.
- They found 40 of 41 wrong letters and digits, 27 of 28 lost words, all 11 lost negations, 34 of 36 pairs of words in the wrong order and all 4 changed signs in formulas.
- Of the four errors that they missed, two are pairs of words in the wrong order. A sentence in Arabic or Latin often stays correct after such a change, so it is easy to read past it.
- The third is the letter ع with a dot too many, which makes it غ. The fourth is a word in the title of the paper of Euler. The reader saw that it was missing, but did not write it in the list.
- The Arabic reader named three places that we did not plant. One of them was an error of our text, and it is corrected.
- One lost negation in the Venetian text was the last part of a divided word, *milione*, and not a real negation. The program no longer makes this mistake.
- In the Sanskrit text the program first counted 18 of 20. Two lost words stood at the end of a half verse, and the reader gave the words before the gap only. Nothing but the sign । or ॥ follows there, so the program now accepts this answer. The counts of the three older tests stay the same.
- The Chinese reader named ten places that we did not plant, and it was right each time. The maker started from a typed text and then compared it with the images, and at these places the typed text stayed. So a maker that starts from a typed text needs the second reading more than others. In the other tests the readers named only three places in all.
- In the Chinese text the program first counted 19 of 20, because the answer of the reader ran over a new line. Chinese has no spaces, so the program now accepts this. The counts of the four older tests stay the same.
- The German reader named four places that we did not plant. One of them was an error of our text: a letter in Fraktur that lost a stroke in the black and white images of the first comparison. The reader had a grey scan and saw the stroke.
- In the German text the program first counted 19 of 20, because the reader wrote the block and added the number of the footnote in brackets. The program now accepts this. The counts of the five older tests stay the same.

## What the numbers do not say

- In the Sanskrit print the verses fill only a small part of each page, and the rest is a commentary that we do not have. So the tokens for one page are low.
- The count of tokens for the Chinese test was much too low for 85 images, so we do not give it.
- One test has only 20 errors, so the real rate can be clearly higher or lower than in the table.
- The planted errors are of simple kinds. A wrong reading that makes good sense is harder to find, and the test does not measure it.
- The maker and the reader are the same model. They can make the same error at the same place, and then the second reading does not find it.
- The readers were asked to look for letters, lost words, order and digits. A reader with a less exact task will find less.
- The test measures the reading of the original. It does not measure errors of meaning in a translation.
