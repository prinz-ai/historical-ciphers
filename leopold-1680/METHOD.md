# From the ink to the reading

The result is a reconstruction of the message and much of the key. It does not establish every word, the exact spelling of each syllable, or the full original cipher table.

## Inputs

The [numerical transcription](original/transcription.txt) and [partial stroke index](original/strokes.txt) are unchanged. The question marks at positions 59, 135, 168, 179 and 233 come from the source. For each row the additional [mark index](original/marks.txt) gives approximate group centers on the 803 × 1200 reproduction and a mark for each numeral. Coordinate measurements are for navigation. They do not measure the pen strokes precisely.

| Mark | Count | Treatment |
|---|---:|---|
| `x` | 233 | One crossing. Read as a letter or syllable. |
| `?` | 1 | Blotted 120? at 19.2. Provisionally treated like a crossed sign. |
| `.` | 13 | Nine one-off candidates for words or expressions, plus four instances of 224. |
| `=` | 3 | Apparent double strokes at 6.4, 15.3 and 19.10. Treated as deletions. |

A stroke and the absence of a stroke matter even when the numeral is identical. Unbarred 36 occupies a likely word slot. Crossed 36 gives E in three places. All four 224s are in gaps. Giving them no letters permits *intento* at 19.9–19.14. Punctuation alone is a poor explanation for the 224 inside a word. A technical function beyond our decision to read it silently remains possible.

[The key](edition/key.tsv) records the type of evidence for each entry. The only different numerical reading is at position 214. The source has 13, normally PU, which gives *ypu de*. We propose 43 here to read *yr de*, now *ir de*. The upper stroke could belong to a 4. A slip by the writer or a different interpretation of the digits remains possible.

The [aligned reading](results/reading.tsv) is generated before editorial spaces are inserted. The column `original` retains the source number with any original question mark. The column `key_number` is the entry used for this edition. The `output` column includes tentative guesses. The `unamended` column shows the unit before the 214 correction, with unbarred words still represented by numbers. The `guarded` column retains numbers for all disputed cases. The `uses` column lists other occurrences of the same applied entry including the current one. Counts of repeated signs include the proposed correction. The [word index](results/words.tsv) is editorial.

## How the reading emerged

Removing the spaces between words makes a letter substitution and a syllabary difficult to distinguish. A test on a [1699 letter between the same correspondents](comparisons/vienna_1699.txt) was useful. We split its normalized words into common consonant-vowel and vowel-consonant groups, then replaced the units with randomly permuted numbers. That example produced 249 groups. CO followed by N occurred six times, just like 62 followed by 39 in the Prague text. This suggested a possible reading. Many other pairs remained possible at this stage.

For the successful searches we used 3,648,979 normalized letters of historical Spanish, with surviving word divisions, from two volumes of letters to and from Philip IV and two volumes of diplomatic documents. The conversion folds v into u and j into i. The model learned from artificially encoded fragments. Its input features describe frequency, repeated neighboring pairs and recurring occurrences of the same sign. It receives no number magnitudes or plaintext labels for the Prague document.

A second program scored candidate readings with unigram, bigram, trigram and four-unit frequencies. It changed single values and swapped groups of short sequences drawn from the historical sample. It allowed several signs to stand for a common letter or syllable. A small population of high-scoring solutions supplied starting points for later searches.

1. The first flexible search, `flex1`, had no fixed letter values. It could use vowel-plus-L or vowel-plus-N endings. One output contained `enuenecia`. Another gave `concientoyconmasacientocon`. This second spelling suggested the wordplay on *concierto* and *acierto*. The search inventory did not yet allow ER.
2. We enabled vowel-plus-R endings and tried a search with the nine values of the proposed phrase fixed. The result in `acierto.log` was a diagnostic aid. The phrase in that run was supplied by us.
3. The remaining syllables were inferred by reading the emerging Spanish, comparing repeated groups, looking at the numerical clusters and using the clear closing. The short key rows for C, M and T exhaust all five vowels in different orders. No assumption of a uniform vowel sequence is justified.
4. We then ran a new search with vowel-plus-R available and no sign assignments fixed. With all nine values left free, the `struck` case in `unseeded.log` produced `lascosasdeitalia` and `deconciertoyconmasaciertocon`. It agreed with 174 of the 234 edited positions, identifying v with u. It also produced errors, including `enuenecio`. The later `plainGap` case agreed with 200 of 234 and produced `enueneciadedarparte`.
5. The comparison measures agreement with this edition. The true historical accuracy remains unknown. The experiments followed initial inspection of the message and are retrospective. They use the same historical training material. The manuscript and the parallel readings are the relevant evidence.

## Omission tests

The [first check](results/checks.tsv) simply masks any entry absent from the rest of the edited text. It shows which readings have other occurrences. A [second test](results/runs.tsv) removes the ciphertext passage before predicting and optimizing the values. We regenerated all network scores for the shortened input. Only afterward did we apply its key to the missing numbers. In these runs, 224 is silent and other unbarred numbers interrupt the stream. The optimizer has a soft preference for letters at 30–53 and for groups of syllables with a common consonant at 54–98. It has no fixed symbol assignments.

