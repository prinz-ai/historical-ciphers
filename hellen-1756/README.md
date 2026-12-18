# Hellen to Frederick II, 1756

*The Hague · 7 September and 12 October 1756 · prinz and GPT-6.3 Astra*

[Read September](September.md) · [Read October](October.md) · [Illustrated edition, 13 pages](Hellen-1756.pdf) · [Numbers and literal readings](lines.md) · [Working key](key.tsv) · [Sources](Sources.md)

In August 1756, Frederick II told his envoy in The Hague that the first side to strike could be acting in self-defence. On 7 September, days after Prussian troops entered Saxony, Bruno von der Hellen reported how he had put that argument to his listeners. He switched to cipher in the middle of a sentence about the people he was visiting.

> Elle n’est nullement l’agresseur, mais dans le cas d’une [juste ?] défense.

“Your Majesty is in no way the aggressor, but is acting in [legitimate?] self-defence.” The French *Elle* refers to the king through the feminine title *Votre Majesté*. This is our [reconstruction of S373–395](September.md#s373-to-s395). It tells us how Hellen made the case for war. It cannot establish what Vienna planned to do.

The [offline reader](Hellen-1756.html) lets you switch between French, English and both languages side by side. Download the HTML file and open it locally. Select **Show cipher groups** to see the numbers beneath each passage.

## How the second report helped

Five weeks later Hellen sent an urgent warning to Wesel. He could not vouch for the intelligence and expressly forbade the courier to alarm the country. Two registers preserve this [12 October postscript in French](October.md#o163-to-o214). A third gives the same passage in numbers.

In the French copies, Hellen writes *en défendant cependant expressément*. Compare the [numbers for that phrase](lines.md#o215) with the [end of his argument in September](lines.md#s373).

| Passage | Numbers | Reading |
| --- | --- | --- |
| 12 October, O284–286 | **1451** 88 1140 | **défen** · da · nt |
| 12 October, O288–290 | 902 **427** 766 | expres · **se** · ment |
| 7 September, S394–395 | **1451 427** | **défen · se** |

The two fragments come together as *défense*. A number can give part of a word, a whole word or a title. The [line-by-line edition](lines.md) shows which fragments we could transfer and which we had to infer.

## How much we can read

**7 September, dispatch 72, DECODE R1049.** This is a partial reading of the surviving cipher. The counts below use the [Fagel register](Sources.md#the-manuscripts) as the reference copy.

| Basis of reading | Positions | What counts |
| --- | ---: | --- |
| October comparison | 328 | Includes 31 based on local or weak alignments |
| Further proposals | 137 | Repeated sequences, context and patterns in an older table |
| Restoration | 1 | The ending of *all[oit]* at S357, supported by the other copy |
| **Working total** | **466** | **90.7% of 514 written positions** |
| Tentative | 31 | Excluded from the working total |
| Open | 17 | Excluded from the working total |

These figures measure coverage. A proposed value can be wrong. A single word can take several groups, and some transferred values make poor sense in their new context. We have no verified percentage of words read correctly. The [more cautious French text](texts/September-marked.txt) marks every unit that needs an inference or an editorial intervention. [See the evidence for each unit](data/word-evidence.tsv).

**12 October, postscript to dispatch 82.** Both period copies cover the passage represented by 659 groups. We give the French, an English translation and the accompanying letter from Colonel Lentulus. The copies allow a continuous reading even where the division into numerical groups is uncertain.

## What remains open

- **Who spoke?** Group `2028` appears once. The order of names points to the Marquis de Grimaldi. An August conversation points to Hendrik Fagel. [The evidence for each](NOTES.md#the-speaker) leaves the name open.
- **What did he say?** The argument about Austrian readiness at [S238–279](September.md#s238-to-s279) and part of the reply at [S430–473](September.md#s430-to-s473) are especially difficult. We retain the gaps.
- **How did the sentence end?** The last three groups suggest *guerre heureu[se] …*. Hellen used a similar construction on 21 September. [A wish for peace](ending.md) is an interpretation of what might have followed.

## Check the edition

Run `python3 verify.py` in this directory with Python 3.9 or later. It checks the transcriptions against the position table, recomputes the transfers, applies the key and compares the bilingual editions with the four plain texts. It also checks the correspondence between the [public R1049 transcription](source/audit-R1049.txt) and the Dutch register. The script tests consistency. The French interpretations require historical and linguistic judgment.

[Method and transcription doubts](NOTES.md) · [All 1,173 positions](data/positions.tsv) · [R1049 side by side](data/R1049.tsv) · [Archival references and earlier work](Sources.md)

| Plain text | French | English |
| --- | --- | --- |
| 7 September | [Reading](texts/September-fr.txt) · [Cipher passage with all inferences marked](texts/September-marked.txt) | [Translation](texts/September-en.txt) |
| 12 October and enclosure | [Reading](texts/October-fr.txt) | [Translation](texts/October-en.txt) |
