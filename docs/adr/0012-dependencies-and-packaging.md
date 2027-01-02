# ADR-0012: Third-party dependencies, versions and libc++ packaging

* **Status:** Proposed
* **Date:** 2027-01-01

## Context

`ADR-0002` fixes the build toolchain to Clang 20 with `-stdlib=libc++` applied globally in `CMakeLists.txt`. Because `libc++` and `libstdc++` are not ABI-compatible, prebuilt C++ packages from Linux distributions (such as `libgtest-dev`, `libglog-dev`, `libceres-dev` or distro Qt 6) fail to link wherever standard library types cross their interface. Only libraries with a pure C ABI (`FFTW3`, `libsodium`) can be consumed from the system.

Earlier ADRs selected the domain backends (`KFR`, `FFTW`, `SCS`, `Ceres Solver`, `Google Highway`, `I-Simpa`, `Qt 6`), but left open:

* P0 infrastructure required by the contracts in `spec/` and the `oa` CLI (`JSON Schema 2020-12` validation, `TOML` emission for PhaseCraft recipes, `SHA-256` hashing for `INV-08`, CLI argument parsing, and a C++ unit test framework).
* Version constraints and build flags needed to compile the P0/P1 dependency graph cleanly under Clang 20 with `libc++`, without `Boost`, `Abseil` or `libstdc++` leaks.
* Mitigation for risk `R-17` (KFR exceeding 560 s under ASan) during P0, when the independent minimum-phase check (`ADR-0005`) is built.

## Decision

### 1. Dependency matrix by phase

`core/` remains C++23 standard library only (`ADR-0001`). Every library below links only into `adapters/`, `apps/`, `solvers/` or `tests/`.

| Phase | Role | Library | Target version | SPDX license | ABI / source |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **P0** | JSON & Schema 2020-12 | `jsoncons` | `v1.10.0` (`9e57e42`) | `BSL-1.0` | C++ header-only, CPM |
| **P0** | PhaseCraft recipe TOML | `toml++` | `v3.5.3` (`e2d7b89`) | `MIT` | C++ header-only, CPM |
| **P0** | CLI (`oa`) | `CLI11` | `v2.7.2` (`cbd58a3`) | `BSD-3-Clause` | C++ header-only, CPM |
| **P0** | File SHA-256 (`INV-08`) | `libsodium` | system package (`1.0.18` on Ubuntu 24.04) | `ISC` | C ABI, system (`pkg-config`) |
| **P0** | Unit tests & benchmarks | `Catch2` | `v3.16.1` (`0809213`) | `BSL-1.0` | C++ source, CPM |
| **P0** | Default release FFT | `KFR` | pinned commit (`ADR-0009`) | `GPL-2.0-or-later` | C++ source, CPM |
| **P0** | Independent FFT check | `FFTW3` | system (`3.3.x`) | `GPL-2.0-or-later` | C ABI, system (tests only) |
| **P1** | Linear algebra (Ceres dep) | `Eigen` | `3.4.0` | `MPL-2.0` | C++ header-only, CPM |
| **P1** | Nonlinear least squares | `Ceres Solver` | `2.2.0` (`8533139`) | `BSD-3-Clause AND Apache-2.0` | C++ source, CPM |
| **P1** | Convex cone solver | `SCS` | `3.4.0` (`14a55d0`) | `MIT`; vendored AMD `BSD-3-Clause`, QDLDL `Apache-2.0` | C source, CPM |
| **P1** | Impulse response WAV I/O | `dr_wav` | `48837c8` (`mackron/dr_libs`) | `MIT-0 OR Unlicense` | C single-header, CPM |

Notes on specific choices:

* **REW / FRD / ZMA text parsing:** no external library. To be implemented in `adapters/response_files` with `std::from_chars` (available for `double` on `libc++` 20): locale-independent, zero-allocation and fuzzed with `libFuzzer`.
* **Test framework alternative:** `Catch2 v3` is preferred over `GoogleTest` (`BSD-3-Clause`) for floating-point matchers (`WithinRel`, `WithinAbs`, `WithinULP`) against `sim/golden/` oracles and `GENERATE()` sweeps. `GoogleTest` remains acceptable if death tests become necessary; if used, it must be built from source with `libc++`, never linked from the system.
* **SHA-256 alternative:** if a zero-system-dependency build is preferred over `libsodium`, a single-header `MIT` implementation (`PicoSHA2`) or a self-contained RFC 6234 module in `adapters/` verified against NIST CAVP vectors may replace it.
* **Ceres + Eigen pin:** `Eigen 5.0.x` support exists only on Ceres `main` (unreleased) and introduces an `Abseil` dependency. Pinning `Eigen 3.4.0` with `Ceres 2.2.0` avoids `Abseil` entirely. `Eigen 3.4.1` exists and was not tested; try it in the P1 pull request. Define `EIGEN_MPL2_ONLY` to keep licensing strictly within `MPL-2.0`.
* **Official Ceres sources:** use `https://github.com/ceres-solver/ceres-solver` and `https://ceres-solver.github.io/ceres-solver/`. Do not reference `ceres-solver.org` (the domain no longer serves the project).
* **Explicit exclusions:** `Boost` and `Abseil` are not adopted.

### 2. Packaging strategy (`FetchContent` / `CPM.cmake`)

