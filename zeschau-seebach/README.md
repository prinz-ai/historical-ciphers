# Zeschau to Seebach, 1841–1843

**Proposed decipherment by prinz and GPT-6.3 Astra** · Dresden to St Petersburg · [Published here 13 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/0a42847158f3a24272fc19268759c0e0f8c3474e) · [Cyphersolver № 53](https://cyphersolver.com/zeschau1841.html)

[Read the four letters](letters.md) · [Download the bilingual PDF](Zeschau-Four-Letters.pdf) · [Eight illustrated examples](Zeschau-Excerpts.pdf) · [Inspect the key](evidence/key.tsv)

In June 1842 the King of Saxony granted his envoy in St Petersburg four months’ leave to visit the baths. Before he left, the envoy had to pack a chest, tie it up, seal it and leave it with a friendly diplomatic mission. Dresden wanted the original receipt.

One item on the packing list was `796 43 86 09 593`. It spells *Chiffre*, the very cipher used to send the instructions.

## The four letters

Saxony’s foreign minister, Heinrich Anton von Zeschau, wrote to Albin Leo von Seebach in French and German. In all four letters he switched between plain writing and numbers, sometimes in mid-sentence. We can read much of all five encrypted passages with one working key. We submitted the letters as **read in part**.

| Dispatch | Language | What Zeschau wanted to know or have done |
| --- | --- | --- |
| [18 January 1841](letters.md#18-january-1841) | French | Find out where the [missing coins](letters.md#cipher-a625) went. Watch for a diplomatic realignment that could end France’s isolation. |
| [6 April 1842](letters.md#6-april-1842) | French | Send intelligence on [Central Asia and British concerns in the East Indies](letters.md#cipher-p44). |
| [13 June 1842](letters.md#13-june-1842) | German | Place the [sealed chest](letters.md#cipher-j0) with a friendly legation. Give the remaining files to Consul Gütschow and send a duplicate inventory. |
| [26 October 1843](letters.md#26-october-1843) | German | Report how St Petersburg viewed [recent events in Greece](letters.md#cipher-o0), probably the constitutional uprising in Athens. |

## How we read the numbers

Brice Dudout worked out where the signs end. Read across line breaks. Take four digits if the next pair is `00`, `55` or `77`. Otherwise take three if the first digit is `2`, `5`, `7` or `9`, and two in all other cases. This divides the 5,703 digits in our transcription into 2,006 signs of 191 different kinds.

A faint pencil annotation in the first letter suggested that `746` meant *que*. Two French snippets helped us try out the neighbouring signs.

| Figures | Proposed values | Reading |
| --- | --- | --- |
| `248 968 746 216` | de · quel · que · s | *de quelques* |
| `248 216 968 216` | de · s · quel · s | *desquels* |

If `216` stood for *s*, what could we do with it in German? Near the start of the June passage, the pair `11 216` occurs twice. Both instances line up with *ts* in *Gesandtschafts-*, the start of a compound referring to the diplomatic mission.

~~~text
533 791 66 14 11 216 796 288 11 216   588 796 43 86
 ge  sa  n  d  t   s  ch  af  t   s    ar  ch  i  f
~~~

That gives *Gesandtschaftsarchif*. We read it as *Gesandtschafts-Archiv*, the legation archive. The signs for *ch*, *i* and *f* turn up together again in the packing list. The next sign, `09`, seems to tell the reader to **repeat the preceding output**. It works even when that output is a whole syllable.

| Passage | Figures | Output | Reading |
| --- | --- | --- | --- |
| June, J94 | `796 43 86 09 593` | ch · i · f · **f** · re | *Chiffre* |
| October, O77 | `791 38 09 714 66` | sa · m · **m** · el · n | *sammeln* |
| January, B330 | `523 7784 09 988 38 296 216` | en · me · **me** · te · m · p · s | *en même temps* |

The same nine signs that give *de l’Asie centrale* in the April letter also occur with those values in German. And in June the encrypted `593 561 246 564 66 248` yields *re · gi · st · ra · n · de*. A few lines farther down, Zeschau writes *Registrande*, meaning a register, in plain German.

## A check across a page break

Our January transcription broke off at [*revenir sur ce su…*](letters.md#cipher-b401). We expected *sujet*. Before seeing the next page in full resolution, we listed five possible ways to encode the ending *jet*. One was `430111`. The previously missing line began with exactly those six digits. The sign `43` does duty for both *i* and *j* here.

We recorded the predictions in local research notes. The [account of the test](evidence/NOTES.md#how-we-obtained-the-key) includes all five candidates. The test was never publicly registered.

## What remains open

The final 33 digits in January and 60 in June remain unexplained. Shorter groups in April and October also lack a verbal reading. One noun in the packing list is still missing. The two supposed French parallels for `5531` turned out to be `531` when we checked the handwriting. Several country names rely on context. For example, `928` could mean Germany or Europe.

The [editorial comparison](evidence/changes.txt) shows where we supplied letters or changed the mechanical output. The [research notes](evidence/NOTES.md#remaining-gaps) explain disputed readings, including the two signs for which we tried different French and German values.

## Check the work

Run `python3 zeschau-seebach/verify.py` from the repository root. The [script](verify.py) checks the files in this archive, redivides the five streams of digits and applies the French or German column of the key. It compares the result with our tables, including the doubtful readings. The translations and editorial repairs remain matters of judgment.

We submitted the 10 December edition for review on 11 December 2026. The [bilingual text](evidence/Zeschau-Letters-prinz.txt) and [evidence archive](Zeschau-Evidence-prinz.zip) reproduce that submission with updated headers and checksums. Import each column as text to preserve leading zeroes.

| File | Contents |
| --- | --- |
| [Guide](evidence/GUIDE.md) | Reading order, grouping rule, repeat instruction and verification steps |
| [Numerical rows](evidence/lines.tsv) · [Signs](evidence/signs.tsv) | All 101 rows, each group’s position in the manuscript and the literal output |
| [Working key](evidence/key.tsv) · [Aligned readings](evidence/spans.tsv) | All sign types and the 249 short passages used to compare proposed readings with the figures |
| [Editorial changes](evidence/changes.tsv) · [Continuous paragraphs](evidence/changes.txt) | Additions, deletions and unresolved signs |
| [January revisions](evidence/January-changes.tsv) · [Pencil marks](evidence/pencil.tsv) · [Doubts](evidence/doubts.tsv) · [Second readings](evidence/twelve.tsv) | Corrections to the transcriptions and evidence for alternatives |
| [Archive checksums](evidence/SHA256SUMS.txt) | SHA-256 digests of the bilingual text and twelve supporting files |

## Sources and credit

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, **10731 Sächsische Gesandtschaft in Russland, Nr. 12**, *Ministerialdepeschen*. We consulted [R5005](https://de-crypt.org/decrypt-web/RecordsView/5005), [R5006](https://de-crypt.org/decrypt-web/RecordsView/5006), [R5007](https://de-crypt.org/decrypt-web/RecordsView/5007) and [R5008](https://de-crypt.org/decrypt-web/RecordsView/5008) through DECODE. The June manuscript gives 1842, though its catalogue title says 1846. No manuscript images are included.

[Daniel Bourdeau](https://github.com/dbourdeau/cyphersolver/tree/f07cbc07cd0457312c2a5be5b80e62344764b528/targets/zeschau1841) transcribed the January numbers and identified traces of pencil decipherment. [Brice Dudout](https://github.com/dbourdeau/cyphersolver/pull/401) published the grouping rule, crediting Fable 5.2. [NoAutopilot](https://github.com/NoAutopilot/cipher-lab/tree/b5a60a87a35ec9df2947c488b7f603a044fba2ab/ciphers/zeschau-seebach-1841/transcription) transcribed the other three letters. A [separate team](https://github.com/prabal-rje/branicki-1757/blob/d0bff954ac135ad385c2a5b872d0ab7f13fcedf7/zeschau-1841/README.md) announced a sealed partial reading of January on 11 November 2026. We worked independently of that sealed reading.
