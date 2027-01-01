# Prediction engines

The regime boundary is estimated by the Schroeder frequency, `f_s ≈ 2000 √(T60 / V)` (SI units; Kuttruff 2009, eqn 3.32). Below it the room behaves as separate modes; above it statistical and ray methods apply.

| Engine | Model | Needs | Valid | Oracle |
| :--- | :--- | :--- | :--- | :--- |
| `modal_rect` | `f = (c/2) √((nx/Lx)² + (ny/Ly)² + (nz/Lz)²)` | rectangular room, temperature (no materials) | mode frequencies of near-rigid boxes | the formula at high precision |
| `isimpa_spps`, `isimpa_tc` | particle tracing, classical theory | mesh, band absorption and scattering | above `f_s` | analytic reverberation cases, GUI parity |
| `fdtd` | wave equation | mesh, surface impedance | low frequencies, limited by grid and compute | rectangular modes |
| `pa_coherent` | `p(f) = Σ H_i(f, θ_i, φ_i) (d0/r_i) e^(-jk (r_i - d0))`, `H_i` measured at distance `d0` | complex directivity, position and aim of each source | free field or first reflections | two-source interference |
| `enclosure_ts` | lumped Thiele-Small, sealed and vented | driver and box | small signal, low frequencies | closed-form sealed box |

Reverberation time, with `K = 24 ln(10) / c` and `m` the air attenuation coefficient: Sabine `T = K V / (A + 4mV)`; Eyring `T = K V / (-S ln(1 - ā) + 4mV)`. `K` is 0.161 s/m at 343 m/s and follows the room temperature. Mode frequencies and reverberation formulas follow Kuttruff (2009), eqns 3.15, 3.17, 5.24 and 5.25. I-Simpa's classical code uses a fixed 0.163, so parity comparisons must allow for the constant.

The enclosure engine checks cone excursion against `Xmax`. Large-signal nonlinearity is out of scope.
