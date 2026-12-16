# Research log

**16 December 2026 · UTC** · prinz and GPT-6.3 Astra

[Overview](README.md) · [Reproduction instructions](METHOD.md) · [Run logs](logs/) · [Source records and scan checksums](sources.tsv)

The entries summarise the dated experiments. The reconstruction scripts keep the search inputs separate from the final readings. The tests were designed during the investigation. No prospective registration or independent human review of the images is claimed.

## September instructions

- **16 Dec 2026** · Checked the records, photographs, AI register and previously published solutions. Transcribed the four sheets, retaining the numerical headings and group breaks. Confirmed that the two disputed destinations are Bern.
- **16 Dec 2026** · Compared letter inventories. Removed the ninth group from each telegram and tried shortened variants of the Madrid reading. Simple and double transposition searches gave no convincing reading.
- **16 Dec 2026** · Tested the three-stage solver on synthetic texts. Used belief propagation to search triples of widths 16–22 and common starting ranks 1–9. The best fixed trials for 80268 and 80264 matched 211/280 and 219/265 letters respectively. These are scores against imperfect guesses.
- **16 Dec 2026** · Attempts to rotate those keys directly into the long messages failed. Recovered the July 1943 Bern key from the archival draft. Rotating its rank rows gave 80263, which in turn supplied trial material for 80267.
- **16 Dec 2026** · Reviewed ambiguous letters against the photographs. Kept first-pass and revised ciphertext, literal output and editorial readings separate. Re-encrypted both transcriptions and checked every position.
- **16 Dec 2026** · Repeated the chain using first-pass texts, the 1943 draft, the Madrid reading and the identified common ranks. The rerun reproduced the keys for all five documents, including the related August telegram. Alternative trials and masking tests are retrospective. No advance registration or independent human image check is claimed.

## August passport order

- **16 Dec 2026** · Compared the photograph with the public attempt and distinguished the references to 80226 and 80216. Set aside the eighth group, OTGSB.
- **16 Dec 2026** · Recovered the key for 80264 by testing variants of the Madrid text with a three-stage solver. The August and September numerical headers both begin with 3. Tested a rotation to rank 2 on each row.
- **16 Dec 2026** · The first transcription gave DIPLOMATIOKY. Rechecked the first letter of group 17 against the image and read C, yielding DIPLOMATICKY. Preserved TY in the literal output and the disagreement between the heading and the body.
- **16 Dec 2026** · Re-encrypted all 20 groups. Checked the same key on HCP 311. In a retrospective letter-pair comparison with the Madrid text, the recovered setting ranked first of 6,460 rotations. This comparison was made after key recovery.
- **16 Dec 2026** · Reran the recovery from the original transcriptions with the September starting rank fixed and the Madrid text as the source. No advance registration or independent human image check is claimed.

## Image checks and limits

- **[410](readings/410.md)** · After reviewing the scan and plaintext we changed these typed letters, numbered from the start of the sheet. 20 O→C. Proposed changes in the reading only, at D positions 3 N→U, 30 Z→L, 104 A→O, 112 N→U, 138 O→D, 153 O→A, 156 E→C, 179 N→U, 232 N→U, 239 N→U, 289 Y→J, 301 V→Y, 346 T→E, 354 N→U, 422 E→C. The photographed indicator reads HLUAO. HLUAQ is a possible intended form by comparison with other Bern indicators. Rank 3 works with the observed indicator set aside. The Stockholm text has ANGLOUSA where Bern gives ANGLONSA.

- **[411](readings/411.md)** · Proposed changes in the reading only, at D positions 20 E→C, 28 H→O, 34 E→C, 58 L→I, 262 V→C. The header reads 3370. There are 270 visible letters and the text reaches a coherent ending. We have supplied no extra groups. The overtyped letters at typed positions 187 and 228 are especially doubtful. We retained V and H in the literal output.

- **[414](readings/414.md)** · After reviewing the scan and plaintext we changed these typed letters, numbered from the start of the sheet. 91 R→X, 93 H→B, 96 U→M, 98 R→N, 109 N→M, 112 O→C, 245 N→M. Proposed changes in the reading only, at D positions 15 V→A, 171 O→C, 409 H→A. The faint and overstruck forms in groups 19–23 need particular care. The initial transcription already yields this key. The seven changes above are our proposed readings of the photograph.

- **[415](readings/415.md)** · Proposed changes in the reading only, at D positions 169 C→O, 274 G→C. C at typed position 88 could be an open O. We retain C. The final three Xs are padding.

- **[393](readings/393.md)** · After reviewing the scan and plaintext we changed these typed letters, numbered from the start of the sheet. 81 O→C. The revised C is the first letter of CBPVY. The literal text has TY after X. The reading supplies M after D074. The sheet says Vaše 21. The body ends DVA DVA (22), and the discrepancy remains open.

The positions designated D count from one in the literal decryption. The phrase “first transcription” refers to the input preserved under `data/*-first.txt`. The high-resolution source links and image checksums are in [sources.tsv](sources.tsv). All changes are accessible in the [letter maps](checks/).

The work used OpenAI ChatGPT / Codex (GPT-6 family) for transcription, search design, code, verification and translation, with Python 3 and C++17. Earlier work is credited in [the source notes](METHOD.md#prior-work).
