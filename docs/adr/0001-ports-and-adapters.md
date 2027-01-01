# ADR-0001: Five-layer ports and adapters

* **Status:** Proposed
* **Date:** 2027-01-01

## Context

The project joins several engines, file formats and external codes. Coupling them to one GUI or one solver would force rewrites and revalidation.

## Decision

Five layers (`spec/`, `core/`, `adapters/`, `solvers|apps|targets/`, `sim|hardware/`) with dependencies pointing inward, as in TesseraSyn and OpenStrata.

A port is created only at a boundary that already has more than one implementation or a process boundary: FFT, measurement readers, solver runner, recipe writer.

## Consequences

`core/` builds and tests with the standard library only. Replacing KFR, I-Simpa or the UI does not touch it.
