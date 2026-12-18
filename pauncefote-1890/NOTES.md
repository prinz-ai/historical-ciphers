# How we identified the Bering Sea telegram

*Washington to Ottawa · 13 April 1890 · prinz and GPT-6.3 Astra*

[The reading](README.md) · [Transcription and key](lines.md) · [Research log](WORKLOG.md) · [Sources](sources.tsv)

## Result

The Canadian office copy on [T-201, frame 20](https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/20) very probably records the substance of the [signed telegram on frame 24](https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/24). The copy may rearrange the opening. A pen stroke appears to cross out the heading “PARAPHRASE.” We quote the Canadian typescript below. The numerical evidence supports only part of that wording.

> A letter from me with new draft Convention which I hope will meet with the approval of your Gov’t, was crossed by your telegram of today. I much regret the error in the transmission of the previous telegram.

Pauncefote signed the telegram. The copy is dated 13 April 1890. Spacing, the apostrophe and the line-end hyphen in “telegram” are normalized. In 1891 the sender reported that his records showed 12 and 15 April. We do not know whether his entry for the 12th was the same message. The [schedule](https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/1478), [letter about his search](https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/1484) and the original forms should be read together.

## How to read the files

- [Pauncefote-1890.pdf](Pauncefote-1890.pdf) gives the finding and the evidence, including the contradictory date and Cambridge catalogue entries. Its links open public sources. The 13 April reading is on the first page.
- [Read-the-telegram.html](Read-the-telegram.html) is a self-contained interactive reader. Open it locally in a browser. Select a group or change figure 97. The wire, comparison texts and numerical checks are available offline. The only outbound links are documentary citations.
- [april.tsv](april.tsv) accounts for all 30 proposed units, numbered from one. Positions 1, 2, 18 and 27 have strong contextual support. Position 25 depends on the handwriting. Positions 19, 20 and 30 recur but have no settled translation. No lexical assignment is made to the other 22 groups.
- [wires.tsv](wires.tsv) gives source descriptions and English comparison texts. B and E use the typed records on T-201 frame 452, with normalized typography. The printed and handwritten versions differ. C and D follow nos. 193 and 194 on frames 614 and 617. H has a summary of a parallel, not a transcript of a lost decryption.
- [four-digits.tsv](four-digits.tsv) lists all complete groups from the working transcriptions and every cross-message match. Terminal partial groups remain in the text files. Matching digits alone never prove a meaning.
- [sources.tsv](sources.tsv) lists the public records, the reference keys used in the tables and their addresses. Blue Book and Canadian publication links use the viewer index of the checked image. Cambridge descriptions come from the public ArchiveSearch results, especially the entries for CCCC14/5/16/9, CCCC14/5/13/38 and CCCC14/5/16/10. The manuscript images were not examined. For Kew, the machine-readable catalogue links accompany the public record pages. Catalogue references alone do not establish the contents of a telegram.
- [tables/](tables/) contains the digits in transmitted groups. Import as text to keep leading zeroes. [check.py](check.py) reproduces the numerical tests. [results.txt](results.txt) records the observed results. [Checksums.txt](Checksums.txt) lists SHA-256 digests for the other files.

## Transcription and scope

A is 13 April 1890. B and E are the two March 1889 messages. C and D are the two February 1890 messages. All five connect Washington and Ottawa. H and I designate supplementary material from 1886 and 1887. The lettering preserves the project worksheets. The numerical comparison does not assume that London used the Washington code.

For A–E the starting transcriptions are the public Undeciphered Canada entries listed in sources.tsv, checked against the Héritage images. The mask files replace every digit or whole group marked uncertain there by question marks. The scan files are working readings from the forms. For A the twentieth five-digit group is 9[38]767, shown as 93767 for the comparisons with H and I. B retains 47504, 45537 and 05239. In C the overwritten fifth digit is left open. In D the working choices are 473557 and 291849. In E they are 631855 and 123923. The conservative April comparison does not depend on those choices.

