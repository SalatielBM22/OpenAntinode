# ADR-0002: C++23 core, sanitizers and independent oracles

* **Status:** Accepted (owner decision)
* **Date:** 2027-01-01

## Context

The libraries to reuse (I-Simpa, KFR, Highway, PFFDTD) are C or C++. The earlier Rust design (SM FieldLab) would require bindings or rewrites.

## Decision

* C++23, CMake presets, warnings as errors.
* **Clang/LLVM with libc++ only** (owner decision). CMake stops on any other compiler. One toolchain for reading assembly and checking SIMD (`llvm-objdump`, `llvm-mca`, `-Rpass` remarks) once Google Highway comes in.
* ASan+UBSan and TSan builds (`OA_SANITIZE`), libFuzzer on every parser. Memory safety is enforced by tooling, not by the language.
* Oracles in Julia (at least 129-bit precision) and MATLAB, each written from the equations.

## Consequences

* Tested with Clang 20.1.2 and libc++ on Ubuntu 24.04: `<expected>`, `<mdspan>`, `<print>`, `<flat_map>`, ASan with UBSan, TSan. Clang 18.1.3 with libstdc++ could not compile `<expected>`.
* C++ libraries linked into our binaries (KFR, Highway, Qt, Ceres Solver) must be built with libc++. Distribution Qt 6 packages use libstdc++ and fail to link where `std` types cross the API. C interfaces such as FFTW are unaffected, and solvers run as separate processes (ADR-0004).
* Ubuntu's libFuzzer runtime needs libstdc++ linked next to libc++.
* MATLAB on GitHub-hosted runners is licensed automatically only for public repositories and not for code generation products. Committed golden vectors keep pull requests independent of it.