1. All C++ third-party dependencies are managed in a single `cmake/Dependencies.cmake` module using `CPM.cmake` `v0.43.2` (`01678cf`, `MIT`), a thin wrapper over CMake `FetchContent`.
2. Every dependency is pinned to an immutable release tag or full commit SHA **with a verified archive `SHA-256` hash** (`URL_HASH`), and its full `LICENSE` text is checked and recorded in `LICENSING.md` before merge (Gate G5).
3. All C++ dependencies compile inside the project's CMake graph so they inherit `-stdlib=libc++` automatically.
4. Third-party targets **never** link `oa_options` (no project `-Werror` on vendor code) and expose their include directories as `SYSTEM` to prevent warning leakage into project targets. Sanitizer flags are the exception: they are on `oa_options` today, and the pull request that adds the first compiled dependency must apply them globally when `OA_SANITIZE` is set (like `-stdlib=libc++`), so that vendor code is instrumented too.
5. CI and local builds share a source cache via `CPM_SOURCE_CACHE`. No external package manager (`vcpkg`, `Conan`) is introduced during P0–P1; `vcpkg` with a custom `libc++` triplet is reconsidered only if binary dependency build times become a bottleneck in P2.

### 3. Required CMake flags under Clang 20 + `libc++`

* **C compiler:** `KFR`, `Eigen` and `Ceres` enable C in their own `project()` calls, so the first pull request that adds a compiled dependency (P0, `KFR`) adds `C` to `project()`, sets `CMAKE_C_COMPILER=clang-20` in the presets and rejects a non-Clang C compiler in `CMakeLists.txt`. With only the C++ compiler set, CMake picks GCC for C.
* **`KFR` (mitigating risk `R-17`):** in `asan` and `tsan` presets, build with `-DKFR_ENABLE_MULTIARCH=OFF` and a single ISA (e.g., `-DKFR_ARCH=avx2`); full multi-arch `KFR` stays in `release` and scheduled jobs. Add `-fno-sanitize=pointer-overflow` to the `kfr_dft` target only: at commit `0264374`, `UBSan` reports an offset applied to a null pointer at `src/dft/fft-impl.hpp:1140`. No second FFT backend is needed for sanitizer jobs.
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
  # Eigen also defines an "uninstall" target; without this, configure fails.
  set(PROVIDE_UNINSTALL_TARGET OFF CACHE BOOL "" FORCE)
  # The default (2) prints miniglog debug output during a solve.
  set(MINIGLOG_MAX_LOG_LEVEL 0 CACHE STRING "" FORCE)
  ```
  `Eigen` is declared first, as `Eigen3`, with `OVERRIDE_FIND_PACKAGE`, so that `find_package(Eigen3)` inside `Ceres` resolves to it. This was tested with plain `FetchContent`; the same through `CPM.cmake` is still to be verified.
* **`toml++`:** compile with `TOML_EXCEPTIONS=0` if the adapter boundary adopts `std::expected` without exceptions.
* **`SCS`:** build as C with `USE_LAPACK=OFF`. `ADR-0010` needs only second-order cones, and the default (`ON`) requires BLAS/LAPACK and failed to link without them. The cost: `OFF` also disables Anderson acceleration (plain ADMM) and semidefinite cones. If iteration count or accuracy is not enough, turn LAPACK back on with system BLAS/LAPACK (C ABI) before moving to Clarabel.
* **`Qt 6` (P2):** unchanged here; it follows `ADR-0002` and `ADR-0008` (built from source with `libc++`).

## Consequences

* **Not yet wired in:** on 2027-01-02, outside this repository, `jsoncons`, `toml++`, `CLI11`, `Catch2`, `Eigen 3.4.0` with `Ceres 2.2.0` (Clang 20, `libc++`) and `SCS 3.4.0` (C, no LAPACK) built; `dr_wav` was not compiled. `KFR` and `Ceres` also ran a small case under ASan+UBSan and under TSan. Each dependency must pass `asan`, `tsan` and `release` presets in its introducing pull request.
* **`jsoncons` regex parity check (P0 gate):** `spec/*.schema.json` uses negative lookaheads (`(?!\n)`) in `pattern` fields. `jsoncons` relies on `std::regex` (ECMAScript grammar under `libc++`). The first P0 test suite must run the spec examples and the cases from `spec/check.py` through the C++ validator. Only 10 of the 21 cases in `REJECT` are rejected by JSON Schema alone; the other 11 and the 8 `REJECT_RECIPE` cases depend on `semantic_errors()` and `recipe_errors()`, which must be ported to C++ and pass the same cases. A trial on 35 instances (spec examples, the 21 mutations and ids with a trailing newline) agreed with Python's `jsonschema` on all of them.
* **C language enablement:** once `C` is in `project()` (section 3), scope `-stdlib=libc++` to `$<$<COMPILE_LANGUAGE:CXX>:-stdlib=libc++>`.
* **License compliance:** every adopted license (`BSL-1.0`, `MIT`, `MIT-0`, `ISC`, `BSD-3-Clause`, `Apache-2.0`, `MPL-2.0`, `GPL-2.0-or-later`) is compatible with `GPL-3.0-or-later` (`ADR-0003`). Full `LICENSE` files for newly added dependencies must be inspected and recorded with exact commit hashes in `LICENSING.md` in the PR that introduces each dependency.