The 22 September 1886 working transcription H joins six pieces on T-200 in message order. Frame 1143 shows sheets 1–2 and frame 1144 repeats them. Frame 1145 shows 3–4, frame 1146 shows 5 and frame 1142 shows the very short end, 576912. The two initial address lines and “Puckball” are outside the figure count. The separate text paragraphs give 41, 48, 48, 48, 48 and 1 blocks of six. The 1,404 figures are a provisional manual transcription. Faint digits vary, especially 4848 versus 7848 within the repeated sea name. Later in sheet 5 a shift of two figures restores several likely repeats, including 1782, 2836 and 1969. No figures have been inserted or dropped to enforce this. No interpretation beyond H326 is used in the April result. The English comparison is a message to Edward Stanhope of the same day which explicitly mentions communication of the facts to Sir Lionel West.

I is the short 27 August 1887 telegram to Sir Lionel West on T-200 frames 919 and 920. These are views of the same telegram. It has 102 figures, with 02 left over when read in fours. No function is assigned to that remainder. Frame 918 is labelled a paraphrase. Frame 916 is a reply to the telegram. The apparent sea-name sequence in I17–22 is a comparison with H, not a reading proved by a surviving codebook. Both H and I were inspected after the April group reading had been proposed. Neither is a blind validation sample.

## Reproducing the comparison

Run from this directory using Python 3.9 or newer. The first two commands use only the standard library. The optional shuffle command uses NumPy. The recorded run used Python 3.12 and NumPy 2.3.5.

```sh
python3 verify.py
python3 check.py
python3 check.py --shuffle
sha256sum -c Checksums.txt
```

The comparison counts one pair for every occurrence of an identical group in different messages. Two appearances of a value in one comparison wire and one in A count as two pairs. Units containing question marks and incomplete end units do not count.

1. The five lengths have a greatest common divisor of four. For group widths 2 through 7, compare A against the other wires. At width four the four common offsets produce 12, 2, 0 and 0 pairs. Common offset means every wire shifts together. Counts across different widths have different baselines. They cannot be ranked as raw totals.
2. Vary each wire’s starting offset independently. Across the ten wire pairs the unique best masked score is 24, followed by 19. The best alignment starts at the first digit in all five messages.
3. Omit each message in turn. For the remaining four, find the maximum across 256 choices of starts. Each subset independently selects the start of every wire. Hold those four fixed and test the omitted message. A gives 12, 0, 0 and 0. This differs from step 1 because only A is shifted. For B, C, D and E the original starting position also wins. This is a stability check within an already studied collection.
4. Shuffle the 24 intact five-digit blocks of A one million times, using seed 18900413. Compare against B–E fixed in their original four-digit alignment. The masked score reached 12 twice at the original start, four times allowing any start for A, and 13 times in a separate shuffle preserving the first and last blocks at the original start. The numerical illustration tests structure across written boundaries. The corpus and grouping were chosen during the investigation. These frequencies are not a probability that the words are correct.
5. Compare 3767 and 8767 against H and I. A leading 3 gives seven occurrences in H and one in I. A leading 8 gives no hits. “In” fits the April text and several earlier contexts. This favors 3 but leaves the pen stroke open to inspection.

## Attribution and limits

Jeff Fedor located and transcribed the April wire. The public discussion in [issue 5](https://github.com/prabal-rje/undeciphered-canada/issues/5) already corrected its date and recorded the disputed digit. His March research appears in [issue 4](https://github.com/prabal-rje/undeciphered-canada/issues/4). [CypherSolver 5305](https://cyphersolver.com/solve/5305.html) and [Undeciphered Canada](https://undeciphered.ca/ciphers/pauncefote-stanley-1890-apr13/) both documented the open problem. The Canadian compiler numbered the plaintext in the nineteenth century, and other messages in the comparison have been in print since 1890 and 1891. No priority or exclusive discovery is asserted.

The date of the supposed prior transmission error, its nature, the exact order of the 1890 text and the complete codebook remain open. There is no evidence here that the April telegram accepted the agreement or settled the dispute.
