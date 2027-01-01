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
| `pocketfft` | BSD-3-Clause | GitHub repo metadata at `2b80f5e`; verify `LICENSE.md` full text before wiring | Planned (P0 sanitizer/fast FFT, ADR-0012) |
| `jsoncons` | BSL-1.0 | Release `v1.10.0` (`9e57e42`); verify `LICENSE` full text before wiring | Planned (P0 JSON Schema 2020-12, ADR-0012) |
| `toml++` | MIT | GitHub repo metadata at `v3.5.3` (`e2d7b89`); verify `LICENSE` full text before wiring | Planned (P0 PhaseCraft recipe writer, ADR-0012) |
| `CLI11` | BSD-3-Clause | Release `v2.7.2` (`cbd58a3`); verify `LICENSE` full text before wiring | Planned (P0 `oa` CLI, ADR-0012) |
| `libsodium` | ISC | Release `1.0.23-RELEASE`; verify `LICENSE` full text before wiring | Planned (P0 SHA-256 via system C ABI, ADR-0012) |
| `Catch2` | BSL-1.0 | GitHub repo metadata at `v3.16.1` (`0809213`); verify `LICENSE.txt` full text before wiring | Planned (P0 unit tests, ADR-0012) |
| `Eigen` (3.4.x, `EIGEN_MPL2_ONLY`) | MPL-2.0 | Pending full `COPYING.MPL2` check at pinned 3.4.x tag | Planned (P1 Ceres dependency, ADR-0012) |
| `dr_wav` (`dr_libs`) | MIT-0 or Unlicense | Commit `48837c8`; verify `LICENSE` full text before wiring | Planned (P1 WAV impulse response reader, ADR-0012) |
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
