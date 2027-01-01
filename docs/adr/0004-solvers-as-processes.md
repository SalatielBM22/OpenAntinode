# ADR-0004: Solvers are separate processes; I-Simpa is used unmodified

* **Status:** Proposed
* **Date:** 2027-01-01

## Context

I-Simpa is a graphical pre/post-processor around calculation codes. At commit `929a5c8`, `spps` (particle tracing) and `classicalTheory` are command line programs that take the path of an XML configuration file, which points to a binary mesh and a tetrahedral mesh. TetGen builds as its own executable.

## Decision

* Pin I-Simpa as a submodule and build its `spps`, `classicalTheory` and `tetgen` targets with their own flags (their CMake uses C++11).
* The bridge in `adapters/` turns a solver request into the XML and mesh files, runs the programs and converts the outputs.
* Every engine, ours or not, follows the [process protocol](../architecture/contracts-and-interfaces.md).

## Consequences

The numerical codes are not rewritten. The new code to verify is the bridge: **parity test** — the same case set up in the I-Simpa GUI and through the bridge must agree. `spps` returns exit status 0 even when loading fails, so the bridge validates the output files, never the exit status. `random_seed = 0` is unseeded; any other value seeds the generator and disables multithreading.
