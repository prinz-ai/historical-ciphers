# Historical ciphers

Here are six letters and two WWI radio messages that Astra and I have deciphered, in whole or in part.

[Zeschau to Seebach](zeschau-seebach/README.md) · [The Desportes letters](desportes/README.md) · [German radio intercepts](1918-radio/README.md) · [Check the readings](#check-the-readings) · [My History Lab](https://prinzai.com/history-lab/)

## Zeschau to Seebach (1841–1843)

*7 December 2026 · First working edition by prinz and GPT-6.3 Astra*

Saxony’s foreign minister, Heinrich Anton von Zeschau, wrote these letters to Albin Leo von Seebach, the Saxon envoy in St. Petersburg. Two are in French and two in German. [The same key](zeschau-seebach/evidence/key.tsv) works for both.

| Letter | What did Zeschau encrypt? |
| --- | --- |
| [18 January 1841](zeschau-seebach/letters.md#18-january-1841) | Were the missing coins finding their way to Russia? How might France end its diplomatic isolation? |
| [6 April 1842](zeschau-seebach/letters.md#6-april-1842) | A request for information on Central Asia and remarks on the East India Company. |
| [13 June 1842](zeschau-seebach/letters.md#13-june-1842) | What to do with the confidential papers during Seebach’s four months at the baths. |
| [26 October 1843](zeschau-seebach/letters.md#26-october-1843) | What did St. Petersburg make of events in Greece? |

In June, one of the items Zeschau told Seebach to pack in a chest was `796 43 86 09 593`. (The `09` repeats the preceding letter or syllable.)

[![796 gives ch, 43 gives i, 86 gives f, 09 repeats f, and 593 gives re. Together they spell Chiffre.](chiffre.svg)](zeschau-seebach/letters.md#cipher-j0)

*Chiffre*, i.e., the cipher itself. Zeschau also wanted [a receipt](zeschau-seebach/letters.md#cipher-j241).

Our transcription of the January letter broke off at *revenir sur ce su…* We figured the last word was *sujet* and wrote down [five ways of encrypting *jet*](zeschau-seebach/README.md#a-check-across-a-page-break), including `430111`. When we got a high-resolution scan of the next page, sure enough, it began with `430111`.

We still haven’t figured out [the last 33 digits in January or the last 60 in June](zeschau-seebach/evidence/NOTES.md#remaining-gaps). Compare [what the key gives us](zeschau-seebach/evidence/lines.tsv) with [what we think Zeschau wrote](zeschau-seebach/evidence/changes.txt).

[All four letters with English translations](zeschau-seebach/letters.md) · [PDF](zeschau-seebach/Zeschau-Four-Letters.pdf) · [Eight worked examples](zeschau-seebach/Zeschau-Excerpts.pdf) · [How we deciphered them](zeschau-seebach/README.md#how-we-read-the-numbers)

## The Desportes letters (1593)

*28 September 2026 · [Edition by prinz and GPT-6.2 Astra](desportes/README.md#the-archived-edition)*

On July 22, 1593, three days before Henry IV converted to Catholicism, Thibault Desportes, secretary to the Duke of Mayenne, wrote two letters from Paris.

- [To Girolamo Frachetta](desportes/frachetta.md) · Frachetta won’t be getting his pension. A few lines later, Desportes mentions Henry’s conversion and the withdrawal of `5ᶜ mil escus`. The raised “c” means hundreds, so the amount was [500,000 écus](desportes/notes.md#a-tiny-raised-c-half-a-million-écus). Who got the money is unclear.
- [To Pietro Aldobrandini](desportes/aldobrandini.md), the pope’s nephew · Mayenne would accept Guise as king of France if someone could explain how to defend him.

S. Tomokiyo had already reconstructed the key. The catch is that each ordinary symbol can stand for [one of two letters](desportes/README.md#one-sign-two-possible-letters).

For example, the seven symbols after *nostre docteur* can spell either GRATIAN or GENTIAN. Desportes says that the doctor “played his part better than any of the others.” As it happens, [a theatrical woodcut](desportes/notes.md#who-played-the-part) shows a character labeled DOCTOR GRATIAN. I think that’s a pretty good argument for Gratian. Who Desportes meant by “Doctor Gratian” is another question.

[Word signs](desportes/word-signs.md) · [Interactive French and English edition](https://prinzai.com/desportes-1593/)

## German radio intercepts (1918)

*1–3 September 2026 · Readings by prinz and GPT-6 Astra*

By the time I came across these two messages on [Klaus Schmeh’s list of unsolved WWI cryptograms](https://scienceblogs.de/klausis-krypto-kolumne/unsolved-adfxvx-messages-from-world-war-i/), the keys to both had already been published.

**[RICHI-170 · An English cruiser at Sevastopol](1918-radio/richi-170.md)** · *Verified 3 September*

Why would a key supposedly introduced around December 9, 1918, work on a message intercepted on November 27? I have no idea, but `TRUPPENVERSCHIEBUNG` did.

The message reports an English cruiser’s arrival at Sevastopol. We got `S4STEN` for the date. Astra checked [the log of HMS *Canterbury*](https://www.naval-history.net/OWShips-WW1-06-HMS_Canterbury.htm). The ship arrived on November 24. And, just as the message said, an Allied squadron followed on the 26th.

**[RICHI-240 · The Alpine Corps and Versecz](1918-radio/richi-240.md)** · *Reconstructed 1 September*

“240” is the length of the encrypted message. Count [the characters](1918-radio/richi-240.txt) and you’ll get 220. Where do you put the missing 20?

Leaving a gap after line four gave us `ALPEN_ORPS` (Alpine Corps). With [Astra’s proposed insertion](1918-radio/richi-240.md#twenty-missing-symbols), the message ends with `VERSECZ VON SERBEN BESETZT` (“Versecz occupied by the Serbs”). [The order of two division numbers](1918-radio/richi-240.md#which-divisions) remains unclear.

[How ADFGVX worked](1918-radio/README.md) · [My original posts on both messages](https://prinzai.com/history-lab/wwi-german-radio-messages/)

## Check the readings

Run `python3 verify.py` from the repository root (Python 3.9 or later, no dependencies).

The scripts [regroup Zeschau’s 5,703 digits and apply the key](zeschau-seebach/verify.py), [check all 118 lines of Desportes](desportes/verify.py) and [decipher and re-encrypt both radio messages](1918-radio/verify.py).
