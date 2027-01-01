# ADR-0011: Differentiable processing fits models to measurements

* **Status:** Proposed
* **Date:** 2027-01-01

## Context

The owner wants to keep exploring differentiable DSP (DDSP), which PhaseCraft already uses. DDSP passes gradients through signal-processing operators. Engel et al. (2020) use it to train neural networks; none of the uses below needs a network, which is also how PhaseCraft works.

PhaseCraft at `7e89538` already covers filter design: multipoint FIR with hand-written adjoints and L-BFGS (`src/diff/`), and biquads with ForwardDiff. Its recipe reads one file per position, so filter design needs nothing new here.

## Decision

Use gradients to identify the parameters of physical models from measurements.

| Where | Fitted | Method | When | Accepted if |
| :--- | :--- | :--- | :---: | :--- |
| Driver and enclosure | `Re`, `Le`, `fs`, `Qms`, `Qes`, `Vas/Vb`, tuning, losses | nonlinear least squares with automatic derivatives (classical, no new technique) | P1 | recovers synthetic parameters; then one real driver |
| Subwoofer and source alignment | delay, gain, all-pass | coarse search, then gradient | P1 | beats a grid search at positions not used to fit |
| Room, from impulse responses | reflectivity per surface and band, source response and directivity, late residual | differentiable image source, after Wang et al. (2024) | research, after P1 | predicts unused positions better than the band-table baseline |
| Auralisation (optional) | late reverberation network | differentiable feedback delay network (Franchino & Schlecht, 2026) | later | listening use only, not a prediction engine |

Not used for: convex problems (ADR-0010); filter coefficients (PhaseCraft); I-Simpa particle tracing, which gives no derivatives and stays as an independent check; changes of geometry topology; neural networks, until a non-neural baseline exists.

## Rules

1. **A gradient needs a start inside the right valley.** Two equal sources, cost `-mean cos(2πfδ)`, linear frequency weighting: descent reaches the alignment only from within ±5.8 ms (30–120 Hz), ±0.71 ms (100–1000 Hz) or ±36 µs (20 Hz–20 kHz). Reproduce with `sim/evidence/delay_basin.py`.
2. **Identifiability before optimisation.** From electrical impedance alone, `Bl`, `Mms`, `Cms` and `Rms` cannot be separated: scaling `Bl` by k, `Mms` and `Rms` by k² and `Cms` by 1/k² leaves `Z(ω)` unchanged. Fit `Re, fs, Qms, Qes`, or add a known mass, or a box of known volume with a known cone area. The box volume enters `Z(ω)` only through `Vas/Vb`: fit `Vb` only when `Vas` is already known.
3. Every derivative is compared with finite differences of an independent implementation.
4. Fit and validation use different data.
5. Fitted values are *effective parameters*. They are not material data and not a surface impedance (INV-04).

## Derivatives in C++23

* `std::complex<T>` is unspecified when `T` is not a floating-point type. A model that needs dual numbers uses its own complex type, or separate real and imaginary parts.
* Few parameters: Ceres `Jet` (forward mode).
* Thousands of parameters (room fit): reverse mode, with hand-written adjoints as PhaseCraft does. Enzyme is the alternative (LLVM plugin, needs Clang); not tried.
* The room fit is prototyped in Julia first and ported only if it passes its gate.

## The room method, read in full

Wang et al. fit, from about 12 impulse responses with microphone positions and a planar model of the room: the source position (from arrival times), the source directivity per octave band, a source impulse response, one reflection response per surface (assumed minimum phase) and a spatially uniform late residual. In four rooms with one loudspeaker they predict unused positions better than interpolation and neural baselines.

Limits stated or shown in the paper:

* Diffuse reflection, diffraction, transmission, refraction and high-order reflections are not modelled explicitly; the residual stands in for them.
* The fitted reflectivities are shown qualitatively (carpet absorbs more than wall). They are not compared with measured absorption, so treat them as effective values.
* Training takes 2.8 to 9.6 hours per room for 1000 epochs (their Table 14; hardware not stated). This is the main cost to beat.
* Source localisation failed in two configurations of the irregular room.
* Microphones spread apart did better than clustered ones (tested in one plane); the authors also recommend spreading them in three dimensions.

Their repository has no licence file, so only the method may be used, not the code.

It needs impulse responses with a common timing reference (see [measurement](../acoustics/measurement.md)).
