# ADR-0002: C++23 core, sanitizers and independent oracles

* **Status:** Accepted (owner decision)
* **Date:** 2027-01-01

## Context

The libraries to reuse (I-Simpa, KFR, Highway, PFFDTD) are C or C++. The earlier Rust design (SM FieldLab) would require bindings or rewrites.

## Decision

* C++23, CMake presets, warnings as errors.
* ASan+UBSan and TSan builds (`OA_SANITIZE`), libFuzzer on every parser. Memory safety is enforced by tooling, not by the language.
* Oracles in Julia (at least 129-bit precision) and MATLAB, each written from the equations.

## Consequences

* `std::expected`: tested with GCC 13.3 only. Clang 18.1.3 with libstdc++ fails to compile it; fuzzing builds need a newer Clang or libc++.
* MATLAB on GitHub-hosted runners is licensed automatically only for public repositories and not for code generation products. Committed golden vectors keep pull requests independent of it.
