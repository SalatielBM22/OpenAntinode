# ADR-0012: Third-party dependencies, versions and libc++ packaging

* **Status:** Proposed
* **Date:** 2027-01-01

## Context

`ADR-0002` fixes the build toolchain to Clang 20 with `-stdlib=libc++` applied globally in `CMakeLists.txt`. Because `libc++` and `libstdc++` are not ABI-compatible, prebuilt C++ packages from Linux distributions (such as `libgtest-dev`, `libglog-dev`, `libceres-dev` or distro Qt 6) fail to link wherever standard library types cross their interface. Only libraries with a pure C ABI (`FFTW3`, `libsodium`) can be consumed from the system.

Earlier ADRs selected the domain backends (`KFR`, `FFTW`, `SCS`, `Ceres Solver`, `Google Highway`, `I-Simpa`, `Qt 6`), but left open:

* P0 infrastructure required by the contracts in `spec/` and the `oa` CLI (`JSON Schema 2020-12` validation, `TOML` emission for PhaseCraft recipes, `SHA-256` hashing for `INV-08`, CLI argument parsing, and a C++ unit test framework).
* Version constraints and build flags needed to compile the P0/P1 dependency graph cleanly under Clang 20 with `libc++`, without `Boost`, `Abseil` or `libstdc++` leaks.
* Mitigation for risk `R-17` (KFR exceeding 560 s under ASan) during P0, where FFTs up to `2^23` points are needed for the independent minimum-phase check (`ADR-0005`).

## Decision

### 1. Dependency matrix by phase

`core/` remains C++23 standard library only (`ADR-0001`). Every library below links only into `adapters/`, `apps/`, `solvers/` or `tests/`.

| Phase | Role | Library | Target version | SPDX license | ABI / source |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **P0** | JSON & Schema 2020-12 | `jsoncons` | `v1.10.0` (`9e57e42`) | `BSL-1.0` | C++ header-only, CPM |
| **P0** | PhaseCraft recipe TOML | `toml++` | `v3.5.3` (`e2d7b89`) | `MIT` | C++ header-only, CPM |
| **P0** | CLI (`oa`) | `CLI11` | `v2.7.2` (`cbd58a3`) | `BSD-3-Clause` | C++ header-only, CPM |
| **P0** | File SHA-256 (`INV-08`) | `libsodium` | system (upstream `1.0.23-RELEASE`) | `ISC` | C ABI, system (`pkg-config`) |
| **P0** | Unit tests & benchmarks | `Catch2` | `v3.16.1` (`0809213`) | `BSL-1.0` | C++ source, CPM |
| **P0** | Fast-build / sanitizer FFT | `pocketfft` | `2b80f5e` (`mreineck/pocketfft`) | `BSD-3-Clause` | C++ header-only, CPM |
| **P0** | Default release FFT | `KFR` | pinned commit (`ADR-0009`) | `GPL-2.0-or-later` | C++ source, CPM |
| **P0** | Independent FFT check | `FFTW3` | system (`3.3.x`) | `GPL-2.0-or-later` | C ABI, system (tests only) |
| **P1** | Linear algebra (Ceres dep) | `Eigen` | `3.4.x` | `MPL-2.0` | C++ header-only, CPM |
| **P1** | Nonlinear least squares | `Ceres Solver` | `2.2.0` | `BSD-3-Clause` | C++ source, CPM |
| **P1** | Convex cone solver | `SCS` | `3.4.0` | `MIT` | C source, CPM |
| **P1** | Impulse response WAV I/O | `dr_wav` | `48837c8` (`mackron/dr_libs`) | `MIT-0 OR Unlicense` | C single-header, CPM |

Notes on specific choices:

* **REW / FRD / ZMA text parsing:** no external library. Implemented in `adapters/response_files` with `std::from_chars` (verified for `double` on `libc++` 20), locale-independent, zero-allocation and fuzzed with `libFuzzer`.
* **Test framework alternative:** `Catch2 v3` is preferred over `GoogleTest` (`BSD-3-Clause`) for floating-point matchers (`WithinRel`, `WithinAbs`, `WithinULP`) against `sim/golden/` oracles and `GENERATE()` sweeps. `GoogleTest` remains acceptable if death tests become necessary; if used, it must be built from source with `libc++`, never linked from the system.
* **SHA-256 alternative:** if a zero-system-dependency build is preferred over `libsodium`, a single-header `MIT` implementation (`PicoSHA2`) or a self-contained RFC 6234 module in `adapters/` verified against NIST CAVP vectors may replace it.
* **Ceres + Eigen pin:** `Eigen 5.0.x` support exists only on Ceres `main` (unreleased) and introduces an `Abseil` dependency. Pinning `Eigen 3.4.x` with `Ceres 2.2.0` avoids `Abseil` entirely. Define `EIGEN_MPL2_ONLY` to keep licensing strictly within `MPL-2.0`.
* **Official Ceres sources:** use `https://github.com/ceres-solver/ceres-solver` and `https://ceres-solver.github.io/ceres-solver/`. Do not reference `ceres-solver.org` (the domain no longer serves the project).
* **Explicit exclusions:** `Boost` and `Abseil` are not adopted.

