# Sources and scope

## Manuscript

**Biblioteca Nacional de España, RES/261/58.** *Carta cifrada del Emperador Leopoldo I a Carlos II de España. Praga, 14 abril 1680.* [Catalogue card](https://bnedigital.bne.es/bd/es/card?id=29736cc9-91f0-4f84-b38e-93bb5f93f932) · [Viewer](https://bnedigital.bne.es/bd/es/viewer?id=29736cc9-91f0-4f84-b38e-93bb5f93f932) · [Local reproduction](sources/leopold.jpg)

The page reference is viewer page 5. The day, month and place are visible in the hand. The year comes from the library description. The abbreviated salutation is omitted in the main edition. The title *Rey Católico* is plausible from a later letter. Neither an expansion of that title nor a personal name has been inserted into the opening.

The library viewer was inaccessible from the research environment. For the measurements we used the [complete public reproduction](https://pbs.twimg.com/media/HQg581FXkAAfYCG.jpg?name=orig) from [the public challenge](https://x.com/KurtBravo/status/2093224560829362539), 803 × 1200 pixels. We also compared the two details published with the project, [opening](https://github.com/dbourdeau/cyphersolver/blob/main/docs/leopold1680_lines.jpg) and [closing](https://github.com/dbourdeau/cyphersolver/blob/main/docs/leopold1680_close.jpg). The project notes identify the BNE reproduction as [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Credit belongs to the Biblioteca Nacional de España. The PDF shows crops, enlargements and outlines. The reader draws interactive overlays over the original JPEG. The stored photograph is unchanged.

## Transcription and prior work

[Dan Bourdeau, Cyphersolver, target leopold1680](https://github.com/dbourdeau/cyphersolver/tree/main/targets/leopold1680) · [Study notes](https://github.com/dbourdeau/cyphersolver/blob/main/targets/leopold1680/NOTES.md) · [Numerical challenge 1599](https://cyphersolver.com/solve/1599.html)

The [source transcript](original/transcription.txt) and [partial mark observations](original/strokes.txt) are retained under the [project’s MIT license](original/LICENSE-Cyphersolver.txt). The transcript’s final comment adds the catalogue year after April. The later project notes make clear that it does not appear in the hand. The present edition keeps that distinction. The full [mark index](original/marks.txt) and the proposed reading were made for this analysis.

The repository described the challenge as attempted and open when checked on 16 December 2026 UTC. No earlier decipherment was located in the materials reviewed. This does not establish global priority. No original key or Spanish contemporary decipherment was obtained.

## Independent material

- [David Quiles Albero, “Viajar representando a la corona. Los costes políticos, económicos y personales de la embajada española en Venecia (s. XVII)”](https://doi.org/10.14198/rhm.28826), *Revista de Historia Moderna* 43 (2025), pp. 3–26. Page 5, note 8 lists Antonio Domingo Mendoza Caamaño y Sotomayor, second Marquis of Villagarcía, in Venice from 1677 to 1691. [University of Alicante copy](https://rua.ua.es/handle/10045/155495). His office supports, but does not determine, the expansion of 48.
- [María del Pilar Mesa Coronado, “Carlos II y el Papado. Las negociaciones de una Liga de Italia contra Luis XIV (1674–1684)”](https://doi.org/10.18239/vdh_2020.09.16), *Vínculos de Historia* 9 (2020), pp. 328–344. See p. 339 and notes 31–32, referring to Archivo General de Simancas, Estado, leg. 3062, Rome 18 February and Madrid 2 April 1680. Both French moves and anxiety about the Ottoman threat figure in the discussion. This is background evidence. It cannot resolve 72.
- [Leopold I to Charles II, Vienna, 13 November 1699](https://bibliotecavirtualmadrid.comunidad.madrid/bvmadrid_publicacion/es/bib/601237.do). Real Academia de la Historia, 2/Ms Caja 4 nº 27, Marqués de San Román collection. [Autograph in the Biblioteca Digital de Madrid](https://bibliotecavirtualmadrid.comunidad.madrid/bvmadrid_publicacion/es/media/group/1193514.do?presentation=page&position=3). [Normalized body](comparisons/vienna_1699.txt). This later letter informed the language comparison and supplied the plaintext for a synthetic control. It provides no direct key to the earlier cipher.

## Where to look for confirmation

The following links point to the Austrian State Archives catalogue. They identify relevant material to request or inspect. We did not see the contents of these folders and do not assert that they contain a duplicate of this letter.

| Archive unit | Relevance |
|---|---|
| [HHStA, StAbt Venedig, Weisungen 4](https://www.archivinformationssystem.at/detail.aspx?ID=2226149) | Instructions, 1680–1714. Check the first months for an instruction to coordinate with Spain’s embassy. |
| [HHStA, Österreichische Geheime Staatsregistratur 57-43-2](https://www.archivinformationssystem.at/detail.aspx?ID=3382989) | Count Thurn’s reports from Venice, 1680–1683. |
| [FHKA, SUS RA 281.59](https://www.archivinformationssystem.at/detail.aspx?ID=4026753) | Reports from Domenico Federici in Venice to Leopold, 1679–1680, ff. 534–573. |
| [HHStA, StAbt Spanien, Diplomatische Korrespondenz 59-4](https://www.archivinformationssystem.at/detail.aspx?ID=2494211) | Dynastic correspondence beginning 27 February 1680. A possible source of parallel or subsequent material. The catalogue date range begins after the king’s 8 February letter. |

A second text with the same paired barred and unbarred values could test the nine singleton word codes. The identities of the representatives and the specific negotiations should be established from dated records before being attributed to this letter.

## Texts used by the search

Paths in this section refer to the extracted [evidence archive](Leopold-1680-evidence.zip).

The file `work/madrid.txt` contains a normalized sample of public-domain printed documents. The following four volumes form the sample in this order. OCR errors, editorial matter and spelling variation remain in it.

1. *Colección de documentos inéditos para la historia de España*, [vol. 110](https://archive.org/details/coleccindedocu110madruoft) and [vol. 111](https://archive.org/details/coleccindedocu111madruoft).
2. Francisco Silvela, ed., *Cartas de la venerable madre Sor María de Ágreda y del señor rey don Felipe IV*, [vol. I](https://archive.org/details/cartas-de-la-madre-maria-de-agreda-a-felipe-iv-tomo-i) and [vol. II](https://archive.org/details/cartas-de-la-madre-maria-de-agreda-a-felipe-iv-tomo-ii).

We joined line-end hyphenation, excluded many short or noisy lines, shortened royal titles, folded accents and normalized j, k, v and w to i, c, u and u. Word divisions were retained. The [normalization script](scripts/corpus.py) can rebuild the sample from local copies of the four OCR text files. The sample itself is included for exact reproduction.

The separate [word-count list](comparisons/quijote.tsv) comes from Miguel de Cervantes, *Don Quijote*, [digital text no. 2000](https://www.gutenberg.org/ebooks/2000). Only normalized words and counts are included. The successful graph predictor and four-unit language model used the four correspondence volumes. An earlier exploratory baseline also tried Cervantes. The independent vocabulary comparison uses the novel’s word counts without relying on order. To recreate that index from the same source, supply the downloaded [text](https://www.gutenberg.org/cache/epub/2000/pg2000.txt) to `python3 scripts/lexical.py --index path/to/pg2000.txt`. The source text used here has SHA-256 `8a3738c61aa507f2319fad526a886c2de74c17c7ba1d64726c53d3591fa62321`.
