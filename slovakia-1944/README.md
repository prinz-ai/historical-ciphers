# What Bratislava told its diplomats

**Slovak Ministry of Foreign Affairs to Bern and Stockholm · August and September 1944**

Reading by prinz and GPT-6.3 Astra · [Published here 16 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/7cfc6b673e6c24ab198d9789f8a451baebdd8d3a)

On 10 September 1944, less than two weeks into the Slovak National Uprising, the Foreign Ministry sent Bern a telegram ending in one word, *Pokračujem* (“I continue”). Another telegram followed. On 11 September Stockholm received the same instructions in two parts.

The four sheets have different keys. The text tells us what the two legations were supposed to say about the future of Czechoslovakia. In both long telegrams the instruction reads, in translation,

> Inform local officials and foreign representatives that the restoration of Czechoslovakia has hardly any supporters on either the Anglo-American or the Russian side.

[Eight-page report (PDF)](Bern-Stockholm-1944.pdf) · [September texts and keys](5489.md) · [August text and key](5488.md) · [Interactive reader](Telegram-reader.html) · [Check the readings](#check-the-readings)

## The two pairs

| Date | Legation | First telegram | Continuation |
| --- | --- | --- | --- |
| 10 September | Bern | [80263 · 88 groups](readings/410.md) | [80264 · 54 groups](readings/411.md) |
| 11 September | Stockholm | [80267 · 92 groups](readings/414.md) | [80268 · 57 groups](readings/415.md) |

The sender, Polyák, cited a Reuters report about the Czechoslovak government in London asking the Allies for help. He accused Edvard Beneš of provoking the uprising. The continuations denied the presence of Czech troops and claimed that Czech agents had spread a story about President Jozef Tiso’s assassination. Tiso was alive.

These are the wartime regime’s claims. A [U.S. diplomatic telegram of 31 August](https://history.state.gov/historicaldocuments/frus1944v03/d462) independently records the appeal for help. It also reports Jan Masaryk’s account that leaders inside the country had decided when to rise. We have yet to identify the precise Reuters dispatch.

The wording changes between cities. Bern’s continuation refers to *spomenutých agentov* (“the agents mentioned”). Stockholm has *uvedených českých agentov* (“the Czech agents mentioned”). Both omit an instruction in [the Madrid dispatch of 9 September](https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-409/SOLUTION.md) to inform Slovaks in the United States.

## Finding the same ten letters

In a transposition cipher the letters stay the same and move to different positions. The last word of each long telegram survives exactly. To check it by hand, open either transcription below and count letters from one, including the five-letter indicator and skipping spaces and the numerical header.

| Final word | P | O | K | R | A | C | U | J | E | M |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Bern](data/410.txt) | 96 | 255 | 56 | 341 | 146 | 53 | 150 | 90 | 384 | 222 |
| [Stockholm](data/414.txt) | 264 | 430 | 177 | 207 | 153 | 199 | 263 | 310 | 435 | 241 |

The [Bern map](checks/map-410.tsv) and [Stockholm map](checks/map-414.tsv) give the positions for every word. In the [offline reader](Telegram-reader.html), download the raw HTML file, open it in a browser and select a Slovak word. **Trace a letter** shows where it appears on the sheet. **Inspect the key** follows it through all three rectangles.

## A key used again 419 days later

A [19 July 1943 telegram to Bern](https://crypto.hcportal.eu/dashboard/cryptograms/289) survives alongside a draft in clear. We matched that draft to its ciphertext to reconstruct three rows of column ranks. We rotated each row until 3 came first instead of 2. Those rows gave the text of the first September telegram to Bern without a guess at its contents. That reading then helped us find the first Stockholm key.

For the two continuations we worked from variants of [JOPPA5’s Madrid reading](https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-409/SOLUTION.md). Madrid used a Kryha machine. Its wording gave us a starting point for recovering the different hand ciphers used for Bern and Stockholm.

## A fifth telegram

The second Bern key worked once more. Rotating each of its rows to start at 2 opened [80226, sent to Bern on 7 August](readings/393.md).

> Communicate my instruction No. 80216 and take back the diplomatic passport. [This] also deals with your No. 22.

The [earlier instruction](https://crypto.hcportal.eu/dashboard/cryptograms/388) survives with a clear copy. Two details in the August order still need attention. The key gives *ty* where we expect *tým* (“by this”), and the heading says “your 21” while the encrypted body ends *dva dva* (“two two”).

## Check the readings

All 311 visible groups are accounted for. The five indicators occupy 25 letters. The other 1,530 letters pass through three transpositions. Re-encryption reproduces each transcription exactly. The cross-document key transfers and the different wording recovered in parallel messages provide the evidence for the readings.

The [five bilingual texts](readings/) mark every supplied or changed letter in square brackets. Across the four September telegrams, 25 proposed changes affect 24 words. The August text supplies one letter. Under [Cyphersolver’s word rule](METHOD.md#counting-words), both Stockholm texts and the August order count as read. The two September Bern telegrams count as read in part.

Run these commands here with Python 3.9 or later. They need no extra packages or internet connection.

```sh
python3 verify.py --details
python3 trials.py
python3 rotations.py
```

The [method](METHOD.md) explains how to reproduce the original search with C++17. The [work log](WORKLOG.md) includes unsuccessful approaches. The [evidence ZIP](https://github.com/prinz-ai/historical-ciphers/raw/refs/heads/main/slovakia-1944/Slovak-telegrams-evidence.zip) contains the complete edition, offline reader, code, recorded runs and checksums.

**Sources** · Slovenský národný archív, Bratislava, Ministerstvo zahraničných vecí, box 42. [Photographs and checksums](sources.tsv) · [Prior work](METHOD.md#prior-work) · [Cyphersolver 5489](https://cyphersolver.com/solve/5489.html) · [Cyphersolver 5488](https://cyphersolver.com/solve/5488.html)
