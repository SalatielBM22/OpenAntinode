# Architecture overview

## Data flow

```text
REW/FRD files ──> measurement.json ──┐
room editor / scanner ──> room.json ─┤
material library ──> material.json ──┼──> solver-request.json ──> solver process ──> solver-result.json
loudspeaker.json ────────────────────┘                                                     │
                                                                                           v
measurement.json + correction.json ──> PhaseCraft bridge ──> recipe.toml ──> PhaseCraft ──> manifest
                                                                                           │
                                   mask check + predicted response <───────────────────────┘
                                                 │
                                                 v
                                          measure again
```

P0 needs only the lower half: no room model and no solver.

## Layers

| Layer | Directory | May depend on | Must not depend on |
| :---: | :--- | :--- | :--- |
| 1 | `spec/` | nothing | code |
| 2 | `core/` | `spec/`, C++ standard library | OS, UI, third-party libraries, processes |
| 3 | `adapters/` | `core/`, libraries | `apps/` |
| 4 | `solvers/`, `apps/`, `targets/` | `core/`, `adapters/` | each other, except through the process protocol |
| 5 | `sim/`, `hardware/` | `spec/` | the C++ sources (oracles stay independent) |

## Modules of `core/` (planned)

`units`, `geometry`, `materials`, `response` (complex transfer functions), `modes`, `reverberation`, `enclosure`, `correction`, `calibration` (fits model parameters to measurements).
