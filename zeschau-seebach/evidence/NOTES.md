# Zeschau to Seebach, 1841–1843

**Proposed bilingual decipherment by prinz and GPT-6.3 Astra**  
Cyphersolver, catalogue 53 · targets/zeschau1841 · research submission for review  
Working edition 25 · results through 10 December 2026

## Scope

Heinrich Anton von Zeschau, Dresden, to Albin Leo von Seebach in St Petersburg. We propose connected readings for all five numerical passages in four letters. We submit them as **read in part**, leaving the degree of recovery for independent assessment. The 5,703 written digits include cancellations. There is no claim that the original key sheet has been located, that every word has been recovered or that this is the first reading of any individual passage.

The companion file Zeschau-Letters-prinz.txt gives the original-language texts, translations, summaries and historical notes. CLEAR marks ordinary handwriting. CIPHER marks our reconstruction. The separate output in lines.tsv and signs.tsv is the key applied to the numbers as transcribed. It contains the failures as well as the successes. See GUIDE.md for field definitions.

## Evidence in a minute

* In June, J6 gives *dasgesandtschafts*. J18 begins *archif*, edited as *Archiv*. At J293, another *Gesandtschafts-* begins with 09, repeating *ge* from the end of *übrige*. The second spelling uses 06 86 for the earlier 288, both *af*.
* J94 gives 796 43 86 09 593, or ch · i · f · f · re. The instruction to repeat the preceding output also supplies the second *m* of *sammeln* in October (O77) and a whole *me* in January’s *en même temps* (B330). Its behavior near boundaries is less clear.
* April P84 gives 248 528 266 706 84 66 7786 546 01, or de · l · as · ie · ce · n · tr · al · e. Every value is also used in German. Compare October O63 and O77 for *glaubwürdige Notizen zu sammeln*. These agreements arose during joint work on the letters.
* J99 includes 593 561 246 564 66 248, or re · gi · st · ra · n · de. The same unusual noun occurs in the handwriting after the numbers. The friendly legation was to keep a sealed chest and issue a receipt. The ordinary text identifies Consul Gütschow as the custodian of the remaining effects and calls for a duplicate inventory. Nothing establishes that the orders were carried out.

## How we obtained the key

Our method falls under “plaintext beside the ciphertext” on the solution form. We also used repetitions across documents. Our starting material included prior transcriptions and observations about the erased pencil glosses. We did not derive the key from ciphertext alone.

1. The early pair readings and many attractive letter guesses broke down in longer passages. We applied Brice Dudout’s published variable-width rule across line breaks. With the faint *que* at 746, the pair 248 968 746 216 and 248 216 968 216 suggested *de quelques* and *desquels*. The common 216 as *s* was productive elsewhere.
2. We enumerated possible divisions of likely words over signs and checked a proposed value at its other occurrences. Requiring complete spellings and fixed values made *politique*, *particuliers* and *circulation* incompatible. The working outputs *politique*, *particulirs* and *circulatidale* suggest that we need restorations and that *da le* belongs to the next words.
3. The repeated German component *Gesandtschafts-* supplied a long series of constraints. The recurring pair 11 216 fits both *ts* pairs. The same table then helped read French, which in turn constrained the German. Samples of nineteenth-century French and German guided vocabulary and spelling. Exact sentences in a reference work were never a condition of acceptance.
4. We checked the leading interpretations against competing words, diplomatic context, and photographic evidence. For example, the January and April report acknowledgments share 764 591 531 764 (19) 988 243 294 733. The extra 19 in April may be silent here. We read *communications contenues dans*, a substantial expansion of the mechanical output.
5. Before full-resolution access, our local notes listed five continuations of January’s final *sur ce su-* after 594. The comparison excluded that sentence and April’s suspected *sujet*. The five were 430111, 43294, 70611, 0111 and 294. The newly transcribed P6 line begins 430111, so 594 43 01 11 gives *su · j · e · t* with i/j interchange. April has 594 706 11. On P4 left, row 7, the cancellation marks cover the eight positions 9–16 predicted for *importants*. The alternative *intéressants* would have required cancellation at 17–22 and a different digit in column 7. Expanding 0033 beyond *po* there remains editorial. These are checks from local research notes. No public freeze was registered.
6. Two supposed January examples of 5531 turned out to be 531. We withdrew the resulting evidence for the German noun. The attached working key retains 5531 and 944 without literal values.

## Transcription doubts

January changes are in January-changes.tsv with coordinates in the earlier public transcription. The last additional line has its own coordinates. For selected erasures and annotations see pencil.tsv. A word read after consulting the decipherment can be influenced by it. We do not count those readings as independent evidence. P6 column 18 may be 4 instead of 1. At A345 an arc over 48 suggests transposing 248 to 284. At B347 the last digit of the country group appears to be 8 rather than 4, based on the lower loop.

For the other letters, twelve.tsv compares the differing first and second readings at aligned columns. A dash denotes an omitted figure. doubts.tsv preserves 97 medium-confidence digits in the published reconciliations and one additional disputed 7. Its column counts refer to the public rows, before our revisions. A question mark means the source lists no specific alternative. The following four decisions change the public readings.

