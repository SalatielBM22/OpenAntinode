#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Minimum-phase test of FIR taps by the argument principle (no root finding, no Schur-Cohn).

H(w) = sum h[n] exp(-jwn), h[0] != 0, has all zeros inside the unit circle exactly when its net
phase change over one turn is zero. Between two grid points H stays in discs that exclude the
origin if |H_k| > |H'_k| dw/2 + M2 dw^2/8, with M2 = sum n^2 |h[n]| >= max|H''|. Then the sampled
phase steps are exact (up to FFT rounding). Otherwise the grid is refined; if that fails the
answer is None, and the caller must reject.
"""
import numpy as np


def zeros_outside(h, n_fft=1 << 20, max_fft=1 << 23):
    h = np.asarray(h, dtype=float)
    if h.ndim != 1 or not h.size or not np.all(np.isfinite(h)) or not np.any(h):
        raise ValueError("h must be a finite, non-zero, one-dimensional array")
    n = np.arange(h.size)
    m2 = np.sum(n**2 * np.abs(h))
    slack = 1e-12 * np.sum(np.abs(h))
    while n_fft <= max_fft:
        if n_fft >= h.size:
            dw = 2 * np.pi / n_fft
            value = np.fft.fft(h, n_fft)
            slope = np.abs(np.fft.fft(n * h, n_fft))
            if np.all(np.abs(value) > slope * dw / 2 + m2 * dw**2 / 8 + slack):
                turns = np.sum(np.angle(np.roll(value, -1) / value)) / (2 * np.pi)
                return int(round(-turns))
        n_fft *= 2
    return None


if __name__ == "__main__":
    # h[n] = a^n, n < N, has its N-1 zeros on the circle of radius a: exact ground truth.
    taps = 8191
    geometric = lambda a: a ** np.arange(taps)
    assert zeros_outside(geometric(0.999)) == 0
    assert zeros_outside(geometric(1.001)) == taps - 1
    assert zeros_outside(geometric(1 - 1e-7)) is None
    assert zeros_outside([1.0, -0.5]) == 0
    assert zeros_outside([1.0, -2.0]) == 1
    assert zeros_outside([0.0, 1.0]) == 1  # a pure delay is not minimum phase
    one_bad_zero = np.convolve(geometric(0.999), [1.0, -1.01])
    assert zeros_outside(one_bad_zero) == 1
    # a zero pair 1e-7 outside, half way between grid points: a plain unwrap test can accept it.
    theta = 2 * np.pi * (4581 + 0.5) / 65536
    near = np.convolve(0.999 ** np.arange(4097), [1.0, -2 * (1 + 1e-7) * np.cos(theta), (1 + 1e-7) ** 2])
    assert zeros_outside(near) is None
    print("minphase_winding: 8 cases passed")
