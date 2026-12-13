# Two German radio intercepts, November 1918

**Readings by prinz and GPT-6 Astra**, published in September 2026.

An English cruiser enters Sevastopol harbour. Serbian forces enter Versecz. Two short German reports preserve the news, each with a different obstacle to reading it.

| Intercepted | Report | What made it difficult | Reading | Published |
| --- | --- | --- | --- | --- |
| 11 November 1918 | [RICHI-240 · The Alpine Corps and Versecz](richi-240.md) | Twenty symbols missing, three unit digits unresolved by the key | Reconstructed 1 September 2026 | [19 September 2026](https://www.prinzai.com/p/another-wwi-german-radio-cipher-falls) |
| 27 November 1918 | [RICHI-170 · Ships at Sevastopol](richi-170.md) | A key dated to December works on a November intercept | Verified 3 September 2026 | [17 September 2026](https://www.prinzai.com/p/gpt-6-astra-solves-a-wwi-german-radio) |

The reports come from J. Rives Childs’s collection. George Lasry supplied the [challenge transcripts and original page excerpts](https://scienceblogs.de/klausis-krypto-kolumne/unsolved-adfxvx-messages-from-world-war-i/) for [entry 46 in Klaus Schmeh’s list](https://scienceblogs.de/klausis-krypto-kolumne/2017/02/23/the-top-50-unsolved-encrypted-messages-46-unsolved-adfgvx-cryptograms-from-world-war-1/). The two text files here contain just the surviving ciphertext bodies, in groups of five.

## How the messages work

In these intercepts, RICHI identifies the ADFGVX system and the number gives the stated length of the encrypted part. The six letters A, D, F, G, V and X label the rows and columns of a square. Each pair selects one of 36 letters or digits. To scramble the pairs, the sender writes the symbols across rows and reads the columns in a secret order. The two reports use different keys.

[George Lasry, Ingo Niebel, Nils Kopal and Arno Wacker](https://doi.org/10.1080/01611194.2016.1169461) explain the intercept headers in section 5.1 of [their study of the Eastern Front messages](https://www.apprendre-en-ligne.net/crypto/bibliotheque/PDF/adfgvx.pdf#page=12). Their work recovered keys and readings across the larger collection.

## Reproduce the readings

From the repository root, run the following with Python 3.9 or later. It needs no packages or network access.

```sh
python3 1918-radio/verify.py
```

The [verification script](verify.py) reverses the transposition and looks up each pair. An underscore marks a pair affected by a gap. A question mark marks an unknown square entry. In the recovered German, X often separates words or clauses.

The script checks the exact original and amended readings of RICHI-170. For RICHI-240 it tests all 120 assignments of the five missing digit labels and confirms that each re-encrypts to the same reconstructed ciphertext. Removing the proposed block recovers all 220 surviving symbols. This shows why historical evidence matters even after the German becomes legible.

Each page distinguishes the September proposal from subsequent corrections and independent reviews. The script reproduces the results from the proposed keys and repairs. It does not rerun the searches that found them.
