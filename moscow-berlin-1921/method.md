[All 19 telegrams](README.md)

# How to check the SOLNZE readings

Fifteen dispatches survive here in nineteen copies. Four appear twice. Each message page gives a proposed Russian text, an English translation, the archive reference, the intercepted groups and a record of changes. The two transmissions of the *Bagdad* report have different headers and different figures. Each has two surviving copies.

**Editorial marks.** ⟦Brackets⟧ mark restored or supplied wording, [?word] a tentative reading and [...] a gap. Word division, capitalization and punctuation are editorial. The cipher can use И for Й and Е for Ё. НР introduces a number, ТЧК a stop, ЗПТ a comma and ДВТЧ a colon. Spelled digits are often rendered as numerals. A legible table output may still reflect a mistake in transmission or copying. English translations follow the edited Russian.

**Reading the figures.** Take the last two digits of a four-digit group. The third digit selects the row and the fourth the column. Both axes run 1 to 9, then 0. A question mark in the source is an uncertain figure. A group of the wrong length or an unreadable last pair yields a middle dot. A terminal token excluded from the active count yields a dash. The label “edge” in a comparison sets a possible filler aside. The first pairs carry additional information in [№ 322](322.md).

## Archives and dates

The Polish copies come from the Central Military Archive in Warsaw (CAW–WBH), NDWP Division II, I.301.8.660 and 663. Links give the original PDF page counted from one. The American copies come from the U.S. National Archives, RG 59, microfilm M316. The U.S. High Commission at Constantinople forwarded the intercepts in batches. The outer number, relay number and number in the body can differ. So can the dates of composition, relay, interception and covering dispatch. R885b, M156 and M951 are working labels. The attached image references identify the messages.

## Recovery and checks