### 2. Packaging strategy (`FetchContent` / `CPM.cmake`)

1. All C++ third-party dependencies are managed in a single `cmake/Dependencies.cmake` module using `CPM.cmake` (a thin wrapper over CMake `FetchContent`).
2. Every dependency is pinned to an immutable release tag or full commit SHA **with a verified archive `SHA-256` hash** (`URL_HASH`), and its full `LICENSE` text is checked and recorded in `LICENSING.md` before merge (Gate G5).
3. All C++ dependencies compile inside the project's CMake graph so they inherit `-stdlib=libc++` automatically.
4. Third-party targets **never** link `oa_options` (no project `-Werror` on vendor code) and expose their include directories as `SYSTEM` to prevent warning leakage into project targets.
5. CI and local builds share a source cache via `CPM_SOURCE_CACHE`. No external package manager (`vcpkg`, `Conan`) is introduced during P0–P1; `vcpkg` with a custom `libc++` triplet is reconsidered only if binary dependency build times become a bottleneck in P2.

### 3. Required CMake flags under Clang 20 + `libc++`

* **`KFR` (mitigating risk `R-17`):** in `asan` and `tsan` presets, build with `-DKFR_ENABLE_MULTIARCH=OFF` and a single host/baseline ISA (e.g., `-DKFR_ARCH=avx2`), or select the `pocketfft` adapter behind the `Spectrum` port for sanitizer CI jobs while keeping full multi-arch `KFR` in `release` and scheduled jobs.
* **`Ceres Solver 2.2.0`:** disable `libstdc++`-linked system logging and optional GPU/SuiteSparse dependencies:
  ```cmake
  set(MINIGLOG ON CACHE BOOL "" FORCE)
  set(GFLAGS OFF CACHE BOOL "" FORCE)
  set(SUITESPARSE OFF CACHE BOOL "" FORCE)
  set(EIGENSPARSE ON CACHE BOOL "" FORCE)
  set(USE_CUDA OFF CACHE BOOL "" FORCE)
  set(BUILD_TESTING OFF CACHE BOOL "" FORCE)
  set(BUILD_EXAMPLES OFF CACHE BOOL "" FORCE)
  set(BUILD_BENCHMARKS OFF CACHE BOOL "" FORCE)
  ```
* **`toml++`:** compile with `TOML_EXCEPTIONS=0` if the adapter boundary adopts `std::expected` without exceptions.
* **`SCS`:** build as C (`LANGUAGES C CXX` added to `project()` in `CMakeLists.txt` when P1 starts); unaffected by `libc++`.
* **`Qt 6` (P2, `ADR-0008`):** to avoid maintaining a from-source `libc++` build of Qt 6, the UI may invoke `oa` and solver executables across the process boundary (`ADR-0004`) using distribution Qt 6 packages, rather than linking Qt 6 directly against `libc++` adapters.

## Consequences

* **Not yet compiled:** as of 2027-01-01, none of `jsoncons`, `toml++`, `CLI11`, `Catch2`, `pocketfft`, `Eigen`, `Ceres` or `SCS` has been compiled in this repository with `clang++-20 -stdlib=libc++`. Each dependency must pass `asan`, `tsan` and `release` presets in its introducing pull request.
* **`jsoncons` regex parity check (P0 gate):** `spec/*.schema.json` uses negative lookaheads (`(?!\n)`) in `pattern` fields. `jsoncons` relies on `std::regex` (ECMAScript grammar under `libc++`); the first P0 test suite must run every acceptance and rejection case from `spec/check.py` (29 rejection cases) through the C++ validator to confirm exact parity with Python's `jsonschema`.
* **C language enablement:** adding `SCS` or `dr_wav` in P1 requires `project(openantinode LANGUAGES C CXX)` in `CMakeLists.txt` and scoping `-stdlib=libc++` to `$<$<COMPILE_LANGUAGE:CXX>:-stdlib=libc++>`.
* **License compliance:** every adopted license (`BSL-1.0`, `MIT`, `MIT-0`, `ISC`, `BSD-3-Clause`, `MPL-2.0`, `GPL-2.0-or-later`) is compatible with `GPL-3.0-or-later` (`ADR-0003`). Full `LICENSE` files for newly added dependencies must be inspected and recorded with exact commit hashes in `LICENSING.md` in the PR that introduces each dependency.
