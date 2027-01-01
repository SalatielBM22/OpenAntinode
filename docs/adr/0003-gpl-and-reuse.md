# ADR-0003: GPL-3.0-or-later and reuse

* **Status:** Accepted (GPL: owner decision; version: proposed)
* **Date:** 2027-01-01

## Context

The owner wants an open engineering tool and accepts strong copyleft so that mature code can be reused.

## Decision

GPL-3.0-or-later. Version 3 rather than 2 because I-Simpa is published under GPL version 3 and TetGen under AGPL-3.0-or-later. `GPL-2.0-only` dependencies are rejected. `spec/` and `docs/` stay Apache-2.0.

## Consequences

KFR, FFTW, I-Simpa and Qt's GPL-only modules become available. The GPL code of this project cannot be copied into PhaseCraft.jl (MPL-2.0) without relicensing by its authors.
