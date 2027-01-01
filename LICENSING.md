# Licensing

| Path | License |
| :--- | :--- |
| `core/`, `adapters/`, `solvers/`, `apps/`, `targets/`, `sim/`, CMake files | GPL-3.0-or-later |
| `spec/`, `docs/`, root documents | Apache-2.0 |
| `hardware/` | CERN-OHL-S-2.0 |

`REUSE.toml` is the machine-readable map. The CERN license text and annotation are added with the first hardware design file.

## Third-party components (none vendored yet)

| Component | License | Checked how | Rule |
| :--- | :--- | :--- | :--- |
| I-Simpa (`spps`, `classicalTheory`) | GPL-3.0 | `README.md` at `929a5c8`; these sources carry no per-file notice | Pinned submodule, unmodified, separate processes |
| I-Simpa `lib_interface` | GPL-3.0-or-later | Headers of part of its files | Allowed |
| TetGen (inside I-Simpa) | AGPL-3.0-or-later or commercial | `src/tetgen/LICENSE`, same commit | Separate executable only, never linked |
| KFR | GPL-2.0-or-later or commercial | Project README | Allowed |
| FFTW | GPL-2.0-or-later or commercial | License page | Allowed; independent check in tests |
| FFTL.jl and its `libfftl` | MIT | `LICENSE` at `591dc37` (v0.3.6) | Optional FFT backend |
| SCS | MIT | `LICENSE.txt` at `090d8d0` | Planned |
| Ceres Solver | BSD-3-Clause | `LICENSE` at `320296a` | Planned |
| Clarabel.cpp | Apache-2.0 | `LICENSE.md` at `0de6259` | Alternative to SCS |
| Clarabel.jl | Apache-2.0 | `LICENSE.md` at `fbc5dd0` | Oracle in `sim/` |
| OSQP | Apache-2.0 | `LICENSE` at `1572ae0` | Not needed yet |
| HiGHS | MIT | `LICENSE.txt` at `ae2dc9e` | Not needed yet |
| Enzyme | Apache-2.0 with LLVM exceptions | `LICENSE` at `8b5477a` | Alternative for derivatives, not tried |
| MapAnything code and `map-anything-apache` checkpoint | Apache-2.0 | `README.md` at `b9e220c` | Optional, separate process. Never the CC BY-NC 4.0 checkpoint |
| DUSt3R, MASt3R | CC BY-NC-SA 4.0 | `LICENSE` at `4c24a6e`, `f5209af` | Not adopted (non-commercial) |
| VGGT | VGGT License (no military use; only one checkpoint is commercial) | `LICENSE.txt`, `README.md` at `a288dd0` | Not adopted |
| `hearinganythinganywhere` (DiffRIR) | no license | Repository has no license file or note | Do not copy any code |
| Google Highway | Apache-2.0 or BSD-3-Clause | Project README | Allowed |
| PFFDTD | MIT | Project README | Allowed |
| pyroomacoustics | MIT (code) | `LICENSE` | Cross-check only; data sources need their own check |
| Qt Quick 3D, Qt Graphs | GPL for open-source users | Qt licensing page | Allowed under this project's GPL |
| HwyFFTL | MIT | `LICENSE` | Candidate FFT backend |

## Rules

1. No `GPL-2.0-only` dependency: it cannot be combined with GPL-3.0.
2. PhaseCraft.jl stays MPL-2.0. The boundary is files; no GPL code moves into it.
3. If this project is ever offered as a network service, review the AGPL network clause for TetGen first.
4. Data (materials, loudspeakers, measurements) needs its own license. "Free to download" is not a license.
