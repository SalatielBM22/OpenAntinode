# OpenAntinode `[WIP]`

**An open-source, contract-first workbench for electroacoustic prediction, room correction and loudspeaker enclosure design that exports filter specifications to PhaseCraft.jl.**

> *OpenAntinode* is a working name.
> **Status:** Phase 0 — documents, contracts and contract checks. No engine code yet.

## 1. Engineering vision

The product is a loop, not a simulator:

```text
measure -> specify correction -> compile (PhaseCraft) -> predict corrected response -> measure again
                  ^
                  |  room and loudspeaker models (prediction engines) inform the specification
```

This project never authors filter coefficients. It writes recipes and reads sealed manifests. Model parameters (driver, enclosure, delays, and later the room) are fitted to measurements with gradients where that makes sense ([ADR-0011](docs/adr/0011-differentiable-fitting.md)).

## 2. Five-layer ports and adapters

```text
Layer 1  spec/                     contracts (JSON Schema 2020-12)          Apache-2.0
Layer 2  core/                     pure C++23: units, geometry, materials,
                                   modes, enclosure models, calibration,
                                   correction spec                            GPL-3.0-or-later
Layer 3  adapters/                 FFT, files, PhaseCraft and I-Simpa bridges GPL-3.0-or-later
Layer 4  solvers/, apps/, targets/ solver processes, CLI/UI, scanner firmware GPL-3.0-or-later
Layer 5  sim/, hardware/           oracles (Julia, MATLAB), golden vectors,   GPL-3.0-or-later /
                                   scanner hardware                           CERN-OHL-S-2.0
```

Dependencies point inward only (see [overview](docs/architecture/overview.md)).

## 3. Reuse before writing

| Need | Reused component | How |
| :--- | :--- | :--- |
| Particle tracing, classical theory | I-Simpa `spps` and `classicalTheory` codes | Separate processes, unmodified |
| Wave-based low-frequency solver | PFFDTD (candidate) | Separate process |
| FFT and DSP primitives | KFR (FFTW checks it in tests) | Behind one port in `adapters/` |
| Convex and nonlinear optimisation | SCS, Ceres Solver | Behind two ports in `adapters/` |
| Filter synthesis and certification | PhaseCraft.jl | Files only (recipe in, manifest out) |
| UI (later) | Qt 6 | `apps/` |

Reusing an unmodified solver keeps its own validation. The writers and readers around it are new code and must be verified.

## 4. Roadmap

| Phase | Content | Exit criterion |
| :---: | :--- | :--- |
| **P0** | Import REW/FRD multipoint measurements, export PhaseCraft recipe, check the compiled filter, predict corrected response (CLI) | Full loop closed on one real room, including the second measurement |
| **P1** | Rectangular room modes, Schroeder frequency, Sabine/Eyring, material library, sealed/vented enclosure, driver fit from impedance, delay/gain alignment | Each kernel matches its oracle; fits hold on data not used |
| **P2** | I-Simpa bridge, parametric room editor, ESP32 room scanner, first Qt UI | Same case gives the same result from the I-Simpa GUI and from our bridge |
| **P3** | Wave-based solver for the bass range | Analytic rectangular-room modes reproduced |
| **P4** | PA coverage by complex summation of measured loudspeaker data | Two-source interference oracle and field check |

Research track, after P1: fit the room from impulse responses with a differentiable renderer, kept only if it beats the band-table model at unused positions.

## 5. Repository layout

```text
spec/       contracts, examples and check.py
core/       pure C++23 library
adapters/   FFT, measurement files, PhaseCraft and I-Simpa bridges
solvers/    one executable per prediction engine
apps/       command line first, Qt UI later
targets/    esp32-scanner firmware
sim/        independent oracles and golden vectors
hardware/   scanner mechanics and wiring
docs/       adr/, architecture/, acoustics/, references/
```

## 6. Build and check

Needs CMake 3.28+, Clang 20 with libc++ (GCC is not supported, [ADR-0002](docs/adr/0002-cpp23-sanitizers-oracles.md)), Python 3.11+ with `jsonschema`. On Ubuntu 24.04:

```bash
sudo apt install clang-20 llvm-20 libclang-rt-20-dev libc++-20-dev libc++abi-20-dev
```

Another Clang: add `-DCMAKE_CXX_COMPILER=...` to the configure step.

```bash
cmake --preset asan && cmake --build --preset asan && ctest --preset asan
```

Today the only test is the contract check (`spec/check.py`). Nothing has been compiled by PhaseCraft yet.

## 7. Licensing

Code is GPL-3.0-or-later, contracts and documents are Apache-2.0, hardware is CERN-OHL-S-2.0. See [LICENSING.md](LICENSING.md) and [LEGAL.md](LEGAL.md).
