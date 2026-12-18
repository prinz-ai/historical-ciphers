# Raymundo Machaín to Juan Silvano Godoi

**Montevideo, 8 August 1878** · **prinz and GPT-6.2 Astra** · [Announced 17 November 2026](https://x.com/i/status/2122757694771900527)

[Read the letter in Spanish and English](letter.md) · [Manuscript](https://calisphere.org/item/ark:/86086/n2794480/)

Three enciphered letters to the Paraguayan politician Juan Silvano Godoi appear together in [Daniel Bourdeau’s catalogue](https://cyphersolver.com/solve/1423.html). The two later correspondents used numbers. Machaín used letters.

On the first page Machaín slips in and out of cipher in the space of a few words. Here is the catalogue’s transcription of one passage.

> Ayer llegó e t o o ll z que a n r e …

*Ayer llegó* means “Yesterday … arrived.” The [annotated first page](https://pbs.twimg.com/media/HXWLuHlW8AEY_kq.jpg?name=orig) gives a different reading of what follows. The five signs `i b o o ll` between dashes spell **Bravo**. Machaín then returns to plain Spanish with *fui a verlo*, “I went to see him.”

## Where the key starts over

We had no copy of the key. Astra used the Spanish that Machaín left in the clear to suggest words for the encrypted passages. Comparing those guesses with the cipher signs gave five shifts, repeated in order within each word.

| Position in a word | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Shift | −7 | −11 | +13 | +8 | +4 | −7 | −11 |
| *lista* (list) | l | i | s | t | a | | |
| *factura* (invoice) | f | a | c | t | u | r | a |

Suppose you have just read *lista*. Which shift do you use next? The word is exactly five letters long. Whether you start over at the next word or simply keep counting, the answer is −7.

Now try *factura*. Its last two letters have already used −7 and −11 a second time. If you keep counting, the next word begins with +13. Machaín begins again with **−7**. The same distinction arises after *instrucciones* (instructions). With thirteen letters, it would leave a continuous key at +8.

[AI News](https://github.com/smol-ai/ainews-web-2025/blob/4a2f3116890abb6d9f8c021e0eb2e3d8f9cd01a5/src/content/issues/26-11-17-gpt-62-astra.md#L138-L141) recorded the words, shifts and restart rule on the day of the announcement. The [working alphabet and examples](letter.md#reading-the-signs) show how to reproduce the names and check the word divisions.

## Manuscript

[Raymundo Machain to Juan Silvano Godoi, 8 August 1878](https://calisphere.org/item/ark:/86086/n2794480/), two leaves. University of California, Riverside, Special Collections, [Juan Silvano Godoi papers](https://oac.cdlib.org/findaid/ark:/13030/kt4779s0t4), MS 003, `curivsc_003_005_046`. The catalogue spells the surname *Machain*.

[All decipherments](../README.md)
