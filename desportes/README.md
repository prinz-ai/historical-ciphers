# The Desportes letters

**Paris, 22 July 1593** · Edition by **prinz** · [Interactive edition](https://prinzai.com/desportes-1593/)

> The man who is far away speaks of it like a blind man speaking of colours.

Thibault Desportes, secretary to the Duke of Mayenne, slipped out of cipher to write that line to Girolamo Frachetta. He went straight back into cipher to explain why the Catholic League needed a truce. In three days Henry IV would abjure Protestantism at Saint-Denis.

| Letter | Read the French and English | Manuscript at the Bibliothèque nationale de France |
| --- | --- | --- |
| To Girolamo Frachetta, Mayenne’s agent in Rome | [All 33 lines and the closing](frachetta.md) | Français 3984, [f. 189](https://gallica.bnf.fr/ark:/12148/btv1b9060633d/f353.item) |
| To Pietro Aldobrandini, nephew of Clement VIII | [All 85 lines and the closing](aldobrandini.md) | Français 3984, [f. 186](https://gallica.bnf.fr/ark:/12148/btv1b9060633d/f347.item) and [f. 186v](https://gallica.bnf.fr/ark:/12148/btv1b9060633d/f348.item) |

## Two versions of the crisis

**To Frachetta**, Desportes complains that supposed friends have become outright enemies, turns down a request for a pension and predicts a truce within days. On lines 26–27, he connects a journey with Navarre’s change of religion and the removal of **500,000 écus**. The raised *c* in `5ᶜ mil escus` multiplies five by a hundred, and *mil* multiplies that by a thousand. The French verb *oster* leaves open whose money it was and who received it. The suggestion that it was a payment to Henry for converting is an interpretation of the passage.

**To Aldobrandini**, he names an extraordinary concession. Mayenne would accept Guise as king if someone could show how to defend him. Desportes then asks for a direct channel to the pope, bypassing the papal legate. In a rare moment of understatement, he says he could have filled eight times as much paper.

## One sign, two possible letters

[S. Tomokiyo’s reconstructed key](https://cryptiana.web.fc2.com/code/mayenne.htm) gives eleven pairs. Each sign can stand for either member of a pair.

```text
A/N   B/O   C/P   D/Q   E/R   F/S   G/T   H/U   I/X   L/Y   M/Z
```

Look at [Frachetta, line 6](https://prinzai.com/desportes-1593/frachetta/?view=french#f189-6), positions 18–24. These seven signs follow *nostre docteur*.

| | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Allowed | G/T | E/R | A/N | G/T | I/X | A/N | A/N |
| Reading | G | R | A | T | I | A | N |
| Alternative | G | E | N | T | I | A | N |

Both spellings fit the key. Desportes adds that the doctor “played his part better than any of the others.” A theatrical print in the *Recueil Fossard* labels a character **Doctor Gratian**. That helps choose *Gratian* while leaving open whom the nickname concealed.

A different kind of evidence settles *pape* in [Aldobrandini, line 31](https://prinzai.com/desportes-1593/aldobrandini/?view=french#f186-31). A single sign fills the gap in *pontificat du … Gregoire*. Earlier letters have the word *pape* written above the same sign. The [word-sign guide](word-signs.md) links to those examples.

## Reading the texts

The edition preserves the original spelling and a modernized French reading alongside the English translation. The sign tables distinguish ordinary handwriting from cipher. Line breaks follow the manuscript. Word divisions and much of the punctuation reflect editorial judgment.

Brackets mark additions and expansions. A [contemporary abstract](https://gallica.bnf.fr/ark:/12148/btv1b9059406b/f250.item) supplies the day `[22]` for both letters. In Frachetta line 26, `[Gondi]` is a contextual identification of a traveller. The sign itself remains unresolved. The proposed Aldobrandini text has a reading for every body word, including disclosed restorations.

- [31 notes on evidence, competing readings and corrections](notes.md)
- [22 entries on word signs, titles and abbreviations](word-signs.md)
- [379 spelling and grammar notes with line references](data/french-glossary.tsv)

## The archived edition

The [History Lab](https://prinzai.com/desportes-1593/) edition is dated **28 September 2026**, after pass 126. Both JSON files below are exact copies of its downloadable edition data. The filenames and coordinates in them refer to the online reader. The photographs remain with the source collections.

| Letter | Source data | Local copy | Source units in order |
| --- | --- | --- | --- |
| Frachetta | [History Lab](https://prinzai.com/desportes-1593/frachetta/edition.json) | [JSON](data/frachetta.json) | [2,095 units](data/frachetta.tsv) |
| Aldobrandini | [History Lab](https://prinzai.com/desportes-1593/aldobrandini/edition.json) | [JSON](data/aldobrandini.json) | [4,637 units](data/aldobrandini.tsv) |

The tables include 6,454 ordinary cipher signs. The other 278 units include word codes, passages of handwriting, corrections and marks. A row such as `f186v-8` points to folio 186 verso, line 8. Positions start at 1 on each line.

From this directory, run `python3 verify.py` to check file integrity, compare the texts and tables with the edition and repeat the two readings above. The checks establish consistency with the archived edition. Reading the ink still requires the manuscripts.

The [Cyphersolver entry](https://cyphersolver.com/desportes1593.html) documents separate work by [Paolo Rosson](https://github.com/pangoleen/desportes-1593) and [Brett Burford](https://github.com/BravoBravoIX/desportes-1593-rereading). This folder records prinz’s own edition and makes no claim of priority.
