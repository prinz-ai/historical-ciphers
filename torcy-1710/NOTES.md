# How we read Torcy’s letter

*British Library, Add MS 61575, ff. 38–41 · R8755 · prinz and GPT-6.3 Astra*

[The letter](Letter.md) · [The reconstruction](README.md) · [Fixed decryption by line](lines.md) · [Every group](evidence/occurrences.tsv)

## The two witnesses

**London.** The [British Library volume](https://searcharchives.bl.uk/catalog/040-001950572) contains papers of William Blencowe. [DECODE R8755](https://de-crypt.org/decrypt-web/RecordsView/8755) is one letter. The date on the front and in the French file is 3 April 1710. The reported 1709 endorsement is a year out. We follow [Satoshi Tomokiyo’s transcription as checked by Daniel Bourdeau](https://github.com/dbourdeau/cyphersolver/blob/39eb4b250fe7268eb7a1eb3488a6a645d1fb1067/targets/geertruidenberg/torcy_ct.txt). Their [notes](https://github.com/dbourdeau/cyphersolver/blob/39eb4b250fe7268eb7a1eb3488a6a645d1fb1067/targets/geertruidenberg/NOTES.md) describe the comparison with the images and the treatment of exceptional signs. We could not inspect those restricted scans independently. We used no image from DECODE.

**La Courneuve.** Archives du ministère des Affaires étrangères, France, 54CP/223, Hollande, 1710, ff. 196r–198r. This is a working draft with deletions, substitutions and a longer closing. It gives continuous French across the boundary where the British copy changes to figures. [The transcription](evidence/minute.txt) begins at that boundary. It expands abbreviations and omits cancelled text.

| Public scan | Folio | What to compare |
| --- | --- | --- |
| [203, right](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/2160b462-245c-4372-ab55-a4d61705f6dd) | 196r | Date, recipients and acknowledgement of the dispatches of 27 and 29 March |
| [204, left](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/1c6d35a8-8603-4a7a-9ec1-80eb3cb97624) | 196v | The sentence about the priests ends the clear opening. *Plusieurs lettres de particuliers* begins the numerical part. |
| [204, right](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/1c6d35a8-8603-4a7a-9ec1-80eb3cb97624) | 197r | The prospect of war, the proposed northern missions and the first occurrence of Abensur |
| [205, left](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/c3f5f32c-6c86-4f73-ba8a-a4de31c86877) | 197v | The envoys’ first idea, Abensur’s circumstances and the revision to *vous embarrasser* |
| [205, right](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/c3f5f32c-6c86-4f73-ba8a-a4de31c86877) | 198r | Valenciennes, Petkum, neutrality for Scania and the longer sign-off |

The [27 March letter](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/95f2eee3-5c26-4cb1-9174-83593de9876a) and [29 March letter](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/8bb10705-f4d2-4e97-8b31-060427cde418) are the incoming correspondence acknowledged at the beginning. The [acknowledgement of Torcy’s letter](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/v9c0m6wb14lf/745cb96f-3122-4c79-a383-c3b912fce414) and [later opinion on the pamphlet](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/v9c0m6wb14lf/75961710-da82-4af5-8f1a-fcc546e20462) test the sequence of events. The references to a Swedish siege and to Marlborough belong to the surrounding correspondence.

## Earlier work

[Arsène Legrelle, *La diplomatie française et la succession d’Espagne*, IV, p. 546 n. 2](https://archive.org/details/8LSUP_1595_4/page/546/mode/2up) cites *Hollande*, volume 223. He quotes the sentence just before the figures. [Tomokiyo](https://cryptiana.web.fc2.com/code/blencowe2.htm#Torcy) records the endorsement “M Blencow cannot decypher them” and describes the numerical evidence. The [Cyphersolver page](https://cyphersolver.com/geertruidenberg.html) and [project notes](https://github.com/dbourdeau/cyphersolver/blob/39eb4b250fe7268eb7a1eb3488a6a645d1fb1067/targets/geertruidenberg/NOTES.md) already identified the French volume and described unsuccessful trials with other keys. The notes treated the French copy as unavailable online.

In the records, project issues, [AI Decipherment Register](https://ai.hcportal.eu/register/?format=json) and research lists checked, we found no earlier public demonstration matching these 690 groups to this draft. The search could miss an unindexed publication or work held privately. No priority is claimed for reading the French text. The nearby Villars letter of 1 June, R8756, uses a different code and is outside this edition.

## Reconstructing the key

1. We matched the date, recipients, unencrypted opening and final clear sentence to the French draft. A first transcription of the French provided a proposed sequence of words. The end of the cipher falls at *encore*. There is no numerical counterpart for the draft’s longer courtesy formula.
2. We aligned repeated sequences and divided words among the groups. A group may be a letter, syllable, whole word or name. Several numbers can have the same value. The repeated sequence `19 523 42` gives *je + croi + que*. The name *Abensur* first appears as `34 72 451 95`. Its second appearance, `161 72 821 95`, substitutes other values for *a* and *n*.
3. For checks outside the draft, we looked at dispatches in the opposite direction. In these letters the French is written above the numbers. We used digit recognition to locate likely passages, then examined enlarged manuscript details. The interlinear French establishes phrases. Our division into groups remains a reconstruction. Compare examples BL01 and D16 in the [extracts](evidence/parallels.tsv) with [scan 201](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/q5znscb620df/60f8b5a9-a84e-4562-a762-4a856a8a527d).
4. We revised values where the outside evidence was better. Two verbs, *dirent* and *expliquerent*, support `509` as *rent* in *différents* despite the draft’s *differens*. The alternation of `336 31 118` and `336 800` for *bout* supports *ut* for `800` in *parût*. See BP01–BP02 and BQ01–BQ04.
5. We applied the resulting [fixed table](evidence/key.tsv) to the unchanged sequence. All ten disputed occurrences retain their normal values, including the second `780` at the line break. Proposed changes appear only in separate columns and the edited text. This separation makes the test reproducible.

The [wider vocabulary](evidence/vocabulary.tsv) gives 358 distinct numbers, 73 of them outside the intercept. At `25`, `239` and `383` the uses in the other letters differ from our target readings. We preserve them in separate columns. They do not count as support. The twelve entries lacking a supporting example are `25 139 239 299 383 392 473 492 583 644 734 747`. The three instances of `644` occur where the draft reads *J’ay*. The internal division of *Stokolm* is particularly uncertain.

## How to read the files

- [The decryption](evidence/decryption.txt) prints one working value for every figure, retaining line boundaries. A single dash represents a probable filler. The [validation pairs](evidence/validation.tsv) and [JSON key](evidence/key.json) use the same values. [The marked reading](evidence/marked-fr.txt) is the separate French interpretation of the ciphered passage.
- [The bilingual edition](Letter.md) modernizes spelling, punctuation, accents, word divisions and routine inflections. Its brackets highlight particular restorations. [The stricter text](evidence/marked-fr.txt) also marks supplied letters, uncertain values fitted to the minute and affected words, including supplied endings. Period spellings, u/v and i/j, elision and repeated boundary letters are normalized. The number 25 in the date is literal. The [marked translation](evidence/marked-en.txt) brackets the corresponding English phrase where the grammar differs.
- [Words](evidence/words.tsv) links each of 418 spans to its original figures and both readings. One span can include more than one word. The words *Je crois*, for instance, form one span. The [occurrence table](evidence/occurrences.tsv) uses positions numbered 1–690. `#148` means the 148th position, where the recorded figure is `550`.
- [The manuscript inventory](evidence/scans.tsv) has the public record URL and digest of each scan. Left and right mean the halves of a scan. A French line can run ahead of, or lag behind, its figures. Inspect the surrounding lines when the match looks displaced.

## Transcription doubts

We excluded the reported cancellations, as in the project’s [transcript with comments](source/torcy_ct.txt). The notation for 110, 316, 311 and 729 follows the project’s resolved figures. Its separate [list](source/torcy_groups.txt) agrees in sequence. These are related transcriptions. They cannot replace a fresh examination of the British pages.

The table lists the ten direct discrepancies plus three additional checks at 89, 163 and 402. Line and slot count from one, counting only lines of figures on the British folio side. Proposed changes remain provisional. Neither the draft nor the comparison letters establish at which stage a copying error occurred.

| Position | Folio · line/slot | Figure | Reading and evidence |
| ---: | --- | --- | --- |
| [89](lines.md#groups-84-to-92) | 38v · 9/6 | `383` | The draft gives peuvent. A middle value UV is inferred for 383 between PE and ENT. In another letter 383 occurs in veus, modern vus. The similarity of u and v in period spelling may explain this. That example is recorded separately and excluded from the support count. |
| [148](lines.md#groups-142-to-150) | 38v · 15/7 | `550` | The transmitted 550 stands for comte in two other passages. Group 50 would give de. Compare 50 107 444 at 247–249. The extra 5 could have arisen at any copying stage. |
| [163](lines.md#groups-163-to-171) | 40r · 1/1 | `167` | The minute reads Vous remarquez. The transcription reports a cancelled 149 just after the figure 167 at position 163. That would supply re. The retained numbers spell vous + ma + r + que + z. |
| [202](lines.md#groups-193-to-202) | 40r · 4/10 | `151` | The unaltered sequence gives co + pe + ment + ha + gue. Replacing 151 by 451 gives n, as in the interlined spelling of Copenhague in the 29 March dispatch. |
| [348](lines.md#groups-348-to-357) | 40r · 20/1 | `111` | D + s + te does not give juste. A first number of 711 for ju would fit, as in 711 8 1 52, justice. The proposed digit is conjectural. The draft clearly gives the word. |
| [356](lines.md#groups-348-to-357) | 40r · 20/9 | `551` | Pla + in is followed by the group for engage. Group 751 gives dre in joindre, rendre and moindre. It would make sense here in place of 551. |
| [371](lines.md#groups-367-to-375) | 40r · 22/5 | `27` | The transmitted 27 usually yields ve. Group 127 is a frequent que, so a missing initial 1 would explain the discrepancy. |
| [402](lines.md#groups-401-to-410) | 40v · 2/2 | `239` | The draft clearly says très mal. In the envoys’ letter of 10 March a group that looks like 239 stands for Hollande, usually 234. One of these digits may be a copying slip. The proposed très depends entirely on the draft. |
| [414](lines.md#groups-411-to-419) | 40v · 3/4 | `755` | In + di + ci + t is anomalous. The same 755 is ci in ciel and précipiter. The minute supplies gen. The intended number is unknown. |
| [525](lines.md#groups-523-to-532) | 40v · 15/3 | `50` | At this position the transmitted 50 gives de. The next two groups give qu’elle soit. The minute reads quoy qu’elle soit imprimée. No replacement number is assumed. |
| [551](lines.md#groups-551-to-560) | 40v · 18/1 | `780` | The preceding line ends in 780 and the next begins with 780. Compare 410 780 29 at 341–343, donner au. Both numbers are preserved in the table. Only one r is read. |
| [578](lines.md#groups-578-to-585) | 40v · 21/1 | `335` | Aussy + sieur + s is out of place. Compare 355 423 411 at 168–170 and 355 423 at 358–359. A change from 335 to 355 accounts for the title. |
| [640](lines.md#groups-638-to-646) | 41r · 5/3 | `213` | The letters use 213 for sent in consentement and représenté. Compare the second phrase six places later, 243 698, par le. A change of 213 to 243 is plausible. |

The [review worksheet](evidence/review.tsv) gives each image number in DECODE and four neighbouring numbers on each side. The [notes](evidence/notes.tsv) include spelling and segmentation issues outside the table.

## Three different checks

**Agreement with the draft.** From *Plusieurs* to *encore*, ignore case, accents, punctuation and spaces. A one-letter insertion, deletion or substitution costs one. The raw key yields 2,026 letters and digits. The draft has 2,061. The edit distance is 107, or 94.81% similarity after dividing by the longer length and subtracting from one. Using only values with parallels and representing each of the remaining 14 positions with a literal question mark gives 159 edits, or 92.29%. This is agreement with a source consulted during reconstruction.

**CypherSolver’s local checks.** The [statistical validator](https://github.com/dbourdeau/cyphersolver/blob/bbfec9e685c464403ccc248a5cb5f0c548d02a99/docs/_validate.py), run locally with the `fr-modern` model and seed 1, rated the unedited key `pass`. Its score was -2.027. The best of 200 length-matched random keys scored -2.686. The best of six shuffled texts after refitting scored -2.09. Higher scores are better. The script’s deliberately shuffled control returned `underdetermined`. This tests French language structure. It cannot settle an individual reading.

On the encrypted portion alone the [sentence checker](https://github.com/dbourdeau/cyphersolver/blob/bbfec9e685c464403ccc248a5cb5f0c548d02a99/docs/_check_reading.py) counted 36 of 40 segments as clean. The [word audit](https://github.com/dbourdeau/cyphersolver/blob/bbfec9e685c464403ccc248a5cb5f0c548d02a99/research/reading_audit/v10_relabel.py) returned 398 word units and 57 gaps, a share of 87.5%. Its rules count even supplied fragments in the stricter marked reading. They give a different denominator from our word spans. We suggest *read in part* for external review under the [95% convention](https://github.com/dbourdeau/cyphersolver/blob/bbfec9e685c464403ccc248a5cb5f0c548d02a99/README.md). These are local results. No maintainer’s ruling is implied. [Run details](evidence/cyphersolver-checks.json)

**A separate dispatch.** We selected the [25 April letter](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/v9c0m6wb14lf/8dbfde6d-d3ad-4d48-bfdb-929a34773de5) for legibility and signs of the same code. We covered the interlinear French for a test on [nine consecutive lines](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/v9c0m6wb14lf/dad9b9b2-b4b6-45c8-8ab2-f87d46a0023a). Before checking the French, the 285 entries supplied a value at 95 of 118 positions. Including additional entries from the comparison letters gave 108. On line 3 the wider table reads *parfaitement, que les precautions inouïes*. Checking the French changed three digit readings. For example, on line 5 the apparent `678` (*qui*) looks more like `673` (*oblig*) when enlarged. Example A12 confirms the latter in *obligent*. The revised counts were 94 and 108. The [trial file](evidence/trial.tsv) preserves both attempts. These are counts of assigned values. This page supplied no new entries. Later refinements of `800` and the contrary example for `383` leave the trial unchanged.

## Sources and reuse

Archives du ministère des Affaires étrangères, France, 54CP/223–225, Hollande, 1710. Archives diplomatiques, La Courneuve, Correspondance politique. Scans consulted 18 December 2026 UTC. The [46 original scans](evidence/scans.tsv) are embedded in the reader. Enlargements show portions of the same images. The [ministry’s terms for public information](https://www.diplomatie.gouv.fr/fr/archives-diplomatiques/informations-pratiques/reproduction-et-reutilisation-d-archives/) require attribution and preservation of integrity. [Archive site terms](https://archivesdiplomatiques.diplomatie.gouv.fr/page/conditions-generales-d-utilisation)

The three [transcription files](source) follow the Cyphersolver repository, copyright 2026 Dan Bourdeau, with the [MIT licence](evidence/source-license.txt). Satoshi Tomokiyo supplied the original numerical transcription. Daniel Bourdeau checked it against the images and transcribed the clear opening. The [source list](evidence/sources.tsv) links to the manuscript records, bibliography, prior research and project files. This is an AI-assisted reconstruction. We make no claim of independent human verification.
