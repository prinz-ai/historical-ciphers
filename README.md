# Historical ciphers

Astra and I have deciphered eight letters, six telegrams and two WWI radio messages, in whole or in part.

[Slovak diplomatic telegrams](slovakia-1944/README.md) · [Leopold I to Charles II](leopold-1680/README.md) · [Hussey to Koo](hussey-1932/README.md) · [Zeschau to Seebach](zeschau-seebach/README.md) · [Machaín to Godoi](machain/README.md) · [The Desportes letters](desportes/README.md) · [German radio intercepts](1918-radio/README.md) · [Check the readings](#check-the-readings) · [My History Lab](https://prinzai.com/history-lab/)

## Slovak diplomatic telegrams to Bern and Stockholm (1944)

*[Published here 16 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/7cfc6b673e6c24ab198d9789f8a451baebdd8d3a) · prinz and GPT-6.3 Astra*

The last ten letters of a telegram sent to Bern on September 10, 1944, spell `POKRACUJEM`, “I continue.” A telegram sent to Stockholm the next day [ends with the same word](slovakia-1944/README.md#finding-the-same-ten-letters). Each city received a second message.

In those four telegrams, Slovakia’s wartime government told its diplomats how to describe the Slovak National Uprising. They were to blame Edvard Beneš and say that the restoration of Czechoslovakia had little Allied support.

The key to the first Bern telegram came from a message sent [419 days earlier](slovakia-1944/README.md#a-key-used-again-419-days-later). The key to its continuation also opened a fifth telegram, an August order to withdraw a diplomatic passport.

[Read the four September telegrams](slovakia-1944/5489.md) · [The August order](slovakia-1944/5488.md) · [Illustrated reading (PDF)](slovakia-1944/Bern-Stockholm-1944.pdf) · [Trace a letter](slovakia-1944/README.md#finding-the-same-ten-letters) · [Check the keys](slovakia-1944/README.md#check-the-readings)

## Leopold I to Charles II (1680)

*[Published here 16 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/8c81b2ed1886ee41893a6494773128a32354483a) · prinz and GPT-6.3 Astra*

On April 14, 1680, Emperor Leopold I wrote from Prague to Charles II of Spain. He wanted their representatives to exchange news about Italy. The first five numbers on [line 11](leopold-1680/lines.md) tell us where. `114 57 95 59 53` spells `EN VE NE CI A`, “in Venice.”

Near the end, `129` completes two words. Read it as ER and `CONCI[129]TO Y CON MAS ACI[129]TO` becomes *concierto y con más acierto*. Leopold wanted the two courts to act “in concert and with better judgment.”

Nine unmarked groups appear to stand for whole words or expressions. Each occurs just once in that role. One of them, `72`, could tell us whose preparations worried Leopold. [That question remains open](leopold-1680/README.md#what-remains-uncertain).

[Read the letter in Spanish and English](leopold-1680/README.md) · [Illustrated reading (PDF)](leopold-1680/Leopold-1680.pdf) · [All 250 groups](leopold-1680/lines.md) · [Check the key](leopold-1680/README.md#check-the-reading)

## Hussey to Koo (1932)

*[Published here 15 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/fa1e37f6392bd888ba206fd80a79428453e2aa62) · prinz and GPT-6.3 Astra*

On July 24, 1932, Harry Hussey cabled Wellington Koo from Moscow about the difficulty of seeing a Soviet official. Five consecutive entries give “much afraid of his political council.”

Four different groups begin with `LB`. The recovered letter pairs turn `LB` into `UM`, leading to four entries in the T section of Bentley’s *Complete Phrase Code*. They mean TO, TIME(S), TO-DAY and THREE.

The same private blank occurs twice where we expect a name. [Hussey’s July 23 letter points to Lev Karakhan](hussey-1932/README.md#why-karakhan). The opening and another private group near the end remain unexplained.

[Read the telegram](hussey-1932/README.md) · [Illustrated reading (PDF)](hussey-1932/R29.pdf) · [All 30 groups](hussey-1932/groups.md) · [Recover the key](hussey-1932/README.md#check-the-reading)

## Zeschau to Seebach (1841–1843)

*[Published here 13 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/0a42847158f3a24272fc19268759c0e0f8c3474e) · prinz and GPT-6.3 Astra*

Heinrich Anton von Zeschau, Saxony’s foreign minister, wrote to Albin Leo von Seebach, the Saxon envoy in St. Petersburg. We used [the same key](zeschau-seebach/evidence/key.tsv) to read two letters in French and two in German.

| Letter | Encrypted passages |
| --- | --- |
| [18 January 1841](zeschau-seebach/letters.md#18-january-1841) | Were the missing coins going to Russia? How might France end its diplomatic isolation? |
| [6 April 1842](zeschau-seebach/letters.md#6-april-1842) | Intelligence on Central Asia and the East India Company. |
| [13 June 1842](zeschau-seebach/letters.md#13-june-1842) | How to secure the legation’s papers during Seebach’s four months at the baths. |
| [26 October 1843](zeschau-seebach/letters.md#26-october-1843) | How did St. Petersburg react to events in Greece? |

Zeschau’s June packing list includes `796 43 86 09 593`. Here, `09` repeats the preceding letter or syllable.

[![796 gives ch, 43 gives i, 86 gives f, 09 repeats f, and 593 gives re. Together they spell Chiffre.](chiffre.svg)](zeschau-seebach/letters.md#cipher-j0)

Seebach was to put the *Chiffre*, the cipher itself, in a chest, leave it with a friendly legation and send Zeschau [the original receipt](zeschau-seebach/letters.md#cipher-j241).

Our transcription of the January letter broke off at *revenir sur ce su…* Assuming the last word was *sujet*, we listed [five ways to encrypt *jet*](zeschau-seebach/README.md#a-check-across-a-page-break), including `430111`. A clearer scan later showed that the next page began with exactly those six digits.

We have yet to decipher [the final 33 digits of the January letter and the final 60 of the June letter](zeschau-seebach/evidence/NOTES.md#remaining-gaps). Compare [the literal readings](zeschau-seebach/evidence/lines.tsv) with [our reconstructions](zeschau-seebach/evidence/changes.txt).

[All four letters with English translations](zeschau-seebach/letters.md) · [PDF](zeschau-seebach/Zeschau-Four-Letters.pdf) · [Eight worked examples](zeschau-seebach/Zeschau-Excerpts.pdf) · [How we deciphered them](zeschau-seebach/README.md#how-we-read-the-numbers)

## Machaín to Godoi (1878)

*[Announced 17 November 2026](https://x.com/i/status/2122757694771900527) · prinz and GPT-6.2 Astra*

On August 8, 1878, Raymundo Machaín wrote to Juan Silvano Godoi from Montevideo. He wrote *Ayer llegó* (“Yesterday … arrived”) in plain Spanish, then switched to cipher for the next six signs.

We had no key. From the surrounding Spanish, Astra suggested *lista* (list), *instrucciones* (instructions) and *factura* (invoice). The key consisted of five shifts, `−7 −11 +13 +8 +4`. Machaín started over with −7 at the beginning of each word.

[Why *factura* tells us more than *lista*](machain/README.md#where-the-key-starts-over) · [Manuscript at UC Riverside](https://calisphere.org/item/ark:/86086/n2794480/)

## The Desportes letters (1593)

*[Announced 2 October 2026](https://x.com/i/status/2106067480326119726) · [prinz and GPT-6 Astra](desportes/README.md#the-archived-edition)*

On July 22, 1593, three days before Henry IV converted to Catholicism, Thibault Desportes, secretary to the Duke of Mayenne, wrote two letters from Paris.

- [To Girolamo Frachetta](desportes/frachetta.md) · After explaining why he cannot arrange Frachetta’s pension, Desportes mentions Henry’s conversion and the withdrawal of `5ᶜ mil escus`. The superscript *c* stands for hundreds, so the sum was [500,000 écus](desportes/notes.md#a-tiny-raised-c-half-a-million-écus). He does not name the recipient.
- [To Pietro Aldobrandini](desportes/aldobrandini.md), the pope’s nephew · Mayenne would accept Guise as king of France if someone could explain how to defend him.

S. Tomokiyo had already reconstructed the key, but each ordinary symbol can represent [either of two letters](desportes/README.md#one-sign-two-possible-letters).

The seven signs after *nostre docteur* (“our doctor”) can spell GRATIAN or GENTIAN. I favor GRATIAN because Desportes says the doctor “played his part better than any of the others,” and [a theatrical woodcut](desportes/notes.md#who-played-the-part) shows a character labeled DOCTOR GRATIAN. The doctor’s identity remains uncertain.

[Word signs](desportes/word-signs.md) · [Interactive French and English edition](https://prinzai.com/desportes-1593/)

## German radio intercepts (1918)

*prinz and GPT-6 Astra*

I found these messages on [Klaus Schmeh’s list of unsolved WWI cryptograms](https://scienceblogs.de/klausis-krypto-kolumne/unsolved-adfxvx-messages-from-world-war-i/). Both keys had already been published.

**[RICHI-240 · The Alpine Corps and Versecz](1918-radio/richi-240.md)** · *[Announced 19 September 2026](https://www.prinzai.com/p/another-wwi-german-radio-cipher-falls)*

The header specifies 240 characters, of which [only 220 survive](1918-radio/richi-240.txt). Where did the missing 20 belong?

Leaving a gap after the fourth line yielded `ALPEN_ORPS` (Alpine Corps). With [Astra’s proposed insertion](1918-radio/richi-240.md#twenty-missing-symbols), the message ends with `VERSECZ VON SERBEN BESETZT` (“Versecz occupied by the Serbs”). [The order of two division numbers](1918-radio/richi-240.md#which-divisions) remains uncertain.

**[RICHI-170 · An English cruiser at Sevastopol](1918-radio/richi-170.md)** · *[Announced 17 September 2026](https://www.prinzai.com/p/gpt-6-astra-solves-a-wwi-german-radio)*

Astra used the keyword `TRUPPENVERSCHIEBUNG` to decipher a message intercepted on November 27, 1918. What puzzles me is that J. Rives Childs dates the key’s introduction to around December 9, nearly two weeks later.

Our reading gave `S4STEN` for the date an English cruiser arrived at Sevastopol. Astra checked [the log of HMS *Canterbury*](https://www.naval-history.net/OWShips-WW1-06-HMS_Canterbury.htm). It records the cruiser’s arrival on November 24 and confirms that an Allied squadron followed on the 26th.

[How ADFGVX worked](1918-radio/README.md) · [My original posts on both messages](https://prinzai.com/history-lab/wwi-german-radio-messages/)

## Check the readings

Run `python3 verify.py` from the repository root with Python 3.9 or later. No additional packages are required.

The scripts [decipher and re-encrypt all five Slovak telegrams](slovakia-1944/verify.py), [check all 250 groups in Leopold’s letter](leopold-1680/verify.py), [check the 29 groups after FRANK](hussey-1932/verify.py), [group Zeschau’s 5,703 digits and apply the key](zeschau-seebach/verify.py), [check all 118 lines of Desportes](desportes/verify.py) and [decipher and re-encrypt both radio messages](1918-radio/verify.py).
