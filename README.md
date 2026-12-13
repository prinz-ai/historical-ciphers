# Historical ciphers

**A research archive by [prinz](https://prinzai.com/history-lab/)** · Six letters and two radio messages, 1593–1918

[German radio intercepts](1918-radio/README.md) · [The Desportes letters](desportes/README.md) · [The Saxon dispatches](zeschau-seebach/README.md) · [Check the readings](#check-the-readings)

These are the ciphers we’ve worked on, in the order we read them. Each entry links to the sources, translations and evidence, including the places where we still have to guess.

## 1–3 September 2026 · German radio intercepts (1918)

**prinz and GPT-6 Astra** · [How ADFGVX worked](1918-radio/README.md) · [Original articles](https://prinzai.com/history-lab/wwi-german-radio-messages/)

- **Reconstructed 1 September** · **[RICHI-240 · The Alpine Corps and Versecz](1918-radio/richi-240.md)** · The header promised 240 symbols. Only 220 survived. Placing the missing block after the fourth line brought out German place names and a report that Serbian forces had entered the town.
- **Verified 3 September** · **[RICHI-170 · An English cruiser at Sevastopol](1918-radio/richi-170.md)** · A key dated to December worked on a November intercept. A ship’s log helped resolve a garbled date.

Both entries preserve the original readings alongside later checks and corrections. The order of two division numbers in RICHI-240 remains open.

## 28 September 2026 · The Desportes letters (1593)

**prinz** · [Edition of both letters after 126 passes](desportes/README.md#the-archived-edition)

Three days before Henry IV converted to Catholicism, the Duke of Mayenne’s secretary wrote two letters from Paris. His formal account for the pope’s nephew and his complaints to a friend in Rome tell different sides of the same story.

- **[To Girolamo Frachetta](desportes/frachetta.md)** · Friends have turned into enemies, a pension has fallen through, and a tiny superscript changes the amount of money at stake to [500,000 écus](desportes/notes.md#a-tiny-raised-c-half-a-million-écus).
- **[To Pietro Aldobrandini](desportes/aldobrandini.md)** · Mayenne could accept Guise as king if someone could explain how to defend him.

Each ordinary sign allows **two** letters. Even with S. Tomokiyo’s reconstructed key, seven marks after *nostre docteur* can spell either GRATIAN or GENTIAN. [Why a theatrical print helped](desportes/README.md#one-sign-two-possible-letters) · [Word signs](desportes/word-signs.md) · [Annotated French and English edition](https://prinzai.com/desportes-1593/)

## 7 December 2026 · Zeschau to Seebach (1841–1843)

**prinz and GPT-6.3 Astra** · [The four letters](zeschau-seebach/letters.md) · [Bilingual PDF](zeschau-seebach/Zeschau-Four-Letters.pdf) · [Eight worked examples](zeschau-seebach/Zeschau-Excerpts.pdf)

Our first working edition covered all four letters. One table of letters and syllables unlocked passages in both French and German. The first January transcription broke off at *sur ce su…*. We listed five possible endings for *sujet*, including `430111`. [The next page began with exactly those six digits](zeschau-seebach/README.md#a-check-across-a-page-break).

| Dispatch from Dresden | What was in cipher |
| --- | --- |
| [18 January 1841](zeschau-seebach/letters.md#18-january-1841) | Where had the missing coins gone? Which alliance might end France’s isolation? |
| [6 April 1842](zeschau-seebach/letters.md#6-april-1842) | Reports on Central Asia and the East India Company |
| [13 June 1842](zeschau-seebach/letters.md#13-june-1842) | How to secure the legation archive during the envoy’s absence |
| [26 October 1843](zeschau-seebach/letters.md#26-october-1843) | What did St Petersburg make of events in Greece? |

In June 1842, Saxony’s envoy in St Petersburg was about to leave for four months at the baths. His instructions told him to pack the confidential papers in a sturdy chest. One of the items on the list was written as `796 43 86 09 593`.

[![796 gives ch, 43 gives i, 86 gives f, 09 repeats f, and 593 gives re. Together they spell Chiffre.](chiffre.svg)](zeschau-seebach/letters.md#cipher-j0)

*Chiffre*. The cipher itself. The minister also wanted [a receipt for the chest](zeschau-seebach/letters.md#cipher-j241).

We revised the text through 10 December and submitted it as a **partial reading** on 11 December. The [working key](zeschau-seebach/evidence/key.tsv), [line-by-line output](zeschau-seebach/evidence/lines.tsv) and [editorial changes](zeschau-seebach/evidence/changes.txt) let you see what we supplied. The [research notes](zeschau-seebach/evidence/NOTES.md#remaining-gaps) identify the gaps and credit the earlier transcriptions, pencil clues and grouping rule.

## Check the readings

Run all three checks from the repository root with Python 3.9 or later. They work offline with the standard library.

```sh
python3 verify.py
```

| Check | What it tests |
| --- | --- |
| [Radio](1918-radio/verify.py) | Deciphers and re-encrypts the two intercepts. Tests all 120 assignments of the five unknown digit labels in the RICHI-240 square. |
| [Desportes](desportes/verify.py) | Compares 118 lines and 6,732 recorded units with the archived edition, including the choice of letters within each pair. |
| [Zeschau–Seebach](zeschau-seebach/verify.py) | Regroups 5,703 digits, applies the key and compares every sign and all 249 literal readings with the submitted tables. |

These tests can catch a transcription mismatch or a calculation error. Historical interpretation still needs other evidence. The source notes in each folder give the references, competing readings and credits. Manuscript photographs remain with the source collections.
