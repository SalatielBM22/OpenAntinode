#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""How close must an initial delay be for gradient descent to find the alignment?

Idealised case: two equal sources, cost(d) = -mean_f cos(2 pi f d), d = delay error. Descent
reaches d = 0 only from where the cost rises monotonically from zero: report that half-width.
"""
import numpy as np


def basin_s(f_lo, f_hi, spacing):
    grid = {"linear": np.linspace, "log": np.geomspace}[spacing]
    f = grid(f_lo, f_hi, 4000)
    previous, last = -1.0, 0.0
    for d in np.linspace(0.0, 2.0 / f_hi + 1.0 / f_lo, 200001)[1:]:
        cost = -np.mean(np.cos(2 * np.pi * f * d))
        if cost < previous:
            return last
        previous, last = cost, d
    raise RuntimeError("no local maximum in the search range")


if __name__ == "__main__":
    results = {}
    for lo, hi in ((30, 80), (30, 120), (100, 1000), (20, 20000)):
        for spacing in ("linear", "log"):
            b = results[lo, hi, spacing] = basin_s(lo, hi, spacing)
            print(f"{lo:>4}-{hi:<6} Hz {spacing:<6} +/-{b * 1e3:7.3f} ms = +/-{b * 343 * 100:6.1f} cm")
    assert abs(results[30, 120, "linear"] - 5.838e-3) < 5e-6
    assert abs(results[20, 20000, "linear"] - 36e-6) < 1e-6
