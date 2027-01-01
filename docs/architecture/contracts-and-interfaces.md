# Contracts and interfaces

## File contracts

See [spec/README.md](../../spec/README.md). Paths inside a document are relative to that document.

## Ports

| Port | Purpose | First adapter |
| :--- | :--- | :--- |
| `Spectrum` | Real FFT and convolution | KFR (FFTW checks it in tests) |
| `ConicSolver` | Convex problems | SCS |
| `LeastSquares` | Nonlinear fits with derivatives | Ceres Solver |
| `ResponseReader` | FRD, REW text, impedance text such as ZMA (P1), later WAV impulse responses | text parsers |
| `RecipeWriter` / `ManifestReader` | PhaseCraft boundary | TOML and JSON |
| `SolverRunner` | Launch an engine and read its result | local process |

## Solver process protocol

```text
<solver> <request.json> <output-dir>
```

* Exit status: `0` result written, `1` invalid request, `2` solver failure.
* `result.json` is written last, under a temporary name and then renamed.
* Progress lines on stdout: `PROGRESS <0..1>`.
* No network access. Same request and seed give the same result where the engine allows it.

## PhaseCraft mapping

| `correction.json` / `measurement.json` | Recipe |
| :--- | :--- |
| (fixed) | `schemaVersion = "0.3.0"`, `workflow = "FIR_SYNTHESIS"`, `design.method = "adjoint_grad"` |
| correction `id` | `name` |
| `sample_rate_hz` | `specification.fs_hz` |
| `target` | `specification.target` |
| `band_hz` | `specification.band_low_hz`, `band_high_hz` (error band only) |
| `max_boost_db`, `max_cut_db`, `schroeder_hz`, `max_modal_boost_db` | same names in `specification` |
| `max_group_delay_ms`, `max_preringing_db`, `max_true_peak_dbtp` | same names in `specification` |
| `phase_mode` | `design.phase_mode` |
| `max_taps` | `design.n_taps <= max_taps` (odd for linear phase); `design.n_fft`: a power of two not smaller than `n_taps` |
| (exporter option) | `quantization.coeff_format`: `Q1.23` or `Q1.31` on this route |
| `excursion_hpf_hz` (optional) | `specification.excursion_hpf_hz` |
| positions: file and weight | `specification.measurement.files`, `weights` (file names must be unique) |
| `mask`, `mask_tolerance_db` | no field: checked after compilation |

`adjoint_grad` takes one REW, Open Sound Meter or FRD file per position. Only measured responses are written (ADR-0005).

## Mask check (proposed)

`H(f)` is the response of the quantized taps, `G = 20 log10 |H(f)|`, and `t = mask_tolerance_db`.

The overall level of a compiled filter is not 0 dB: PhaseCraft removes the level offset from its error and may attenuate broadband. A rule on absolute gain would therefore accept a relative boost. The rows use `R = G - g0`, where `g0` is the median of `G`, sampled on a logarithmic frequency grid, over the `allow` and `attenuation_only` regions.

| Policy | Accept when |
| :--- | :--- |
| `allow` | `max_cut_db - t <= R <= max_boost_db + t` |
| `attenuation_only` | `max_cut_db - t <= R <= t` |
| `do_not_correct` | `\|R\| <= t` |

Also:

* Below `schroeder_hz`, `R <= max_modal_boost_db + t`.
* Everywhere, `G <= max_boost_db + t` (PhaseCraft's ceiling is on absolute gain).
* `max_cut_db` is checked here even though it is also written to the recipe (risk R-11).

## Minimum-phase check (proposed)

Runs on the quantized taps, only when `phase_mode` is `minimum` or the manifest claims minimum phase. A causal FIR with `h[0] != 0` is minimum phase when the net phase change of `H(e^jω)` over one turn is zero. The grid is accepted only if every sample satisfies `|H| > |H'| Δω/2 + M2 Δω²/8`, with `M2 = Σ n² |h[n]|`, which makes the sampled phase steps exact up to rounding. Otherwise it is refined, and if that fails the result is *undecided* and the filter is rejected. Reference implementation: `sim/evidence/minphase_winding.py`. A filter with zeros on or very close to the unit circle (deep stopbands) is undecided, so it is rejected even if it is correct; whether this happens with PhaseCraft output has to be tried.

## Not yet in the contracts

`measurement.schema.json` has no impedance format. It is added together with the P1 driver fit.
