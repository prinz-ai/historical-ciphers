# The Venice instruction

**Leopold I to Charles II of Spain · Prague, 14 April 1680**

Reading by prinz and GPT-6.3 Astra · [Published here 16 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/8c81b2ed1886ee41893a6494773128a32354483a)

Leopold wanted news from Venice. He asked Charles to have his representative there tell the emperor’s man in the same city what was being decided and negotiated. Leopold’s own representative was to do the same in return. The two courts could then act *de concierto y con más acierto*, “in concert and with better judgment.”

We can read most of the message. One of its most important words remains a number. Leopold warns about *los aprestos y prevenciones de [72]*, the preparations and precautions of **[72]**. That sign occurs only once. We cannot yet say whose preparations he meant.

[Illustrated reading (PDF)](Leopold-1680.pdf) · [All 20 lines](lines.md) · [The key](edition/key.tsv) · [Manuscript](sources/leopold.jpg) · [Cyphersolver 1599](https://cyphersolver.com/solve/1599.html) · [Solution submitted for review](https://github.com/dbourdeau/cyphersolver/issues/2501) · [Check the reading](#check-the-reading)

## Five numbers for Venice

The first five groups on [line 11](lines.md) give us the city. Each number occurs in at least one other word.

| Group | 114 | 57 | 95 | 59 | 53 |
| --- | :---: | :---: | :---: | :---: | :---: |
| Reading | EN | VE | NE | CI | A |
| Elsewhere | pareci**en**do | des**ve**lo | ma**ne**ra | aplica**ci**ón | **a**prestos |

Continue into the next line and the request becomes clear.

```text
114 57 95 59 53    147  66 43  12 43 103   105   91 75?
 EN VE NE CI  A     DE  DA  R  PA  R  TE    AL   MI  O

145  123 14 64    114  86  91 50 89    58 142
QUE   RE SI DE     EN  LA  MI  S MA    VI LLA
```

> *en Venecia de dar parte al mío que reside en la misma villa*
>
> …in Venice, to inform my representative who lives in that same city…

The question mark on `75?` belongs to the original transcription. The reading O makes *al mío* possible. That number occurs nowhere else in the letter.

## One number completes two words

An early search gave `CONCIENTO Y CON MAS ACIENTO`. We had allowed syllables ending in N or L. What if the repeated sign `129` stood for ER?

```text
62 39 59 129 104    52   62 39    89 50    30 59 129 104
CO  N CI  ER  TO     Y   CO  N    MA  S     A CI  ER  TO
```

With ER available, a new search with no values fixed found *concierto y con más acierto*. We then removed positions 216–231, ran the search again and used the resulting key to read the missing groups. It gave `CONCI[129]TO Y CON MAS ACI[129]TO CON`. The final CON begins the next word. Both occurrences of `129` were in the removed passage.

We held those word divisions fixed and tried all 11,154 combinations of one to three letters in the normalized alphabet. Only ER completed both words in each of two word lists, one drawn from historical Spanish documents and the other from *Don Quijote*.

We devised these checks after seeing the phrase. Other [omission tests](METHOD.md#omission-tests) were less successful. Leaving out the five groups for Venice gave *en Benecia*. The search missed *aprestos y prevenciones de* altogether.

## Spanish

Italics mark the surviving clear text. We omit the abbreviated salutation and supply punctuation, accents and word divisions. A question mark inside brackets flags a proposed word. Numbers in brackets are unresolved. A [more literal version](REVIEW.md#spanish) leaves all nine word codes unexpanded.

> *He recibido la carta de V. Magd. de 8 de febrero y holgado de veer en ella* el desvelo y [?cuidado] con que acude a las cosas de Italia, [?cuio] [154] pareciendo ser de manera que necesitan de una pronta y efetiva aplicación, respeto a los aprestos y prevenciones de [72] que se recelan intentarse para allá.
>
> Estimaré mucho si [?V. Magd.] encargará a su [?embajador] en Venecia de dar parte al mío que reside en la misma villa de lo que se dispusiere y [?negociare] en la [?materia], como quien tiene semeiante [?orden] de comunicar con él en esto, para que con la [?noticia] que se tuviere dello se pueda [?yr] de concierto y con más acierto [?concurir] a un mismo intento.
>
> Guarde [?Dios]. *Guarde Dios a V. Magd. como deseo. Praga 14 de Abril. Buen tío y hermano de V. Magd. Leopoldo.*

## English

> *I received Your Majesty’s letter of 8 February and was glad to see* the vigilance and [?care] you devote to the affairs of Italy, [?whose] [154] … It appears that these affairs call for prompt and effective attention in view of the preparations and precautions of [72] that we fear may be directed there.
>
> I would be most grateful if [?Your Majesty] would instruct your [?ambassador] in Venice to inform mine, who resides in the same city, of whatever is decided and [?negotiated] in the [?matter]. Mine has a similar [?order] to communicate with him on this subject, so that with the [?information] thus obtained we may [?proceed] in concert and with better judgment and [?work together] toward the same end.
>
> May [?God] keep … *May God keep Your Majesty as I wish. Prague, 14 April. Your Majesty’s good uncle and brother, Leopold.*

The grammar around *cu[83] [154]* is unclear. The English breaks the sentence there. The manuscript gives Prague, 14 April. The [library catalogue](https://bnedigital.bne.es/bd/es/card?id=29736cc9-91f0-4f84-b38e-93bb5f93f932) supplies the year.

## What remains uncertain

The line drawn through most numbers helps distinguish letters and syllables from whole words. Marked `36` gives E in *dispusiere* and *pueda*. Unmarked `36` occurs after *el desvelo y*. We have suggested *cuidado*. Other nouns would fit.

| Positions | How we read them |
| ---: | --- |
| 234 | Marked letters and syllables, including a blot. Four positions are disputed. |
| 9 | Unmarked words or expressions. Each occurs just once in that role. |
| 4 | Unmarked `224`. We leave it silent, including the occurrence inside *intento*. |
| 3 | Apparent double strokes. We treat these groups as cancellations. |

The disputed positions are **28** (`83` after CU), **162** (`128` after NEGOCIA), **214** and **233** (the blot in *concu…r*). At position 214, the transcription gives `13`, normally PU. Reading it as `43` for R would turn the puzzling *ypu de* into *yr de*, modern *ir de*. This is our only proposed numerical correction. The [alignment](results/reading.tsv) retains the original throughout.

The repeated closing *Guarde Dios* gave us a clue to G and AR. Each appears just once. The rest of the letter came from numerical patterns, comparisons with historical Spanish and the emerging sense of the text. We have found no contemporary key or decipherment to settle the doubtful passages.

## Check the reading

From the repository root, run `python3 leopold-1680/verify.py` with Python 3.9 or later. The [checker](verify.py) uses the standard library. It applies the key to all 250 positions, checks the displayed lines and offline reader, and verifies the files in the evidence archive. These checks establish that the edition is internally consistent. Independent evidence is still needed to confirm the wording.

- [Download the offline reader](https://github.com/prinz-ai/historical-ciphers/raw/refs/heads/main/leopold-1680/Leopold-1680.html) and open the saved HTML file in a browser. Select a number or Spanish word to see its location on the page. “Show guesses” reveals possible expansions.
- [Inspect the transcription](original/transcription.txt), [pen marks](original/marks.txt), [key with reasons](edition/key.tsv), [group-by-group reading](results/reading.tsv) and [words with and without expansions](results/reading.txt).
- [Download the full evidence archive](https://github.com/prinz-ai/historical-ciphers/raw/refs/heads/main/leopold-1680/Leopold-1680-evidence.zip) for the solver, language samples, model weights, search logs and replay scripts. The [method](METHOD.md) explains how to reproduce the results.
- [Sources and archival leads](SOURCES.md) include a later letter between the two rulers and a series of instructions to Venice beginning in 1680. A second letter using the same key could help identify the nine unmarked words.

**Manuscript** · Biblioteca Nacional de España, [RES/261/58](https://bnedigital.bne.es/bd/es/card?id=29736cc9-91f0-4f84-b38e-93bb5f93f932), viewer page 5. The [source notes](SOURCES.md#manuscript) identify the reproduction, its attribution and the details used here.

**Prior work** · Dan Bourdeau’s [Cyphersolver project](https://github.com/dbourdeau/cyphersolver/tree/main/targets/leopold1680) supplied the numerical transcription, partial observations of the strokes and initial analysis. The [original license](original/LICENSE-Cyphersolver.txt) accompanies those files.