OpenAI Codex assisted with archival searches, transcription, programming, cryptanalysis, reading and translation. Daniel Bourdeau’s [study of the collection](https://cyphersolver.com/kopp1921.html) and the Cyphersolver catalogue supplied leads. **Craig Vander Galien published the four SOLNZE tables** linked below. This edition applies those keys to additional sheets and compares different copies. The tables below agree with all 400 entries in the four public key files, including the unresolved C1 cell.

### Polish intercepts

The catalogue supplied the first locations. To look for additional copies, I compared strings of digits and ranked dense lines on 1,401 PDF pages in files I.301.8.660 and 663. A small classifier trained on known layouts helped separate likely four-digit lines from five-digit ones for visual inspection. I transcribed active groups, compared surviving copies and tried the fixed tables. I kept the damaged figures in the direct output. Each comparison records the additional readings, including changes of length. An alternative reading can be tested without changing the table.

For a language check I compared four digit orders, 34, 43, 12 and 21, under C1–C4 and two variants of a separate March table. The positions count from the left. The check used a smoothed Russian language model of up to four letters trained on an edition of [Martov’s letters](https://www.lib.ru/HISTORY/FELSHTINSKY/martov.txt). Soft signs and missing values reset the context. No word division or editorial substitution entered the score. Separately for each copy, I made 999 shuffles of the entire active group stream and recorded the best of those 24 readings for each shuffle. The control is conditional on the chosen documents and models. It does not measure transcription accuracy, prove priority or certify every word. Duplicate copies are not independent trials.

### American intercepts

For the May texts the baseline is the reviewed microfilm transcription. I rechecked each block, including the heading and terminal marks. For the April texts the transcription was fixed from digit recognition before editorial changes.

For roll 41 the six-reader mean is the fixed image transcription throughout, even where another reading is better Russian. The convolutional models used labelled digits from other microfilm sheets with simulated ink spread. None trained on the four target pages 882, 885, 888 or 1059. Output scores were averaged per digit. A previous reader, four additional models trained to see all four figures at once and visual checks were used for comparison, with no silent replacement of baseline groups. All use the same scans. Their scores are not independent votes or calibrated probabilities.

In the comparison of numbers I held each proposed span fixed. For each integer 1–9,999, I spelled each digit separately, permitting НОЛЬ or НУЛЬ for zero and the omission of a final soft sign. Where the first letter was presumed lost I removed it before comparing lengths. I compared ten individual readers and the two family means under three settings, giving 36 comparisons. These are correlated trials. I scored the two digits of each possible pair together. The first setting takes the highest-scoring pair per letter. The second allows occasional digit errors or exchanges. The third increases that allowance and averages over pairs for the same letter. I retained the best spelling of each number in each trial. This is a test of a specific format. Missing groups, a different word boundary or an ordinary number word can defeat it. The direct output has no such constraints.

## Keys

The label above each grid matches the key column in the [telegram list](README.md#the-telegrams).

### C1

[Craig Vander Galien’s contribution](https://github.com/dbourdeau/cyphersolver/pull/2342) · [Key file](https://github.com/dbourdeau/cyphersolver/blob/30f87372f3ed1601f3b1dccfb6264f26d6686400/targets/solnze1921c1/key.json)

~~~text
TABLE C1
    1 2 3 4 5 6 7 8 9 0
1   О П А Н Н И Л Р Е Б
2   О П А Н Н И Л Р Е Б
3   Я Ю Ы · Ь Щ Ш Ч Ц Х
4   О П А Н Н И Л Р Е Б
5   Ф У Т С Р П О Н М Л
6   Ф У Т С Р П О Н М Л
7   К И З Ж Е Д Г В Б А
8   К И З Ж Е Д Г В Б А
9   К И З Ж Е Д Г В Б А
0   О П А Н Н И Л Р Е Б
~~~

### C2

[Craig Vander Galien’s contribution](https://github.com/dbourdeau/cyphersolver/pull/2343) · [Key file](https://github.com/dbourdeau/cyphersolver/blob/30f87372f3ed1601f3b1dccfb6264f26d6686400/targets/solnze1921c2/key.json)

~~~text
TABLE C2
    1 2 3 4 5 6 7 8 9 0
1   Д Е Ж З И К Л М Н О
2   О П Р С Т У Ф Х Ц Ч
3   Р С Т У Ф Х Ц Ч Ш Щ
4   Е Ж З И К Л М Н О П
5   М Н О П Р С Т У Ф Х
6   И К Л М Н О П Р С Т
7   Ф Х Ц Ч Ш Щ Ь Ы Ю Я
8   А Б В Г Д Е Ж З И К
9   С Т У Ф Х Ц Ч Ш Щ Ь
0   Л М Н О П Р С Т У Ф
~~~

### C3

[Craig Vander Galien’s contribution](https://github.com/dbourdeau/cyphersolver/pull/2344) · [Key file](https://github.com/dbourdeau/cyphersolver/blob/30f87372f3ed1601f3b1dccfb6264f26d6686400/targets/solnze1921c3/key.json)

~~~text
TABLE C3
    1 2 3 4 5 6 7 8 9 0
1   З И К Л М Н О П Р С
2   О П Р С Т У Ф Х Ц Ч
3   Р С Т У Ф Х Ц Ч Ш Щ
4   И К Л М Н О П Р С Т
5   Н О П Р С Т У Ф Х Ц
6   Г Д Е Ж З И К Л М Н
7   А Б В Г Д Е Ж З И К
8   Л М Н О П Р С Т У Ф
9   Е Ж З И К Л М Н О П
0   Ц Ч Ш Щ Ь Ы Ю Я А Б
~~~

### C4

[Craig Vander Galien’s contribution](https://github.com/dbourdeau/cyphersolver/pull/2380) · [Key file](https://github.com/dbourdeau/cyphersolver/blob/30f87372f3ed1601f3b1dccfb6264f26d6686400/targets/solnze1921c4/key.json)

~~~text
TABLE C4
    1 2 3 4 5 6 7 8 9 0
1   Ф Х Ц Ч Ш Щ Ь Ы Ю Я
2   О П Р С Т У Ф Х Ц Ч
3   Л М Н О П Р С Т У Ф
4   О П Р С Т У Ф Х Ц Ч
5   М Н О П Р С Т У Ф Х
6   Е Ж З И К Л М Н О П
7   И К Л М Н О П Р С Т
8   В Г Д Е Ж З И К Л М
9   А Б В Г Д Е Ж З И К
0   Р С Т У Ф Х Ц Ч Ш Щ
~~~
