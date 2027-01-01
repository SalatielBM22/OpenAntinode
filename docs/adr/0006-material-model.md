# ADR-0006: Material data in three tiers, with provenance

* **Status:** Proposed
* **Date:** 2027-01-01

## Decision

A material carries any of: per-band absorption and scattering (energetic solvers), a porous model or surface impedance (wave solvers), mechanical constants (enclosure panels). Every entry states source, method and license. A fourth activity, in-situ fitting, adjusts an effective absorption against the measured room; reverberation time alone cannot separate surfaces. Details: [materials](../acoustics/materials.md).

## Consequences

An absorption coefficient is never silently converted to an impedance: the phase is not recoverable from it. A wave solver asked to run with band data only must stop or use an explicit, recorded assumption.
