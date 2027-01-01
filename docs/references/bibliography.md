# Bibliography and provenance

Access levels:

* `fulltext_verified` — the text itself was read for the claim (whole text, or the pages listed).
* `library_copy` — a PDF is in the owner's library and its edition was identified from the front matter; the content was not read. No internal pointers, and no claim rests on it yet.
* `abstract_only` — abstract, publisher metadata, or a web page seen only through an extracting fetch.
* `unavailable_verified` — sales page opened, text not accessible.
* `unverified_memory` — not opened.

Only `fulltext_verified` entries may carry equation, section, table or clause pointers. Checked on 2027-01-01.

## Differentiable processing and optimisation

| Reference | Used for | Access level |
| :--- | :--- | :--- |
| Engel, Hantrakul, Gu & Roberts, "DDSP: Differentiable Digital Signal Processing", ICLR 2020 | what DDSP is | `fulltext_verified` |
| Wang, Sawata, Clarke, Gao, Wu & Wu, "Hearing Anything Anywhere", CVPR 2024, [arXiv:2406.07532](https://arxiv.org/html/2406.07532) | room fit from impulse responses (ADR-0011) | `fulltext_verified` (HTML version) |
| Franchino & Schlecht, "Compiling Differentiable Audio Graphs to Real-Time DSP", DAFx26, [arXiv:2606.21277v1](https://arxiv.org/abs/2606.21277) | differentiable reverberation for auralisation | `fulltext_verified` |
| Wu, Boyd & Vandenberghe, "FIR Filter Design via Spectral Factorization and Convex Optimization" | why magnitude lower bounds need another form | `fulltext_verified` (pp. 1 and 6) |
| Boyd & Vandenberghe, *Convex Optimization*, Cambridge University Press, 2004, ISBN 0-521-83378-7 | convex background | `library_copy` |
| [cppreference, `std::complex`](https://en.cppreference.com/w/cpp/numeric/complex) | unspecified for other scalar types | `fulltext_verified` |

## Acoustics and transducers (owner's library)

| Reference | Used for | Access level |
| :--- | :--- | :--- |
| Long, *Architectural Acoustics*, Elsevier, 2006, ISBN 978-0-12-455551-8 | Delany–Bazley model | `fulltext_verified` (p. 266 only) |
| Kuttruff, *Room Acoustics*, 5th ed., Spon Press, 2009 | absorption, room modes, Schroeder frequency, Sabine and Eyring; primary source for the P1 oracles | `fulltext_verified` (pp. 36–38, 73–75, 84 and 140 only; a 4th ed., 2000, is also there, do not mix them) |
| Toole, *Sound Reproduction: Loudspeakers and Rooms*, Focal Press, 2008, ISBN 978-0-240-52009-4 | listening and room behaviour | `library_copy` |
| Beranek, *Acoustics*, 1954 ed., reissued by the Acoustical Society of America, 1993 | lumped-element acoustics | `library_copy` |
| Kinsler, Frey, Coppens & Sanders, *Fundamentals of Acoustics*, 4th ed., Wiley, 2000 | wave acoustics | `library_copy` |
| Dickason, *The Loudspeaker Design Cookbook*, 7th ed., Audio Amateur Press, 2006, ISBN 1-882580-47-8 | enclosure design | `library_copy` |
| Klippel, "Loudspeaker Nonlinearities – Causes, Parameters, Symptoms" (venue and year not on the first page) | large-signal limits of the driver model | `library_copy` |
| Ureda, "Analysis of Loudspeaker Line Arrays", *J. Audio Eng. Soc.* 52(5), 2004 | P4 array oracle | `library_copy` |
| Heil & Urban, "Sound Fields Radiated by Arrayed Multiple-Sound Sources", AES preprint 3269, 1992 | P4 line-source criteria | `library_copy` |
| ISO 3382-1:2009 | room parameters | `library_copy` |
| BS EN 60268-16:2011 (speech transmission index) | only if intelligibility is added | `library_copy`, superseded: see next row |
| [IEC 60268-16:2020, ed. 5.0](https://webstore.iec.ch/en/publication/26771) | current edition of the above | `unavailable_verified` (sales page, CHF 405) |

The library has no book on porous materials.

## Materials, capture and data sources

| Reference | Used for | Access level |
| :--- | :--- | :--- |
| Cox & D'Antonio, *Acoustic Absorbers and Diffusers*, 3rd ed., CRC Press, 2017 — [publisher page](https://www.routledge.com/Acoustic-Absorbers-and-Diffusers-Theory-Design-and-Application/Cox-DAntonio/p/book/9781498740999) | starting point for absorber data and models | `unavailable_verified` (chapter list only) |
| Allard & Atalla, *Propagation of Sound in Porous Media*, 2nd ed., Wiley, 2009 — [table of contents](https://gov.wiley.com/WileyCDA/WileyTitle/productCd-0470746610,descCd-tableOfContents.html) | porous and multilayer models | `unavailable_verified` (contents only) |
| Jaouen, Bécot & Chevillotte, "Characterizations of acoustical porous media", *Frontiers in Acoustics*, 2025 — [article](https://www.frontiersin.org/journals/acoustics/articles/10.3389/facou.2025.1543456/full) | input parameters of Delany–Bazley–Miki and JCA | `fulltext_verified` (sections 1 and 2) |
| Dokmanić et al., "Acoustic echoes reveal room shape", *PNAS*, 2013 — [open copy at EPFL](https://infoscience.epfl.ch/record/186657/files/DokmanicPWLV13.pdf?version=1) | research track on echo geometry | `abstract_only`: abstract-level claim only. The open copy was seen through an extracting fetch; PMC and PNAS ask for a browser check. TODO(verify-fulltext) |
| PTB, [absorption coefficient database](https://www.ptb.de/cms/en/ptb/fachabteilungen/abt1/fb-16/ag-163/faq.html) | data source | `abstract_only`: the page returned HTTP 404 on 2027-01-01; a stored copy was seen through an extracting fetch |
| Benewake, [TFmini Plus datasheet](https://files.waveshare.com/upload/e/e9/SJ-PM-TFmini_Plus-01_A07_Datasheet.pdf) | scanner specification | `abstract_only`: specification values confirmed through an extracting fetch |
| ST, [VL53L5CX product page](https://www.st.com/en/imaging-and-photonics-solutions/vl53l5cx.html) | alternative sensor | `fulltext_verified` (description and features) |
| MathWorks, [setup-matlab](https://github.com/matlab-actions/setup-matlab) | CI licensing | `fulltext_verified` (README) |
| Callister; Chiaverini; Reed-Hill (materials science texts) | suggested by a colleague | `unverified_memory` |

## Software read

| Source | Used for | Access level |
| :--- | :--- | :--- |
| I-Simpa at `929a5c8` | command line codes, licenses | `fulltext_verified` for the files cited; `README.md` partially |
| PhaseCraft.jl at `7e89538` | recipe fields, multipoint input, coherence default, differentiable solvers | `fulltext_verified` for the files and fields cited |
| License files and READMEs listed in [LICENSING.md](../../LICENSING.md) with a commit | licenses | `fulltext_verified` for the license statements |
| KFR `README.md` at `0264374` | compiler support claims (ADR-0009) | `fulltext_verified` for the compiler section |
| GCC 13.3.0 manual source, [`invoke.texi`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-13.3.0/gcc/doc/invoke.texi) | `ggc-min-*` do not affect code generation | `fulltext_verified` for those two entries |

The formulas in `acoustics/prediction-engines.md` and `acoustics/materials.md` were checked against the Kuttruff pages listed above. The oracle code still has to be validated numerically.
