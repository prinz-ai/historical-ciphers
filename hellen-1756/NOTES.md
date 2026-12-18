# Checking the Hellen reading

[Overview](README.md) · [September](September.md) · [October](October.md) · [Manuscripts](Sources.md#the-manuscripts) · [Key](key.tsv) · [Literal readings](lines.md)

**Scope.** The proposed partial decipherment concerns 7 September 1756, dispatch 72, DECODE R1049. The postscript of 12 October provides comparison material. Both are reports from The Hague to Frederick II. No 1756 key sheet was available to us.

## Which copy is R1049?

We transcribed [94R](source/Fagel-94R.txt) and [95L](source/Fagel-95L.txt) in the order of Fagel 5184. The margin of [scan 94](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0094) supplies the number and date. The [CypherSolver audit](source/audit-R1049.txt) contains 516 space-separated items, including uncertain groups and a closing mark. These two transcriptions differ in both length and order.

For each of the 516 possible starts in the audit we scored the longest common subsequence of legible, identical numbers, ignoring strokes. The printed order gives 344. Starting at item 142 or 143 gives **472**. Item 142 is a closing parenthesis, so we read 143–516, then 1–142. This change puts long runs into register order without reversing either run. The two witnesses agree closely enough to identify the same report. We cannot establish the history of either copy from that agreement.

The [alignment](data/alignment.tsv) and [application of the key to both copies](data/R1049.tsv) preserve all items, their original indices and all 514 register positions.

| Comparison | Rows |
| --- | ---: |
| Same legible digits | 472 |
| Different legible digits | 29 |
| Uncertain on at least one side | 8 |
| Register only | 5 |
| Audit only | 6 |
| Audit closing mark | 1 |

Equality of digits says nothing about the strokes or the correctness of a French reading. For the audit key column only, we tentatively render a run of *n* + 1 underscores as *n* strokes. The raw column takes precedence. A question mark in the digits blocks a literal lookup.

## Finding the French

The corresponding September sequence in Fagel 5181 and 5183 skips the report of the 7th. Instead, two entries dated 12 October begin *Ayant prié le Duc de Wolffenbuttel* and describe the warning to Wesel, the cost of recruiting and an officer’s discharge. Both pass directly from *congé en forme* to *Le Col[l]onel Lentulus passa ici hier*. In [5184, scan 159](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159) the sentence about Lentulus begins just after the final figures. This fixes the far boundary of the comparison.

1. Read the French in [5183](source/October-5183-lines.txt) and [5181](source/October-5181-lines.txt). The copies disagree in places. For example, one has *nouvelles*, the other *mouvemens*. They could derive from the same source.
2. Use the positions of repeated numbers, titles, endings and shorter words to divide the French. Computer-assisted alignment of normalized text suggested boundaries. The [position table](data/positions.tsv) records the adopted divisions and exceptions. For example, O5–8 leave part of *m’informer* unexplained.
3. Retain the differences between the French text in the registers and the literal output. The October assignments comprise 507 ordinary alignments, 75 local decisions, 62 weak proposals, 13 conflicts and two open positions. Those labels describe our judgment about the alignment.

## The transfer

The two messages share 150 legible base numbers and 13 distinct adjacent pairs, with no shared triple. For comparison, shuffling the October sequence 10,000 times gave a mean of 3.004 shared pairs and a maximum of 11. This exploratory exercise tests an assumption of random order, which French prose plainly violates. It is neither a held-out test nor a probability that the texts share a key. Stronger evidence comes from the way fragments recombine, as in [*défense*](README.md#how-the-second-report-helped).

For each number, consider its unmarked October occurrences. Take a nonempty value with a strict majority, treating `680` as *i/j* and withholding `144` because its proposed uses conflict. For a marked September number, tentatively remove one final letter per stroke. At [S312](lines.md#s299), `961****` would reduce *passe* to *p*. This is a hypothesis about these marks. No general rule for nulls, stops or cancellations has been established.

| Support in October | September positions |
| --- | ---: |
| Two or more ordinary unmarked alignments | 220 |
| One such alignment | 77 |
| Local alignment only | 21 |
| Weak alignment only | 10 |
| **Total across 147 base numbers** | **328** |

The first 328 positions cover 63.8% of the register. Another 137 have proposed readings based on context or patterns. At S357 the other copy supports one restoration. Counting it once gives 466 of 514. The remaining 31 tentative and 17 open positions are excluded. This bookkeeping includes repetitions, imperfect transfers and local proposals that conflict with the global key. It cannot answer how many words are correct.

## Reading the key

The [key](key.tsv) lists **493 written forms**, including marked variants and uncertain readings. There are 478 different legible base numbers. Asterisks describe observed strokes. The literal application uses one value per written form and adds no letters for sense. See [every occurrence](data/positions.tsv) before accepting a value in a new passage.

| Grade | Forms | Meaning |
| --- | ---: | --- |
| C | 275 | At least one ordinary October alignment for this form |
| I | 100 | Inferred, including some forms shortened by strokes |
| M | 97 | A local, weak or tentative choice |
| ? | 21 | Unassigned, conflicting or uncertain figures |

Even a C value can fail in a particular context. The [French reading with cautions](texts/September-marked.txt) flags any unit containing a non-C value, a local editorial change or a doubtful position. `[?mot]` marks an inference, `[2028]` an unresolved group and `[…]` a gap. This layer deliberately marks some plausible readings too. Compare the [literal fragments and edited words](data/word-evidence.tsv). The 339 units include multiword titles, a possible separator and a possible false start. The supplied *des* after S24 has no register position of its own.

The bilingual [reading](September.md) favors legibility. It restores word breaks, punctuation, accents and occasional missing letters. Its question marks flag the most doubtful interpretations. For the full set of context-dependent words, consult the marked text alongside it.

## The speaker

The number `2028` occurs once, at [S197](lines.md#s197), sixth group on [95L, line 5](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0095). Both written transcriptions and eleven of the twelve machine readings give these digits. The next three groups give *me dit qu’il*. The digits are far better established than the identity of the person who spoke.

**Grimaldi.** In the [opening](September.md#opening), Hellen names the Dutch ministers collectively, then Prince Louis, then the Spanish ambassador. The duke speaks at S147. If Hellen follows that order, the next speaker is the ambassador, the Marquis de Grimaldi. Frederick had specifically wanted the Spanish envoy informed about Vienna’s answer ([PC XIII, p. 162, notes 5–6](https://friedrich.uni-trier.de/dfgViewer/385_af2744/385_af2744-13/385_af2744-13__0168_162.jpg)). On [17 September](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5183/file/NL-HaNA_1.10.29_5183_0103) the envoy privately read Hellen part of a dispatch.

**Fagel.** On [20 August](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5183/file/NL-HaNA_1.10.29_5183_0097) Hellen recorded Greffier Hendrik Fagel’s interest in whether a second answer would be *plus satisfaisante, et plus catégorique*. See also [5181, 417L–R](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5181/file/NL-HaNA_1.10.29_5181_0417). On [21 September](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5183/file/NL-HaNA_1.10.29_5183_0104) Hellen included the greffier among the ministers of the Republic. On [28 September](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5183/file/NL-HaNA_1.10.29_5183_0106) he paired the duke with the greffier in that order.

The verbal parallel gives Fagel a slight advantage in our interpretation. It has a limit. At S213–219 the October transfer gives *une · ? · plus · ? · is · an · te*. The older table suggests *satisfa* before *savoir*. The August conversation helped suggest *réponse* for `1276`, so the reconstructed phrase cannot independently identify Fagel. Several people wanted a better answer on [3 September](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5181/file/NL-HaNA_1.10.29_5181_0420). The Prussian argument in print also called for *une réponse satisfaisante* ([PC XIII, p. 290](https://friedrich.uni-trier.de/dfgViewer/385_af2744/385_af2744-13/385_af2744-13__0296_290.jpg)).

We leave `2028` unassigned. Group `1174` at S475 may be *ministre*. Even that would suit more than one person. The fragmentary exchange at S430–437 prevents us from knowing whether Hellen was still talking about the same man.

## Testing proposed readings

- **A repeated stem.** `744` before *u · que* at S156 and between *n* and *que · de* at S323 admits *attend* in both settings. Compare *attendu que* in [PC XIII, p. 117](https://friedrich.uni-trier.de/dfgViewer/385_af2744/385_af2744-13/385_af2744-13__0123_117.jpg) and *n’attend que de* in [PC IX, p. 48](https://friedrich.uni-trier.de/dfgViewer/385_af2744/385_af2744-09/385_af2744-09__0054_48.jpg). The older vocabulary contains *attend*. The fit depends on the word boundaries.
- **An older table.** The [1751 vocabulary](Sources.md#r1049-and-earlier-work) does not decode this message directly. In its left column *du*, *dra*, *dre* occur consecutively. The first two occur at `1446` and `1447` in October, suggesting *dre* at `1448` to finish *résoudre* in September. This is a local analogy. Other sequences do not carry over.
- **Truncation.** If `1534` gives *repond*, four strokes at S298 leave *re*, completing *contraire*. At S240 the ending and even the precise form of the reply are conjectural. At S282–285 an earlier *re · pon · d · i* lacked a final *s*. The current *re · pli · qua · i* gives *répliquai*. The two middle numbers occur only once each.
- **The last line.** We tested *guerre* against *campagne*, checked the syllable *eu* against *Steuer* and compared Hellen’s wish of 21 September. See [the argument and its limits](ending.md).

## Transcription doubts

Each location gives the scan side, the line of figures and the position in that line, counting from one. A trailing question mark marks unresolved ink in the register. The [numeral log](data/numerals.tsv) preserves the first pass and alternative readings. The list below compares each of those signs with the manuscript, its proposed fragment and any public parallel. Later corrections are kept separate so that the original comparison remains reproducible.

- **[S36](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0094)** (94R.3.11), baseline `1110` or `1116`. Low closed final oval. Compare the 0 in 310 beside it. Audit 175 independently has 1110. The local alignment gives *mon*. Compare audit item 175 (`1110`).
- **[S70](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0094)** (94R.6.7), baseline `1561` or `1501`. Tall returning stroke of 6. Compare 94R.3.4, 94R.7.9 and 159R.7.6. The public audit also gives 1561. The literal reading is open. Compare audit item 210 (`1561`).
- **[S74](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0094)** (94R.6.11), baseline `547` or `517`. The middle figure has a shortened cross stroke. Compare 94R.2.6 and 95L.29.7. The public audit supports 547. Later comparison favors 517. See S74 below. The local alignment gives *l*. Compare audit item 214 (`547`).
- **[S357](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0095)** (95L.18.3), baseline `1401?` or `1040 or two groups`. A zero is inserted above a cluster. The audit has an uncertain item then 1040. Neither the number of groups nor the amended digits are secure. The literal reading is open. Compare audit item 498 (`1040`).
- **[S477](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0095)** (95L.28.2), baseline `680` or `600`. An upper and a lower loop on the middle digit. Compare 95L.11.10 and 95L.12.6. The public audit also gives 680. The local alignment gives *i*. Compare audit item 104 (`680`).
- **[S505](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0095)** (95L.30.5), baseline `326` or `526`. The first digit is rounded. Compare 95L.1.7, 95L.21.8 and the pointed 5 in 95L.12.9. The public audit has 526. The local alignment gives *me*. Compare audit item 132 (`526`).
- **[O6](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159L.2.3), raised `383` or omission. Raised 383 over a caret between 310 and 178. Counted where the clerk placed the caret. The local alignment gives *m*.
- **[O55](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159L.6.7), baseline `1038` or `1030`. Final double loop as at 159R.14.11 and 159R.21.10. Compare 159L.2.11. The local alignment gives *officier*.
- **[O72](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159L.7.12), baseline `354` or `364`. Middle digit has an angular top and short stroke to the right. Compare 159R.2.3 and 159R.26.9. The local alignment gives *et*.
- **[O84](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159L.8.12), baseline `1091?` or `1090`. Likely 1091 after 817, as at 159L.3.8–9, but the last digit has a return stroke. The local alignment gives *ie*.
- **[O90](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159L.9.6), baseline `850` or `800`. Pointed shoulder of 5 and link to the final oval. Compare 159L.10.8 and 159R.3.3. The local alignment gives *ba*.
- **[O132](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159L.12.10), baseline `336` or `236`. First digit rounded with a lower bowl. Compare the 3 beside it. The local alignment gives *ui*.
- **[O143](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159L.13.9), baseline `550` or `650`. Two short angular shoulders, as at 159L.10.8. The local alignment gives *march*.
- **[O151](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159L.14.5), baseline `1384` or `1304`. Two loops on the third digit. Compare 159R.20.9. The local alignment gives *celui*.
- **[O212](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159L.19.5), baseline `1164` or `1104`. High arch of 6, as at 159R.5.3 and 159R.24.5. The local alignment gives *meme*.
- **[O307](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159R.1.13), baseline `681` or `601`. Two lobes on the middle digit. Compare 159R.28.4. The local alignment gives *homme*.
- **[O420](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159R.10.13), baseline `355` or `356`. The last digit has a short transverse stroke. Compare 159R.12.7 and 159R.16.11. The local alignment gives *les*.
- **[O591](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159R.24.5), baseline `1164` or `1104`. High arch of 6, as at 159L.19.5 and 159R.5.3. The local alignment gives *meme*.
- **[O657](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0159)** (159R.29.9), baseline `664` or `864`. Tentative first 6. Unusually closed arch as at 159R.10.12. The 8 in 159R.13.4 is shorter and crossed. The alternative does not change the shared pair count. The local alignment gives *conge*.

## The other copy

We compared the public audit with [twelve machine transcriptions](data/second-copy.tsv) of the same other copy. The passes may share images, software and correlated errors. Their agreement is useful for judging digits. They cannot supply twelve independent historical witnesses. The table’s column labels refer to [transcription runs](data/benchmark-sources.tsv). A plus sign after an S index marks an additional slot.

- **S24–25.** All twelve runs have an extra `306`, consistent with *des* in October. The edited French supplies *[des]*. The following `2061***` remains unexplained.
- **S31, S69 and S74.** We test `964` in place of `946` for *qu’en*. At S69 the register has `1164`, usually *même*, where the public audit and ten runs have `1064`. The years 1744 and 1745 are contextual. At S74 the short middle stroke and all twelve runs favor `517` (*les*) over `547` (*l*). The unaltered register layer retains `547`.
- **S48 and S56.** All runs also favor `115` and `329` in places where the register and audit give `1115` and `309`. The resulting *comme* and *qu’il* fit poorly. We retain *j’ai* and *l’*.
- **S189.** The sequence `146 1468` could be a false start. The second copy goes straight to `1468`. The register position remains in the denominator.
- **S357.** The zero above a difficult cluster leaves the register reading uncertain. The public audit has an uncertain item and `1040`. All twelve passes give one `1040` after *al · l*. October supplies *oit* in three proposed divisions. We print *all[oit]* and count one restoration. The literal key still returns `?`.
- **After S432.** The audit and eight runs have an extra `1382`, possibly *cela*. It does not repair the rest of the sentence. See [all 22 variant decisions](data/variants.tsv).

## Remaining gaps

- `144` fits *fais* twice in September and conflicts with the October sequence for *commandée*. `1394` appears to require *verite* and *veri* in October. Neither form has a unique literal value in the key.
- [S102–146](lines.md#s102) has *que* at S109 and S123, where the edited reading tries *qui* and the ending *tion*. The place, day and extent of the alarm are unresolved. Group `843` might mean *beaucoup* at S117 but remains unaccounted for at S435.
- [S238–279](lines.md#s238) and [S299–327](lines.md#s299) resist a consistent division. `191` could supply *tro* before *p* at S311–312. At S257–258 it would give *tron*. Reading *trai* instead would give *traip* at the second occurrence. *Seroit informer* and the editorial *doit inférer* both present difficulties. The pronouns are uncertain.
- S267 and S420 test *quelle* for `1307`, giving *qu’elle* and *auxquelles*. The weak October alignment gives *et*. S362 gives *lui* where the phrase suggests *sur*. The [literal output](lines.md) preserves the conflicts.
- [S430–437](lines.md#s430) remains fragmentary. At S439–440, *en disant* is a credible alternative to *en riant*. The laughter in the translation is conjectural.
- October O375–376 may mark a break after *sur le champ*. A line joining the zeros in `2000` looks like a pen join elsewhere. We cannot establish a cancellation. The [courier’s name](October.md#o215-to-o300) differs between the two French copies.

## Reproduction

In this directory run `python3 verify.py`. Use `python3 verify.py --shuffle` for the additional exploratory comparison. The optional `--write` switch rebuilds the key, literal readings, R1049 comparison, word evidence and marked French from the recorded transcriptions and judgments. The script does not automatically read handwriting, infer the October alignment from scratch or authenticate editorial conjectures. No network access or third-party Python packages are needed.
