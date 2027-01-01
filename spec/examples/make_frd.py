#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Write two SYNTHETIC minimum-phase responses (one resonance each) as FRD files."""
import cmath
import math
from pathlib import Path


def resonance(f, f0, q, gain):
    s = 1j * f / f0
    return 1 + (gain - 1) * (s / q) / (1 + s / q + s * s)


for name, f0, q, gain in (("pos1", 45.0, 8.0, 2.5), ("pos2", 72.0, 6.0, 2.0)):
    lines = []
    for i in range(241):
        f = 20.0 * 1000.0 ** (i / 240)
        h = resonance(f, f0, q, gain)
        lines.append(f"{f:.4f} {20 * math.log10(abs(h)):.4f} {math.degrees(cmath.phase(h)):.4f}")
    Path(__file__).with_name(f"{name}.frd").write_text("\n".join(lines) + "\n", encoding="ascii")
