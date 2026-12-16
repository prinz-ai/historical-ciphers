# Leopold I to Charles II · All 250 groups

[Read the letter](README.md) · [Manuscript](sources/leopold.jpg) · [Original transcription](original/transcription.txt) · [Key](edition/key.tsv) · [Every group with notes](results/reading.tsv)

**Prague, 14 April 1680** · Reading by prinz and GPT-6.3 Astra

Each numbered line gives the ciphertext. Read the letters and syllables directly beneath it, carrying unfinished words across line breaks. The first line ends with `EL DE S`. The next begins with `VE LO`, completing *el desvelo*.

- Brackets preserve unexpanded codes and doubtful syllables. The five question marks on the numerical lines come from the original transcription.
- A ∅ marks a silent `224`. A × marks an apparent cancellation. [The stroke index](original/marks.txt) records the pen marks separately.
- Line 17 keeps the original `13` and its literal value PU. The [proposed reading](README.md#what-remains-uncertain) changes just this occurrence to `43` for R.

```text
01  224 108 64 50
      ∅  EL DE  S

02  57 87 52   36 62 39 145 30 60 64 53 86 50 62
    VE LO  Y [36] CO  N QUE  A CU DE  A LA  S CO

03  15 50 147 40 100 84 30 224 60   83   154 12
    SA  S  DE  I  TA LI  A   ∅ CU [83] [154] PA

04  123 59 114 65 16 43 148 89 95 121 146 95
     RE CI  EN DO SE  R  DE MA NE  RA QUE NE

05  61 14 100 39 64 51 98 42 122 39 100 52 36
    CE SI  TA  N DE  U NA  P  RO  N  TA  Y  E

06  73 101 55 181? 30 42 84 63 59 113 123 50 10
    FE  TI VA    ×  A  P LI CA CI  ON  RE  S PE

07  104 30 87 50 53 42 123 50 104 50 52 42 123
     TO  A LO  S  A  P  RE  S  TO  S  Y  P  RE

08  57 39 59 113 115 148   72 146 16 123 61 86 39 111
    VE  N CI  ON  ES  DE [72] QUE SE  RE CE LA  N  IN

09  103 39 100 43 16 12 121 105 86 224 115 101 89
     TE  N  TA  R SE PA  RA  AL LA   ∅  ES  TI MA

10  123 93 133 14   202 114 63 43 77 121 30 17   48
     RE MU CHO SI [202]  EN CA  R GA  RA  A SU [48]

11  114 57 95 59 53 147 66 43 12 43 103 105 91 75?
     EN VE NE CI  A  DE DA  R PA  R  TE  AL MI   O

12  145 123 14 64 114 86 91 50 89 58 142 148 87
    QUE  RE SI DE  EN LA MI  S MA VI LLA  DE LO

13  146 16 67 50 13 14 36 123 52 95 74 59 30   128
    QUE SE DI  S PU SI  E  RE  Y NE GO CI  A [128]

14  114 86   119 62 90 45? 51 40 114 101 114 153 16 92
     EN LA [119] CO MO   Q  U  I  EN  TI  EN   E SE ME

15  138 39 104? 103   150 148 62 93 97 63 43 62 39 108
     IA  N    ×  TE [150]  DE CO MU NI CA  R CO  N  EL

16  114 115 104 12 121 146 62 39 86   139 145 16 102
     EN  ES  TO PA  RA QUE CO  N LA [139] QUE SE  TU

17  58 153 123 64 143 16 13 36 66 52 13 147 62 39
    VI   E  RE DE LLO SE PU  E DA  Y PU  DE CO  N

18  59 129 104 52 62 39 89 50 30 59 129 104 62 39
    CI  ER  TO  Y CO  N MA  S  A CI  ER  TO CO  N

19  60   120? 43 30 112 91 50 90 111 14 103 39 224 104
    CU [120?]  R  A  UN MI  S MO  IN  ×  TE  N   ∅  TO

20  37 51 126 64   44
     G  U  AR DE [44]
```

A horizontal stroke distinguishes some readings. Compare the unmarked `36` on line 2, an unknown word after *el desvelo y*, with the marked `36` at the end of line 5. The latter supplies the initial E of *efetiva*, followed by FE TI VA on line 6.

The final four marked numbers give G U AR DE. The adjacent clear text begins *Guarde Dios*, which suggested the two otherwise unattested values G and AR. The unmarked `44` may stand for *Dios*.

The [numerical transcription and initial observations](SOURCES.md#transcription-and-prior-work) come from Dan Bourdeau’s Cyphersolver project. The [verification script](verify.py) checks both lines of every pair against the transcription and key.
