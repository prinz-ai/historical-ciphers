# RICHI-240 · The Alpine Corps and Versecz

[Radio messages](README.md) · [Surviving ciphertext](richi-240.txt) · [Original article](https://www.prinzai.com/p/another-wwi-german-radio-cipher-falls) · [Verification](verify.py)

**prinz and GPT-6 Astra** · Reconstructed 1 September 2026 · Published 19 September 2026

The [second intercept on printed page 176](https://scienceblogs.de/klausis-krypto-kolumne/files/2017/02/ADFGVX-cryptogram-15.png) begins `GGDAA FXAVD`. Its heading records reception at 3.38 a.m. on 11 November 1918. Under the usual conventions, `2305 (10) 3 TLE` indicates transmission at 11.05 p.m. on 10 November in three parts. The reconstruction covers the first part.

## Reading

> To Supreme Army Command. 11th Army. Alpine Corps in the Peterreve–Verbasz area. [217th and 219th Divisions and 6th Reserve Division] on the Nagybecskerek–Versec line. Versec occupied by Serbian forces.

The unit identifications in brackets come from historical evidence. The German below uses the proposed 20-symbol restoration and leaves the three unknown digits open.

```text
AN O H L
11 ARMEE
ALPENKORPS RAUM PETERREVE VERBASZ
21? 21? ? RDD LINIE NAGYBESSKEREK VERSECZ
VERSECZ VON SERBEN BESETZT
```

The line breaks and spacing are editorial. The English interprets `RDD` as a reserve division designation and normalizes `NAGYBESSKEREK`. Versecz appears twice because one sentence ends with the town and the next begins with it.

## Twenty missing symbols

The heading says 240, but only 220 symbols survive. The search tried published keys and different placements of missing symbols, scoring the results against German letter patterns. A single gap after the fourth printed line brought out `11XARM_E`, `ALPEN_ORPS` and `SERBEN__SETZT`. The underscores mark positions affected by the gap.

The proposed insertion goes after group 32, `XGVDX`, before `XFXDF`.

```text
VFFXX DXXVV XDXDX GXXAF
```

The [published key for 10–12 November](https://scienceblogs.de/klausis-krypto-kolumne/files/2017/02/adfgvx_keys.pdf) gives the following column ranks and square.

```text
9 12 7 11 3 8 16 6 14 2 10 15 5 13 1 4

   A D F G V X
A  4 A R U T 1
D  O I F S K N
F  3 ? B Z P V
G  L D ? J M X
V  C W H Q 2 E
X  ? G 0 ? Y ?
```

At this alignment, **97 of the 120 plaintext positions** follow from surviving pairs and known square entries. Twenty depend on the insertion. Three have both symbols present but an unknown square entry. The insertion preserves all 220 symbols in the transcript. Other completions of the gap remain possible.

## Which divisions?

The five blank cells contain the digits 5 through 9. Only XA, GF and XX occur in this report. This gives 60 possible ordered triples. The radio message alone cannot select one.

A [French telegram of 19 November](https://real-eod.mtak.hu/19844/13/documents.pdf#page=153) from General Franchet d’Esperey to Clemenceau and Foch describes the situation on 11 November. It mentions the 11th Army, the Alpine Corps, the 217th and 219th Infantry Divisions and the 6th Reserve Division. See document 39, printed page 79. [The municipal history of Vršac](https://www.vrsac.com/Page.aspx?Lang=srb&Page=istorija&Pid=7) dates the entry of Serbian troops into the town to 10 November.

| Reading | XA | GF | XX | Basis |
| --- | --- | --- | --- | --- |
| 217, 219, 6 | 7 | 9 | 6 | September proposal following the order in the French report |
| 219, 217, 6 | 9 | 7 | 6 | Later comparison with other traffic using the same key |

[icekylinx and GPT-6 Astra Pro](https://github.com/icekylinx/adfgvx-cipher/blob/7062aa9b57a66ce3d652941f5ab117a1d9a1de13/pages/176.md#source-p176b) reproduced the reconstruction. Their [shared-key analysis](https://github.com/icekylinx/adfgvx-cipher/blob/7062aa9b57a66ce3d652941f5ab117a1d9a1de13/experiments/nov10_joint_completion/README.md) favours the second order if a date in another message refers to the Romanian mobilization decree signed on 9 November. Both orders keep the same 20-symbol insertion and reproduce all the surviving ciphertext.