* R5006 P1 L02, column 35. Omit 7. The short stroke contrasts with the longer descenders of 7, and the restored groups include 5581 593 7784.
* R5007 P2 left L03, column 13. Omit 2. The extra stroke appears to join the second 4 to the following 1. Compare the repeated sequence on L08.
* R5007 P2 right L03, column 14. Omit 3. There is only one clear 5 between 8 and 6, restoring 568 561 263.
* R5007 P2 right L04, column 46. Prefer 8 over 3. Two enclosed areas are visible at different thresholds. The group 988 also fits in *Requisiten*.

At R5007 P2 right L04, the disputed columns 61 and 65 favor 248 and 796. The restored *[werden Sie]* requires a slip or an exceptional reading where 798 would fit better. No change is made to the figures. We inspected selected difficult sites in the photographs. We have no fresh independent reading of every digit.

## Remaining gaps

* R5005. Country and institutional names rest partly on context. 0011 is plausibly *Russie* or *russe*. 0064 suggests *Angleterre*. 928 can be *Allemagne* or *Europe*. The second possible diplomatic partner remains unnamed. A Franco-Russian understanding is a historical inference. The last 33 digits after *sujet* are unassigned.
* R5006. The date of the earlier report and the adjective for the Company’s relations with England remain uncertain. The Latin opening appears abbreviated.
* R5007. The noun at J48–52 is unread. Incoming official dispatches are plausible by administrative context. The receipt formula and the last address to the recipient require repair. The final 60 figures and January’s last 33 may include closing signals or padding. Their content and extent in words are unknown.
* R5008. The October appeal is short. The event in Greece is unnamed. The words around *daß es* are partly supplied.
* Throughout, 294 is especially troublesome. The table prints *er* even where *es*, *et* or *est* would fit. The two language-dependent conventions for 44 and 793 remain hypotheses. A count of signs with possible values would overstate recovery.

## Editorial audit

**changes.tsv** places the 249 span proposals against their raw outputs. **changes.txt** does the same for the 24 continuous reading paragraphs as printed in the companion file. The comparison line marks additions with {+text} and removals with {-text}. Case, spacing, punctuation, diacritics, ß/ss, œ/oe and i/j are normalized. Unvalued signs appear in the literal tables as [digits] and in the unresolved column. They contribute no letters to the comparison. Standalone boundary descriptions are editorial notes. For the alternative *im / in*, the comparison uses *in*. Numeric dates and abbreviations can differ from the spelling in the short spans.

The comparison is a reproducible character-level edit, using a longest common subsequence within each unit. Ties favor removing a literal character first. Adjacent letters can be aligned in more than one way. A match alone does not assign an unknown value, establish a word boundary, or imply certainty. For the location of a gap, consult the short span, its groups and its context together. The longer reading is an editorial layer throughout.

## Sources, prior work and credit

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, 10731 Sächsische Gesandtschaft in Russland, Nr. 12, Ministerialdepeschen. Access via DECODE for research. No manuscript images are included.

* https://de-crypt.org/decrypt-web/RecordsView/5005 • I28858, P1–P6
* https://de-crypt.org/decrypt-web/RecordsView/5006 • I28865, P1–P2
* https://de-crypt.org/decrypt-web/RecordsView/5007 • I28868, P1–P2. The manuscript dates the letter to 1842. Its catalog title gives 1846.
* https://de-crypt.org/decrypt-web/RecordsView/5008 • I28871, P1–P2

Daniel Bourdeau’s Cyphersolver project supplied the January transcription and observations on the interlinear pencil. Brice Dudout contributed the segmentation, crediting Fable 5.2 for the proposal. NoAutopilot’s cipher-lab supplied the other three public transcriptions. These contributions should retain their separate credits.

* https://github.com/dbourdeau/cyphersolver/tree/f07cbc07cd0457312c2a5be5b80e62344764b528/targets/zeschau1841
* https://github.com/dbourdeau/cyphersolver/pull/401
* https://github.com/NoAutopilot/cipher-lab/tree/b5a60a87a35ec9df2947c488b7f603a044fba2ab/ciphers/zeschau-seebach-1841/transcription

Prior publication. We found no published version of this four-letter reading. A separate team announced a sealed partial reading of January on 11 November 2026. We did not use its sealed materials. The manuscript itself already has traces of earlier decipherment.

https://github.com/prabal-rje/branicki-1757/blob/d0bff954ac135ad385c2a5b872d0ab7f13fcedf7/zeschau-1841/README.md

Please credit **prinz and GPT-6.3 Astra** for the proposed decipherment and bilingual reconstruction. The research involved iterative work with ChatGPT, including GPT-6.3 Astra, Python programs for sign alignment, alternative spellings and photographic comparisons, and human readings of disputed digits by prinz. Other models and tools were used during the wider investigation. No formal blind human verification level is claimed. Please use only the handle for public attribution.
