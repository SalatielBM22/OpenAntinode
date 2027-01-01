# Reusable ecosystem

Licenses are listed in [LICENSING.md](../../LICENSING.md).

| Component | Role | State |
| :--- | :--- | :--- |
| I-Simpa | geometrical/energetic room codes | adopt (P2) |
| PhaseCraft.jl | filter compiler and certifier | adopt (P0) |
| PhaseProbe.jl | measurement of the running digital filter (not acoustics) | use in hardware validation |
| `jsoncons` | JSON and JSON Schema 2020-12 validation | adopt (P0, ADR-0012) |
| `toml++` | PhaseCraft TOML recipe writer | adopt (P0, ADR-0012) |
| `CLI11` | `oa` command line parser | adopt (P0, ADR-0012) |
| `libsodium` | SHA-256 hashing (`INV-08`, system C ABI) | adopt (P0, ADR-0012) |
| `Catch2` | unit tests and floating-point oracle matchers | adopt (P0, ADR-0012) |
| `pocketfft` | fast-build / sanitizer FFT adapter (mitigates R-17) | adopt (P0, ADR-0012) |
| KFR | FFT, filters, resampling | adopt: default FFT (ADR-0009) |
| FFTW | independent FFT check | adopt in tests |
| `libfftl` (FFTL.jl) | FFT with the FFTW3 interface | optional; not a default |
| `Eigen` (3.4.x) | linear algebra (Ceres dependency, `EIGEN_MPL2_ONLY`) | adopt (P1, ADR-0012) |
| SCS | convex cone solver (`3.4.0`) | adopt (P1, ADR-0010, ADR-0012) |
| Ceres Solver | nonlinear least squares with automatic derivatives (`2.2.0`) | adopt (P1, ADR-0010, ADR-0012) |
| `dr_wav` (`dr_libs`) | WAV impulse response reader (C single-header) | adopt (P1, ADR-0012) |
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
