# ADR-0005: PhaseCraft boundary — recipe in, manifest out, fail closed

* **Status:** Proposed
* **Date:** 2027-01-01

## Context

PhaseCraft.jl compiles a TOML recipe (schema 0.3.0) and seals a coefficient manifest. The recipe has boost, cut and modal limits, but no per-frequency mask. `band_low_hz`/`band_high_hz` are the band in which errors are **measured**; they do not by themselves forbid correction outside it.

PhaseCraft is still under revision (owner, 2027-01-01): its output is **untrusted**. Known problems: risk R-11, and false minimum phase in crossovers (owner report, not reproduced here).

## Decision

1. This project writes the recipe and one response file per position. It never authors coefficients.
2. Limits are always written explicitly, never left to defaults.
3. After compilation, the response of the quantized taps is evaluated against the mask. A violation rejects the result.
4. A constraint that cannot be written and cannot be checked afterwards aborts the export.
5. Only measured responses are written as positions. At `7e89538` a position without coherence is treated as coherence 1 (`_coh2` in `src/diff/DiffFIRMultiPoint.jl`), so a simulated response would count as a perfect measurement.
6. Claims in the manifest are re-checked by separate code. For minimum phase this matters: at `7e89538`, `certify_minphase_auto` runs the Schur–Cohn test up to 4096 taps (and whenever `|h_N| >= |h_1|`), and above that an argument-principle test on an 8x grid with no sufficiency bound; its own comment says a zero just outside the circle can pass. Reproduced at that commit: a 4099-tap filter with a zero pair 1e-7 outside the circle was returned as `argument_principle_minphase`, while exact Schur–Cohn returns `non_minimum_phase`. This project uses a grid bound that is sufficient, and treats *undecided* as rejected.

## Consequences

The mask is verified, not optimized. The recipe has no per-band control, so some rejections cannot be fixed by changing it. The better fix is a mask field in the PhaseCraft recipe (proposal to that project).
