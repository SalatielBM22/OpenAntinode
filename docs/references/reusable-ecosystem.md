# Reusable ecosystem

Licenses are listed in [LICENSING.md](../../LICENSING.md).

| Component | Role | State |
| :--- | :--- | :--- |
| I-Simpa | geometrical/energetic room codes | adopt (P2) |
| PhaseCraft.jl | filter compiler and certifier | adopt (P0) |
| PhaseProbe.jl | measurement of the running digital filter (not acoustics) | use in hardware validation |
| KFR | FFT, filters, resampling | adopt: default FFT (ADR-0009) |
| FFTW | independent FFT check | adopt in tests |
| `libfftl` (FFTL.jl) | FFT with the FFTW3 interface | optional; not a default |
| SCS | convex cone solver | adopt (P1) |
| Ceres Solver | nonlinear least squares with automatic derivatives | adopt (P1) |
| Clarabel.jl | oracle for convex problems | adopt in `sim/` |
| MapAnything | room geometry from photos | later |
| DiffRIR (paper) | method for the room fit | reimplement; its code has no license |
| HwyFFTL | FFT on Google Highway | watch: first phase |
| Google Highway | SIMD for our own kernels | only where profiling shows need |
| PFFDTD | wave-based FDTD | evaluate (P3) |
| edg-acoustics | wave-based discontinuous Galerkin | evaluate; license not checked |
| pyroomacoustics | image source and ray tracing in Python | cross-check |
| SM FieldLab | earlier design by the same owner | unvalidated reference: charter, constraints, correction mask idea |
| awesome-acoustic | curated list | source for further candidates |
