# Torcy to d’Huxelles and Polignac, 1710

*Versailles · 3 April 1710 · prinz and GPT-6.3 Astra*

[Read the letter](Letter.md) · [Illustrated edition, 12 pages](Torcy-1710.pdf) · [All 76 lines of figures](lines.md) · [Numerical key](evidence/key.tsv) · [Sources and checks](NOTES.md)

A French official changed his mind about a phrase as he drafted a letter for Louis XIV’s peace negotiators at Geertruidenberg. He struck out *nuire à la négotiation* (“harm the negotiations”) and wrote *vous embarrasser* (“put you in difficulty”). The question was whether to distribute a reply to a political pamphlet. It was already in print.

The change survives in two places. On the left of [the French draft, f. 197v](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/c3f5f32c-6c86-4f73-ba8a-a4de31c86877), the first wording is still visible under the pen strokes. In the [British intercept](lines.md#groups-586-to-594), the last part of the sentence runs across two lines of figures.

| Position | 591 | 592 | 593 | 594 | 595 | 596 |
| --- | --- | --- | --- | --- | --- | --- |
| Figure | 77 | 486 | 521 | 705 | 5 | 648 |
| Value | vous | em | ba | ra | s | ser |

The numbers give the revised phrase, with a single *r* in *embarasser*. They also show who would make the decision. Torcy sent the paper to the envoys and would allow it to circulate if they judged it safe.

## The two copies

The [British Library copy](https://searcharchives.bl.uk/catalog/040-001950572) is in the papers of the English decipherer William Blencowe, Add MS 61575, ff. 38–41, [DECODE R8755](https://de-crypt.org/decrypt-web/RecordsView/8755). It opens in ordinary French. Just after Torcy compares the treatment of Catholic priests in England and Protestant ministers in France, the text changes to numbers.

We located a French file draft, or *minute*, in the Archives diplomatiques at La Courneuve, 54CP/223, ff. 196r–198r. It has [the date and opening](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/2160b462-245c-4372-ab55-a4d61705f6dd), [the transition to the secret passage](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/1c6d35a8-8603-4a7a-9ec1-80eb3cb97624) and [the end of the dispatch](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/c3f5f32c-6c86-4f73-ba8a-a4de31c86877). The minute had already been cited in print. [Earlier work](NOTES.md#earlier-work) identified the volume and the transcription. This edition connects the numerical passage to that draft and reconstructs the values using other letters.

## What the other letters explain

**29 March.** The envoys had considered asking Abensur to suggest a Swedish siege of Copenhagen. They decided against it. An intercepted instruction could have made France look insincere in the peace negotiations. In [their account to Louis XIV](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/60f8b5a9-a84e-4562-a762-4a856a8a527d), the name appears above `34 72 451 95`. [The same four numbers](lines.md#groups-272-to-281) open Torcy’s remarks on Abensur. The King approved the envoys’ restraint. The siege proposal itself is in the earlier report.

**10 and 13 April.** The envoys [acknowledged receipt](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/v9c0m6wb14lf/21e6eee0-77cc-49d1-af1e-74b7ebae00d9) of the printed piece. Their [verdict three days later](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/v9c0m6wb14lf/75961710-da82-4af5-8f1a-fcc546e20462) singles out a portrait of Marlborough “too true to life” and a passage revealing the French court’s fear of the kingdom’s Estates-General. These comments concern the first reply. Torcy was still holding a second reply concerning a letter to “Milord”. The titles have yet to be established.

## How much is recoverable

The French file draft supplies the sense of **all six passages**. The reconstructed table is partial. Some figures could be copying errors, and some values depend on the draft alone.

| Evidence | Result |
| --- | --- |
| Recorded positions | All 690 aligned, with their original figures |
| Different numbers in the intercept | 285 |
| Values with a supporting use in another letter | 273, accounting for 676 positions |
| Of those positions | 4 probable fillers, 10 disputed uses, 662 other positions |
| Context or draft only | 12 numbers at 14 positions, including the literal date 25 |
| Mechanical comparison with the draft | 94.81% character similarity using one fixed value per figure |

Coverage and character similarity measure different things. The [stricter French reading](evidence/marked-fr.txt) marks even supplied endings. CypherSolver’s word-counting script gives **87.5%** on this text, counting only the passage in figures. Under its 95% rule we propose *read in part*. The [full explanation](NOTES.md#three-different-checks) distinguishes these figures from a claim of accuracy.

The British images in DECODE required authentication. We used the project’s checked transcription. For the French side we examined the public scans directly. The [review sheet](evidence/review.tsv) identifies the places to revisit in the British manuscript.

## Explore the evidence

- [Download the interactive reader](https://github.com/prinz-ai/historical-ciphers/raw/refs/heads/main/torcy-1710/Torcy-1710.html) and open the saved HTML file in a browser. It works offline with 46 French scans. If the browser displays source text, use Save As. Search `Abensur`, `599` or `#632`. In **Evidence**, try reading the third line of the [25 April dispatch](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/v9c0m6wb14lf/dad9b9b2-b4b6-45c8-8ab2-f87d46a0023a) before revealing its French.
- [French text](evidence/french.txt) · [English translation](evidence/english.txt) · [Transcript of the French minute](evidence/minute.txt)
- [Recorded groups](source/torcy_groups.txt) · [Unedited decryption](evidence/decryption.txt) · [Word-by-word alignment](evidence/words.tsv) · [All 690 positions](evidence/occurrences.tsv)
- [168 comparison extracts](evidence/parallels.tsv) · [358 numbers across the documents](evidence/vocabulary.tsv) · [The separate test of nine lines](evidence/trial.tsv)

## Check the edition

Run `python3 verify.py` from this folder with Python 3.9 or later. It uses the standard library and works offline. It checks the recorded groups, key, alignment, translations, comparisons, embedded scans, arithmetic and file digests. Manuscript readings still require judgement.

Archives du ministère des Affaires étrangères, France, 54CP/223–225, Hollande, 1710. [Image credits and source licence](NOTES.md#sources-and-reuse) · [Return to historical ciphers](../README.md)
