# How to check the five Slovak telegrams

Five readings of Slovak Ministry of Foreign Affairs (MZV) telegrams, checked on 16 December 2026. The four September cables relate to the Slovak National Uprising. The August cable surfaced during the search for reused keys.

| HCPortal | MZV case | Destination | Date | Transposed letters | Visible groups |
|---|---|---|---|---:|---:|
| [410](https://crypto.hcportal.eu/dashboard/cryptograms/410) | 80263 | Bern | 10 Sep 1944 | 435 | 88 |
| [411](https://crypto.hcportal.eu/dashboard/cryptograms/411) | 80264 | Bern | 10 Sep 1944 | 265 | 54 |
| [414](https://crypto.hcportal.eu/dashboard/cryptograms/414) | 80267 | Stockholm | 11 Sep 1944 | 455 | 92 |
| [415](https://crypto.hcportal.eu/dashboard/cryptograms/415) | 80268 | Stockholm | 11 Sep 1944 | 280 | 57 |
| [393](https://crypto.hcportal.eu/dashboard/cryptograms/393) | 80226 | Bern | 7 Aug 1944 | 95 | 20 |

[Collection overview](README.md) · [Work log](WORKLOG.md) · [Search code](solve/)

## First look

* [Bern-Stockholm-1944.pdf](Bern-Stockholm-1944.pdf) contains the translations and readings, the rank rows and literal output, and the historical sources.
* [Telegram-reader.html](Telegram-reader.html) runs offline in a browser with JavaScript. Select a Slovak word or a specific letter to follow it through the grids. Select a disputed letter for a photograph detail. The links to complete photographs and documentary sources require internet access.
* [5489.md](5489.md) and [5488.md](5488.md) are standalone research notes for the two separate catalogue entries. They include the transcriptions, plaintexts, translations, keys, caveats and source references.
* [readings/](readings/) has one bilingual file per message. [checks/](checks/) has the letter-by-letter TSV maps. [keys.json](keys.json) gives rank rows and extraction orders for each key. [sources.tsv](sources.tsv) records source photograph addresses, archival boxes and SHA-256 checksums. [status.tsv](status.tsv) records the solution checks and hashes of the public responses.
* [data/](data/) keeps first-pass transcripts, reviewed transcripts, literal output, unaccented editorial text and the four search guesses separate. Bare numeric filenames are the reviewed transcriptions. Each file ending in *-first.txt* preserves the earlier reading used by the solver. Corrections following the decipherment were never silently fed back into that input.
* [logs/](logs/) records completed checks. The implementation and inputs are present so that the logs can be tested.

## Quick checks

Run these commands in the `slovakia-1944` directory or in the extracted archive with Python 3.9 or later and assertions enabled. Only the standard library is needed. These checks work offline and do not need the compiled search program.

~~~sh
python3 verify.py --details
python3 trials.py
python3 rotations.py
~~~

The verifier uses numerical rank rows to re-encrypt literal text, and an independent letter-coded column map to read the sheet backwards. It checks both transcriptions and every editorial discrepancy. There are 1,435 transposed letters in September. Inserting the four indicators in position nine gives exactly 291 groups. The August dispatch has another 95 transposed letters and its own five-letter indicator in position eight. The numeric headers are outside these counts. HCP 289 and 311 serve as controls. Both already had clear counterparts in the catalogue.

Positions in the documentation start at one. A rank row lists the rank above each column starting at the left. An alphabetic order string instead lists columns in extraction order, with A for the leftmost column. To change the starting rank, rotate the whole numerical row until that rank is first. The transfer checks use all three rows, without a permutation search on the new telegram. The script rotations.py compares every combination of cyclic row shifts against letter pairs in the published Madrid text. This retrospective ranking uses the first transcriptions. The shared language of these cables makes this an exploratory comparison.

## Reproduce the search

Use a recent GCC toolchain with C++17 and OpenMP on Linux. The scripts invoke a local executable named solver. A complete search takes several minutes on a typical computer.

~~~sh
g++ -std=c++17 -O3 -fopenmp solve/bp.cpp -o solver
python3 recover.py --wide
python3 masking.py
python3 chain.py
~~~

**Fixed trial searches.** Each run of recover.py --wide tries every triple of widths from 16 to 22 with each common starting rank from 1 to 9. This gives 3,087 searches per input. Omitting --wide fixes the common rank and still tries all 343 width triples. The four rows of the log below use the actual guesses provided in data/. No column permutation is supplied.

| HCP | Source of the trial | Best matches | Next | Full key recovered with 10% withheld | Correct withheld letters |
|---|---|---:|---:|---:|---:|
| 289 | surviving 1943 archival draft | 105/170 | 46 | 8 of 10 | 87/170 |
| 411 | shortened published Madrid reading | 219/265 | 63 | 8 of 10 | 179/265 |
| 414 | edited 410 with a 17-letter offset | 263/455 | 65 | 10 of 10 | 263/455 |
| 415 | modified Madrid reading | 211/280 | 61 | 10 of 10 | 211/280 |

The scores measure agreement with imperfect guesses. Each key decrypts every transposed letter. The word counts below treat all editorial changes conservatively. The selected trials came from exploration and are reconstructed by trials.py. HCP 289 includes a variant of the word týždne missing the d and a provisional STOP. HCP 411 removed 11 letters starting at zero-based offset 176. HCP 415 used odvetu in place of pomstu and spomenutých where the final reading has uvedených. The HCP 414 trial used 17 U letters, the edited unaccented 410 and three E letters.

**Withheld characters.** The program `masking.py` fixes widths, ranks and the chosen guesses, then masks every tenth ciphertext letter in turn. It selects the most visible matches across 18 settings, re-encrypts the guess and counts correct predictions only at the masked positions. The last column includes failed trials. This retrospective test measures robustness at chosen settings. Small differences in floating-point arithmetic can change the output of this heuristic search.

**Rebuild the evidence chain.** The program `chain.py` uses only the first-pass ciphertexts, a transcription of the 1943 Bern draft and the published Madrid reading. It does not open keys.json, the stored guesses or any of the five target readings. The previously identified common ranks are fixed. The four searches cover 343 possible width triples per guess. These are retrospective tests using the indicated parameter ranges. Their scores can differ from the fixed-trial searches.

1. Try four variants of the 1943 draft, recover its key, and rotate its rank rows from 2 to 3. Decrypt Bern 80263 directly.
2. Try all 21 offsets for inserting this raw, uncorrected Bern output into a 455-letter trial. It supplies the Stockholm 80267 key, even with transcription errors in the Bern text.
3. Remove the Madrid-specific instruction. Test 15 locations for omitting 11 more letters to make a Bern-length trial. Rotate the resulting 80264 key to rank 2 to read the separate August passport order.
4. Use the Madrid text with X separators, the original word pomstu and final padding to recover the 80268 key.

The separate runs chain.py long and chain.py short correspond to the logs. Their recovered orders agree with the fixed trials. They reconstruct the search using a different set of guesses.

## Counting words

The transcription, literal output and reading are distinct. Capitalisation, accents, punctuation, word division and X separators do not affect the count. We count each abbreviation and each separately written number word once. We exclude any word containing a supplied or changed letter, even if the parallel telegram supports the correction. The five [readings](readings/) show all such letters in square brackets. English brackets mark the corresponding sense.

| Record | Body letters | Changes to the first transcription | Editorial letters | Words without a repair | Share |
| --- | ---: | ---: | ---: | ---: | ---: |
| [410](readings/410.md) | 435 | 1 | 15 | 68 of 82 | 82.9% |
| [411](readings/411.md) | 265 | 0 | 5 | 40 of 45 | 88.9% |
| [414](readings/414.md) | 455 | 7 | 3 | 81 of 84 | 96.4% |
| [415](readings/415.md) | 280 | 0 | 2 | 45 of 47 | 95.7% |
| [393](readings/393.md) | 95 | 1 | 1 insertion | 19 of 20 | 95.0% |

The two September Bern cables fall below the [95% threshold](https://github.com/dbourdeau/cyphersolver#conventions). The other three meet it. The difference between a decryption and a reading is especially visible in Bern 80263. Its 15 changes affect 14 words because *domácich* needs two letters. The figure depends on the reviewed image transcription. The notes and the [offline reader](Telegram-reader.html) preserve the earlier versions.

## Limits and interpretation

A valid permutation can always be inverted. The persuasive evidence is that rotations transfer between distinct documents, the archive drafts agree, the long texts recover divergent but coherent versions and both end POKRACUJEM, and the August reading independently recovers a file number and a specific instruction. The digit before the apparent length correlates with reused Bern key sets in these examples. The files do not establish a general key distribution policy.

The September readings use 25 proposed one-for-one letter repairs after the documented review of the scans. Their exact positions and both versions are included. The August text also has a bracketed M in the reading copy only. “Vaše 21” on the sheet and “DVA DVA” in the plaintext are both recorded. Bern 80264 reads 3370 above 270 observed letters. No missing material has been invented.

The charges against Beneš, the denial of Czech troops and the story about Tiso are statements of the wartime regime. A [31 August U.S. diplomatic cable](https://history.state.gov/historicaldocuments/frus1944v03/d462) corroborates an appeal for assistance and reports a different account of how the timing was decided. A [Reuters report in The Bombay Chronicle, 2 September 1944, p. 2](https://archive.org/details/india.history.resource.11146/page/n1/mode/1up) concerns a London communiqué on Slovakia. The precise wire summarized by Polyák remains unidentified. For an external account of the uprising, see the [U.S. Holocaust Memorial Museum](https://encyclopedia.ushmm.org/content/en/article/the-holocaust-in-slovakia).

## Prior work

* [Antal, Zajac and Grošek, HistoCrypt 2020](https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf), especially pp. 22–23 and 28, for the R / XQ system.
* [HCP 289](https://crypto.hcportal.eu/dashboard/cryptograms/289) for the July 1943 Bern calibration, [HCP 311](https://crypto.hcportal.eu/dashboard/cryptograms/311) for a further Bern control, and [HCP 388](https://crypto.hcportal.eu/dashboard/cryptograms/388) for the 80216 passport instruction.
* [JOPPA5, HCP 409](https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-409/SOLUTION.md) for the already deciphered Madrid Kryha message. The included 409 editorial text is from the [published HCPortal record](https://crypto.hcportal.eu/dashboard/cryptograms/409).
* [Earlier HCP 393 attempt](https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-393/SOLUTION.md) explicitly reported no solution. The HCPortal records, [AI register](https://ai.hcportal.eu/register/) and [Cyphersolver 5488](https://cyphersolver.com/solve/5488.html) and [5489](https://cyphersolver.com/solve/5489.html) yielded no prior solution for these five targets as of the checks. This cannot rule out an unindexed or private reading.