| Positions removed | Recovered with remaining data | Edited reading for comparison |
|---|---|---|
| 122–126 | `enbenecia` | en Venecia |
| 216–231 | `conci[129]toyconmasaci[129]tocon` | concierto y con más acierto con… |
| 73–87 | `lpesrosspetonseuupey` | aprestos y prevenciones de |
| 22–25 | `titalia` | Italia |
| 240–245 | `intento` | intento |

The two 129s occur only inside the omitted phrase, so their value is absent from the shortened key. For the final word test, the silent 224 and discarded 14 do not enter the scoring. A solver failure does not rule out a reading. It limits the support that can be claimed from that experiment.

### A finite word check

The [lexical table](results/lexical.tsv) holds the other proposed values and word boundaries fixed, varies one number everywhere it occurs, and checks whole words in two vocabularies. The alphabet is `abcdefghilmnopqrstuxyz`. There are 22 + 484 + 10,648 = 11,154 strings of one to three letters. The single common completion for `conci_to` and `aci_to` is ER in both lists. The historical sample has 11 instances of *concierto* and 93 of *acierto*. The separate *Don Quijote* index has 16 and 6. The entire phrase *concierto y con más acierto* does not occur in the historical training sample.

An empty match set is possible. The samples contain transcription errors, normalized spellings and a small fraction of all grammatical forms. The ambiguous `concu_r` yields RRI in the correspondence and nothing in the novel. We give the single-r form *concurir* as a syllabic hypothesis with an explicit flag. The ordinary Spanish word is *concurrir*. Likewise, `e_tiua` matches FEC in the correspondence while the F series suggests FE. A word list cannot resolve all such choices.

## Limits on the word codes

The unbarred signs each have only one context apart from 224. The proposed sequence *cuidado*, *Dios*, *embajador*, *Francia*, *materia*, *noticia*, *orden*, an unknown entry and *Vuestra Majestad* would roughly fit an alphabetical word list. The guesses are interdependent. This pattern may help test alternatives. It cannot independently prove any reading. In particular the proposed identification of 72 with France is excluded from the conservative translation.

A useful independent check would be a copy of the instructions sent to Venice, Charles’s letter of 8 February, a later reply, or a dated key distinguishing plain and barred numerals. See [the documentary leads](SOURCES.md).

## Reproducibility

For a quick check of the reading, run `python3 verify.py` here. To repeat the search or rebuild the editions, unzip the [full evidence archive](Leopold-1680-evidence.zip) and run the commands below from the extracted `Leopold-1680` directory.

The supplied reading, comparison and hash checks use Python’s standard library. None sends data over the network.

```sh
python3 scripts/check_archive.py
python3 scripts/decipher.py
python3 scripts/experiments.py
python3 scripts/lexical.py
```

Use `--write` on a copy to regenerate the tables after editorial changes. Hard-coded landmark tests in the checker deliberately fail if those landmarks or the evidence convention change. The solver and predictors do not consult the editorial key or these assertions.

### Repeating the search

The frozen label scores in `work/net` make it possible to run the search without neural-network software. With GNU C++17 installed, the first command repeats two decisive cases in a temporary build folder. The second repeats all 15 cases of the three unforced batches, including the synthetic and shuffled controls. A case’s original order affects the initial random seed. The quick replay compensates for that offset.

```sh
python3 scripts/replay.py
python3 scripts/replay.py --all
```

The original and replayed best keys and strings matched on this machine. The optimizer uses floating point calculations, so another processor or compiler may take a different path. The recordings remain available under `work/temps`. Each `BEST` row contains the case name, cycle, score, control hits or −1, position count, accepted/attempted moves, reading and assignments. A vertical bar inside the reading marks a gap. The integer −1 represents a gap in the input. The second input line is a question mark for the historical target. Only the synthetic 1699 control has a scoring answer. Its plaintext is used for evaluation after a key has been proposed.

For transparency, this is the intermediate experiment with the closing phrase fixed. It is excluded from the 15 unforced cases.

```sh
g++ -O3 -march=native -std=gnu++17 scripts/flex.cpp -o work/flex
NN_DIR=work/net/checks-mixed5 NN_WEIGHT=1.0 FIXKEY='62:co,39:n,59:ci,129:er,104:to,52:y,89:ma,50:s,30:a' work/flex 85026 3 3 4 144 60000 ignore struck gapped224 whole
```

### Recomputing numerical predictions

This optional step uses NumPy and CPU PyTorch. The archived weights are arrays in NPZ format, loaded with pickle disabled. The first command compares all 15 tables against the saved models. The second can retrain the two stages on CPU from the archived text. Its output goes to `retrained`. It takes considerably longer than checking the supplied tables.

```sh
python3 scripts/verify_network.py
python3 scripts/retrain.py
python3 scripts/verify_network.py retrained
```

The initial training schedule used seed 57017, a batch of 12, width 64, six layers, and a 12,000-step learning-rate schedule. We used the weights at step 4,000 as the starting point for the mixed schedule, with seed 89267, a batch of 14 and 18,200 steps. The three searches took predictions from the mixed schedule at 4,000, 5,000 and 18,200 steps. The scripts reproduce the training path without the original validation display. The development machine used Python 3.12.14, PyTorch 2.8.0+cpu, NumPy 2.3.5 and GNU C++ 14.2.0.

`scripts/reader.py` builds the single-file HTML viewer. `scripts/report.py` builds the PDF using ReportLab with Open Sans and Liberation fonts in the standard Debian directories. The ready-made editions require none of these dependencies.
