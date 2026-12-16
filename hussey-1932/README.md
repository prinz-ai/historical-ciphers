# A promise for July 25

**Harry Hussey to Wellington Koo · Moscow to Peiping · July 24, 1932**

Reading by prinz and GPT-6.3 Astra · [Published here 15 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/fa1e37f6392bd888ba206fd80a79428453e2aa62)

On Sunday, July 24, Harry Hussey sent Wellington Koo fifteen ten-letter words from Moscow. The thirteenth word, `DAJEFTNLRZ`, tells us when he expected a reply. His letter key changes the first half, `DAJEF`, into `ITWOR`. One line on [page 111 of Bentley’s *Complete Phrase Code*](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf#page=132) gives the entire date, **25th July**.

[Illustrated reading and codebook scans (PDF)](R29.pdf) · [Original telegram, left side of PDF p. 20](https://globalcenters.columbia.edu/sites/globalcenters.columbia.edu/files/content/Beijing/Publications/V.K.%20Wellinton%20Koo%20Exhibition%20Onine/%E9%A1%BE%E7%BB%B4%E9%92%A7%E7%BA%BF%E4%B8%8A%E5%B1%95%E8%A7%88Vol.%201%200828.pdf#page=20) · [All 30 groups and printed entries](groups.md) · [Run the search](#check-the-reading) · [Cyphersolver 7141](https://cyphersolver.com/solve/7141.html) · [Solution submitted for review](https://github.com/dbourdeau/cyphersolver/issues/2498)

## The telegram

> [FRANK] Telegram received, dated [no date follows]. Have delivered your message to [Karakhan?]. I have seen his secretary several times but [Karakhan?] appears to be much afraid of his political council. STOP. Promised answer 25th July as holiday to-day. [ZYUZY] THREE.

The punctuation, capitalization and choice of word endings are editorial. Brackets mark the unresolved opening, a note about the wording of the first entry and the private groups. The printed book supplies STOP and THREE. The line for `UGDEH` says “Telegram received, dated” and the next one already says “Have delivered”.

The receiving form is in the V. K. Wellington Koo papers at Columbia University, Rare Book & Manuscript Library, collection 4078997, KOO-0023-015. It bears the numbers R29 and 0035. Two address words, PHONETTE PEIPING, and the fifteen words below account for the 17 charged words.

```text
FRANKLCIOY ORWTMJLXOU ZTQXELBNOA KHKJEYLXQE
NHEQMYEZOR NHWPEFOOBP LBZHAMDYOQ KHKJETUQDB
ZUOBRTCJHU YEZORERWHF ILMLXALCPH EZQOCTUZAE
DAJEFTNLRZ YENTWLBHBE KHLKHLBMDY
```

## Why Karakhan?

In [a letter dated June 21](https://docs.historyrussia.org/ru/nodes/246734), Koo introduced Hussey to Soviet deputy foreign commissar Lev Karakhan and asked for coded communication with Koo and Nanking. On July 16 Khrisanfov, in Karakhan’s secretariat, recorded receiving letters from Hussey. A [July 23 letter in the same dossier](https://docs.historyrussia.org/ru/nodes/246741) quotes Koo’s instruction to “Make known to Mr. Karakhan” the purpose of the mission. A name fits both occurrences of `KHKJE`, after “to” and before “appears to be”.

There is a timing problem. Karakhan’s covering note puts the delivery of the July 23 letter on July 25. The telegram says a message had already been delivered on July 24. We cannot identify the two deliveries as one event.

The [Politburo minutes of July 16](https://docs.historyrussia.org/ru/nodes/47784) show that the decision to receive Hussey was deferred pending Stalin’s view. [Kaganovich and Molotov proposed two options](https://archive.org/download/B-001-024-878-ALL/Stalin_i_Kaganovich.pdf#page=226). An [editorial note on p. 229](https://archive.org/download/B-001-024-878-ALL/Stalin_i_Kaganovich.pdf#page=227) records Stalin’s approval of the second on July 18, a reply through the secretary without a meeting. The words “much afraid of his political council” are Hussey’s assessment. The minutes establish political involvement but say nothing about Karakhan’s feelings.

The 24th was a day off for Soviet offices on the six-day schedule under [section 4 of the November 1931 decree](https://docs.historyrussia.org/ru/nodes/386298). The telegram does not say who promised an answer or whether it came.

## How the code works

Exchange the letters in each pair, then look up each group of five in [Bentley’s 1921 reprint](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf).

```text
Wire     ABCDEFGHIJKLMNOPQRSTUVWXYZ
Book     TMGIORCYDWZUBPENVFXALQJSHK
Pairs    AT BM CG DI EO FR HY JW KZ LU NP QV SX
```

[Jason Yao’s earlier analysis](https://github.com/dbourdeau/cyphersolver/issues/2186#issuecomment-7689494444) drew attention to the five-letter groups and their repeated beginnings. [Daniel Bourdeau](https://github.com/dbourdeau/cyphersolver/issues/2186#issuecomment-7717177910) checked the structure. Four groups begin with LB. After substitution all four begin with UM and lead to words in the T section of Bentley.

| Wire | Book | Entry |
| --- | --- | --- |
| LBNOA | UMPET | TO |
| LBZHA | UMKYT | TIME(S) |
| LBHBE | UMYMO | TO-DAY |
| LBMDY | UMBIH | THREE |

The breakthrough came from looking for six disguised vowels. In 24 of 27 different body groups, exactly two letters belong to DEHLOT. Matching this set to AEIOUY in the [first machine transcription](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921_djvu.txt) gave a near-fit with nine reciprocal pairs. A false hit on CUBUX gave way to [DUBUS, COUNCIL(S)](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf#page=71). The PDF text layer misread the final S as 8.

We reran the search using an unrestricted one-to-one substitution. It received the five-letter vocabulary and the telegram, without phrase meanings or an assumed first group. Only omitting FRANK allowed a fit. The 23 observed letters have one solution in that model. G, S and V never occur in the body. Of the six possible completions, only the alphabet shown above pairs every letter. All six give the same text.

## What remains open

- **FRANK.** The substitution gives RFTPZ. [Printed p. 76](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf#page=97) skips FRANK and [p. 186](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf#page=207) skips RFTPZ. [Page v](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf#page=12) suggests COLOC as an optional book identifier, which would encrypt to GEUEG. We leave FRANK separate.
- **ZYZWO and ZYUZY.** Bentley suggests [entering private names](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf#page=11) in its blank supplement. Both codewords appear on [the final page](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf#page=318). ZYZWO occurs twice. The other blank, ZYUZY, could hold a signature or numbering marker. The [Second Series](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf#page=272) uses these strings for numerical prefixes. It requires a three-digit second part. The following groups in the telegram give I HAVE, APPEAR(S) TO BE and THREE. The numerical series encodes 003 as ZWEFS.
- **THREE.** A [neighboring draft to Hussey](https://globalcenters.columbia.edu/sites/globalcenters.columbia.edu/files/content/Beijing/Publications/V.K.%20Wellinton%20Koo%20Exhibition%20Onine/%E9%A1%BE%E7%BB%B4%E9%92%A7%E7%BA%BF%E4%B8%8A%E5%B1%95%E8%A7%88Vol.%201%200828.pdf#page=21) opens “Yours four received”. This suggests the messages may have been numbered. The draft refers to FOUR.
- **Earlier knowledge.** [Jin Guangyao’s 1999 article](https://web.archive.org/web/20211124185820id_/http://jds.cssn.cn/webpic/web/jdsww/UploadFiles/zyqk/2010/12/201012101634170584.pdf#page=7), p. 311, note 2, cites the July 20 and 24 telegrams together and discusses the secretary. It gives no continuous decryption or key. We found no earlier published solution in the material we could check. A contemporary decipherment could survive in the [1932 telegram folder](https://tecang.fudan.edu.cn/repositories/2/archival_objects/7937). A [code book listed elsewhere](https://tecang.fudan.edu.cn/repositories/2/archival_objects/11052) has yet to be connected to R29.

## Check the reading

From the repository root, using Python 3.9 or later, run either command offline.

```sh
python3 hussey-1932/verify.py
python3 hussey-1932/recover.py
```

[verify.py](verify.py) checks the key against the [transcription](R29.txt), the [27 different entries](entries.tsv) and the [four-line alignment](alignment.txt). It reverses all 145 body letters. Twenty-six groups have printed English meanings. Three land on private blanks.

[recover.py](recover.py) uses only the [transcription](R29.txt) and [word list](vocabulary.txt). It also removes all occurrences of each different body group in turn and tests whether the remaining groups predict it. Each of the 27 predictions is unique. This retrospective check verifies letter assignments, leaving the private meanings open.

To reproduce the word list from the original scan, download the [1921 PDF](https://archive.org/download/CompletePhraseCode1921/CompletePhraseCode1921.pdf) and run `python3 hussey-1932/recover.py CompletePhraseCode1921.pdf` with PyMuPDF 1.26.6. The script extracts five-letter strings on PDF pages 24–318 after replacing 8 with S and 0 with O. The list contains 31,060 distinct strings including incidental English words and scanning errors. We checked the actual entries against the print and a [University of California copy](https://archive.org/download/bentleyscomplete00bentrich/bentleyscomplete00bentrich.pdf).
