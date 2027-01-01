# Planned CI gates

1. `ctest` on the `asan`, `tsan` and `release` presets (Clang 20, libc++).
2. `spec/check.py` with a pinned PhaseCraft checkout.
3. REUSE lint.
4. File length budget.
5. Citation pointer check against `docs/references/bibliography.md`.
6. Scheduled: regenerate golden vectors (Julia, MATLAB) and compare.

No workflow files exist yet.
