# Limitations and risks

| ID | Risk or limit | Handling |
| :--- | :--- | :--- |
| R-01 | Energetic models (`spps`, `classicalTheory`) carry no phase and do not predict room modes | Flag results below the Schroeder frequency as invalid |
| R-02 | Material data usually dominates prediction error | Provenance, in-situ fit, uncertainty |
| R-03 | Loudspeaker data: GLL is closed, CLF binary access needs contact with the CLF Group | Start with own polar measurements |
| R-04 | TetGen is AGPL-3.0-or-later | Separate executable; review before any network service |
| R-05 | PhaseCraft recipe has no mask | Post-compile check (ADR-0005); propose the field upstream |
| R-06 | HwyFFTL is in its first phase: complex transforms of 5-smooth sizes only, no real FFT | KFR now |
| R-07 | Time-of-flight sensors struggle with glass, mirrors and dark surfaces | Compare with a tape measure; manual editing |
| R-08 | MATLAB automatic licensing needs a public repository | Committed golden vectors |
| R-09 | Four prediction engines are a large scope for a small team | Phases with exit criteria; P0 has no solver |
| R-10 | SM FieldLab decisions were never tested in practice | Used only as unvalidated reference |
| R-11 | In PhaseCraft `7e89538`, route `adjoint_grad` accepts `max_cut_db` but uses it only in the warm start (and as a floor under `excursion_hpf_hz`); the certification checks the boost ceiling, not a cut floor. From code reading, not reproduced | Check the floor after compilation; report upstream |
| R-12 | A FIR of N taps resolves roughly `fs / N`; narrow bass corrections at 48 kHz need thousands of taps and long group delay | Exporter warns; consider IIR for the modal range |
| R-13 | The mask has no transition width: a cut next to a `do_not_correct` region can violate it | Test with compiled filters; add a transition field if needed |
| R-14 | P0 depends on PhaseCraft producing filters that pass the mask, which has not been tried | First task of P0: compile the example recipe and apply the check by hand |
| R-15 | `libfftl` cannot run under ASan or TSan | Not a default dependency (ADR-0009) |
| R-16 | PhaseCraft is under revision; false minimum phase in crossovers (owner report) | Independent mask and minimum-phase checks (ADR-0005) |
| R-17 | KFR has not been run under sanitizers | First CI job |
| R-18 | A gradient fit can stop in a local minimum or return one of many equivalent parameter sets | Rules of ADR-0011 |
| R-19 | The differentiable room method has published code without a licence | Reimplement from the paper; copy no code |

## Open questions

* Room fit: Julia prototype first (proposed), or C++ directly.

* Confirm the `g0` definition against compiled filters (cuts covering more than half of the allowed range pull the median down).
* Which wave-based solver: PFFDTD (MIT) or edg-acoustics (license not checked).
