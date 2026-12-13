# RICHI-170 · Ships at Sevastopol

[Radio messages](README.md) · [Surviving ciphertext](richi-170.txt) · [Original article](https://www.prinzai.com/p/gpt-6-astra-solves-a-wwi-german-radio) · [Verification](verify.py)

**prinz and GPT-6 Astra** · Reading verified 3 September 2026 · Published 17 September 2026

The [intercept on printed page 217](https://scienceblogs.de/klausis-krypto-kolumne/files/2017/02/ADFGVX-cryptogram-19.png) is headed `LP v NKJ` and dated 27 November 1918 at 1.27 a.m. Its 34 groups contain all 170 symbols advertised in the heading.

## Reading

> An English cruiser arrived at Sevastopol on the [24th]. An Allied squadron follows on the 26th.

The September decipherment gives the following German with spacing added. The awkward verb and first date are preserved.

```text
EIN ENGLISCHER KREUZER EINLIEG X SEWASTOPOL X S4STEN X
EIN GESCHWADER DER X ALLIIERTEN FOLGT 26STEN X
```

The message gives no ship name. On 24 November, HMS *Canterbury* logged securing to buoys 4 and 8 in Sevastopol harbour at 10.20 a.m. The 26 November entry records the Allied squadron’s arrival at 11.30 a.m. Both entries appear in the [transcribed ship’s log](https://www.naval-history.net/OWShips-WW1-06-HMS_Canterbury.htm).

A [German naval telegram copy](https://catalog.archives.gov/id/336972949) also reports the 24th and 26th and shares the reference BMK 10534. See US National Archives, RG 242, T1022, roll 1238, PDF page 354, item 3. Its routing and wording differ, so it may be a related report or forwarding. The research team had seen this lead before the fixed-key test.

## The December key

The research tested three key variants from J. Rives Childs’s *The History and Principles of German Military Ciphers, 1914–1918* against 22 unchanged transcripts. The keyword on PDF page 214 and [square on page 215](https://www.prinzai.com/p/gpt-6-astra-solves-a-wwi-german-radio) gave a coherent reading of this one. Childs places the key’s use from around 9 December, almost two weeks after the intercept. The date discrepancy remains open.

```text
Keyword     T  R  U  P  P  E  N  V  E  R  S  C  H  I  E  B  U  N  G
Rank       16 13 17 11 12  3  9 19  4 14 15  2  7  8  5  1 18 10  6

   A D F G V X
A  T R U P E ?
D  N V S C 2 H
F  ? I ? B 1 G
G  6 A 0 D 3 F
V  ? J 9 K L M
X  O Q W X Y Z
```

Sort the keyword alphabetically, counting equal letters from left to right. Divide the ciphertext into columns in that order. The final physical column, G, takes eight symbols. The others take nine each. The first two physical columns, T and R, begin at positions 135 and 108 in the ciphertext. Those symbols are A and V. The square gives AV = E, the start of EIN.

## Where the date comes from

1. The typed square resolves **84 of 85 characters**. The date reads `S?STEN`. A pencilled 4 at AX supplies the remaining character, yielding `S4STEN`. The annotator and date of the pencil marks are unknown.
2. [Christian Horvat](https://www.prinzai.com/p/another-wwi-german-radio-cipher-falls/comment/342221967) proposed changing the 94th symbol on 21 September 2026. In group 19 that changes `AVXFF` to `AVXVF`. With the pencil reading, this gives `24STEN`. The [transcript](richi-170.txt) remains unchanged.
3. *Arrived* is an interpretation of `EINLIEG`. The more idiomatic `EINLIEF` would require a separate change at position 39. Neither version in the script makes that change.

[Klaus Schmeh discussed the result](https://klausschmeh.net/adfgvx-top-50-cipher-mystery-solved-by-aiwwi/) on 21 September. [icekylinx and GPT-6 Astra Pro](https://github.com/icekylinx/adfgvx-cipher/blob/7062aa9b57a66ce3d652941f5ab117a1d9a1de13/pages/217.md#source-p217) later reproduced the arithmetic and distinguished the pencil reading from the typed table.
