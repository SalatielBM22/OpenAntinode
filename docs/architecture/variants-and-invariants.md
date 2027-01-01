# Variants and invariants

## Invariants

| ID | Rule |
| :--- | :--- |
| INV-01 | Coefficients come only from PhaseCraft |
| INV-02 | A constraint is never dropped silently; violations reject the result |
| INV-03 | Coherent summation requires complex responses with a common timing reference |
| INV-04 | Absorption coefficient is not surface impedance |
| INV-05 | Every prediction states its valid frequency range |
| INV-06 | No silent data repair: resampling, clamping, gap filling and unit conversion are explicit and recorded |
| INV-07 | Units are part of the name (`_hz`, `_m`, `_db`, `_pa_s_m2`) |
| INV-08 | Data files read through a contract are referenced with their SHA-256 (exception in `0.1.0`: a CSV `target`) |
| INV-09 | Below the Schroeder frequency, boost is limited by an explicit value |
| INV-10 | Any future audio callback does not allocate, lock or touch the file system |
| INV-11 | A simulated response is never written as a measured one |
| INV-12 | A derivative is used only after it matches finite differences of an independent implementation |
| INV-13 | A fit reports its starting points and its error on data it did not use |

## Variants

| Axis | Now | Later |
| :--- | :--- | :--- |
| Platform | Linux | Windows |
| FFT backend | KFR | HwyFFTL, `libfftl` |
| Room capture | manual | ESP32 scanner, phone LiDAR, photo AI |
| Interface | command line | Qt 6 |
| Low-frequency engine | rectangular modes | wave-based solver |
