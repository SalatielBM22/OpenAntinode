# Contributing

## Five engineering gates

| Gate | Requirement |
| :--- | :--- |
| **G1 Contract first** | Schema, example and `spec/check.py` rule exist before the code that uses them |
| **G2 Independent oracle** | Reference values come from `sim/` (Julia with at least 129-bit precision, second implementation in MATLAB), written from the equations, never translated from the C++ |
| **G3 Sanitizers** | ASan+UBSan on every test; TSan for threaded code; libFuzzer for every file parser; warnings are errors |
| **G4 Physical validity** | Units in names, valid frequency range stated, no silent data repair, uncertainty reported |
| **G5 Provenance and license** | SPDX identifier, license compatibility checked, citations carry their real access level |

## Files and structure

- Target 150–400 lines per file; review a split above 600.
- No `utils` or `common` catch-all files.
- `core/` includes nothing from the OS, the UI or third-party libraries.

## Golden vectors

Committed with the generator script, tool version and SHA-256. Pull requests compare C++ against the committed files, so they do not need MATLAB. Regeneration is a separate job.

## Git

Semantic branches (`feat/`, `fix/`, `refactor/`, `docs/`). Conventional commits.
