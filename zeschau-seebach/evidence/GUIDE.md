# The four dispatches, digit by digit

Start with **spans.tsv**. Find J94 and read across. The five groups `796 43 86 09 593` give `ch i f f re`. The second f comes from repeating the preceding output. Now compare J319. The proposed *[werden Sie] dagegen* requires an editorial repair. The manuscript has 796 where *Sie* would suggest 798. The literal column keeps the ch.

All tables use UTF-8 and tabs. Import **every column as text** to preserve leading zeroes and long numbers. Read each stream top to bottom. The table covers the numerical passages only.

| Stream | DECODE | Date | Language | Rows | Digits | Groups | Spans |
|---|---|---|---|---:|---:|---:|---:|
| A | R5005 | 18 January 1841, first passage | French | 45 | 2,532 | 876 | 101 |
| B | R5005 | 18 January 1841, second passage | French | 26 | 1,271 | 443 | 51 |
| P | R5006 | 6 April 1842 | French | 11 | 691 | 240 | 44 |
| J | R5007 | 13 June 1842 | German | 14 | 949 | 349 | 40 |
| O | R5008 | 26 October 1843 | German | 5 | 260 | 98 | 13 |

## How to reproduce the alignment

**lines.tsv** retains all 5,703 digits of the working transcription, including apparent cancellations. January panels follow P2, P4, P1, P5, P3, P6. The June catchword 53386 repeats the start of the next page and is counted only there. The `revision` column gives changes from the earlier public rows in the form `column@old>new`, with a dash for an empty string. Columns start at 1 in the earlier row. There are 16 local changes in January, one additional 39-digit line, one change in April and three in June. Some are uncertain.

Join the rows within each stream. If the next two figures are 00, 55 or 77, take four figures. Otherwise take three for a first digit of 2, 5, 7 or 9, and two for any other digit. Repeat. Across the 29 split groups, `>` marks a fragment continuing on the next row and `<` marks the continuation. The first fragment receives the whole output. The continuation receives only `<`.

**signs.tsv** gives one row per group. Revised `sign_id` numbers start at zero in each stream. Coordinates use the line tag followed by a one-based column in the revised row. Both endpoints are inclusive. Flags identify cancellations, several special readings, boundary clusters and unread passages.

**key.tsv** contains all 191 group types. Use the fr or de column for the language of the stream. Empty cells supply no letters. A language with no observed example is also blank. The 152 types with a literal cue include tentative and single-occurrence guesses. The remaining types include conjectural word codes, possible markers, mechanical cuts, unknowns and the repeat instruction. Counts include every occurrence, even in unread passages.

The baseline freezes one cue per sign, except for the two explicit language splits at 44 and 793. The latter remains a substantial conflict. For 09, copy the immediately preceding output within that stream if it consists of letters. Otherwise keep [09]. Of 32 occurrences, 22 allow a mechanical copy. A copy at a boundary or in an unread ending has no presumed linguistic meaning. Every other blank prints as its digits in brackets. No group is silently dropped.

**spans.tsv** links the groups to 249 proposed readings. The stable `span_id` and sign references in its notes preserve earlier editorial numbering. P6a and P6b belong to January B. Use `first_sign` and `last_sign` for the current indices. The literal column simply joins the outputs. The proposed wording restores word breaks, i/j, accents, punctuation, inflections and omitted letters. Brackets mark larger guesses or gaps. Even unbracketed words can require restoration.

## What to check closely

- Spans A77, A249 and B423 retain the apparent strikes on 988, 294 791 46 and 06. The proposed wording omits them.
- At A325 the mechanical cuts give 210 262 38. Reading 21[02]6 238 instead, setting aside the internal 02, suggests *s · mo*. At A345 a mark may transpose 248 to 284.
- January photographs give 531 at both supposed French parallels to 5531. **5531 and 944 are unassigned** in June’s first noun. No literal value is assumed for 943 either.
- The last 33 January digits and the last 60 June digits remain unread. January’s final line has an uncertain 1 or 4 in column 18. The table uses 1. The mechanical cut 980 may be spurious. The output in both tails is printed solely for inspection.

## Checking the result

For a quick check, concatenate the digit rows inside each stream, then join those five streams in A, B, P, J, O order without spaces or a final line break. The 5,703 ASCII digits have the following SHA-256 digest.

    f4534b3b1152476554a12de51432c04890c493a927fca709c4823d9235b03633

Rebuild each stream from the groups in signs.tsv and compare it with those rows. For each sign, look up the fr or de value in key.tsv, applying the 09 rule above. Compare the results with the output column and concatenate them by span_id. They should reproduce all 249 literal cells of spans.tsv. That check establishes what the proposed key produces. It cannot validate the language, handwriting or editorial guesses.

The companion text and all evidence files except the checksum list itself are covered by SHA256SUMS.txt. Place the companion text beside the extracted files to check both attachments together.
