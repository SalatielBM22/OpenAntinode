# ADR-0010: Optimisation — convex where the problem is convex

* **Status:** Proposed
* **Date:** 2027-01-01

## Decision

Two ports in `core/`, chosen by the mathematics of the problem.

| Class | Examples | Solver |
| :--- | :--- | :--- |
| Convex (least squares, second-order cone) | complex weights of subwoofers or array elements per frequency, toward a complex pressure target with a magnitude limit; bounded absorption fit on `1/T` (Sabine) over several room states | SCS |
| Nonlinear least squares | box volume and port tuning, porous-model parameters, delays after a coarse search | Ceres Solver |

* A lower bound on a magnitude is not convex in the weights. FIR synthesis, where this matters, stays in PhaseCraft.
* The oracle uses a different solver (Clarabel.jl) and checks the KKT conditions and the duality gap.
* SCS is a first-order method (ADMM). If its accuracy is not enough, Clarabel.cpp is the alternative; it brings a Rust toolchain.
* OSQP and HiGHS are not needed yet.

## Consequences

A nonlinear fit reports its starting points and the spread of the results. A convex solve reports its residuals.
