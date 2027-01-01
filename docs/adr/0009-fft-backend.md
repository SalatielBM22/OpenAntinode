# ADR-0009: FFT behind one port; KFR by default, built with Clang, FFTW as the check

* **Status:** Proposed
* **Date:** 2027-01-01

## Context

The owner asked for speed, and whether the C library of FFTL.jl (`libfftl`) is better than KFR.

Measured on one cloud VM (2 vCPU Xeon 2.80 GHz with AVX-512, one thread, median of 5 interleaved rounds). Forward real-to-complex, out of place; the 3-D case is complex-to-complex.

| Transform | FFTW | libfftl | KFR AVX2, Clang | KFR AVX-512, Clang | KFR AVX2, GCC | KFR AVX-512, GCC |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| f64, 4096 | 8.2 µs | 10.7 µs | 7.7 µs | 6.6 µs | 9.6 µs | 7.1 µs |
| f64, 65536 | 256 µs | 298 µs | 198 µs | 173 µs | 227 µs | 183 µs |
| f64, 48000 | 158 µs | 174 µs | 279 µs | 280 µs | 406 µs | 266 µs |
| f32, 1024 | 1.38 µs | 1.58 µs | 0.87 µs | 0.67 µs | 1.39 µs | 1.92 µs |
| f32, 4096 | 6.6 µs | 6.3 µs | 3.7 µs | 3.0 µs | 4.4 µs | 5.1 µs |
| f32, 65536 | 147 µs | 155 µs | 99 µs | 77 µs | 108 µs | 101 µs |
| f32, 48000 | 100 µs | 95 µs | 184 µs | 192 µs | 212 µs | 270 µs |
| f64, 64³ complex | 2.70 ms | 2.91 ms | 2.94 ms | 2.90 ms | 4.09 ms | 3.32 ms |

The builds are not equal, so read the columns with this:

| Library | Build |
| :--- | :--- |
| FFTW 3.3.11 | conda-forge binary; SSE2 and AVX kernels only |
| libfftl | FFTL.jl 0.3.6 (`591dc37`), Julia 1.13.6, CPU target `haswell` (no AVX-512) |
| KFR `0264374` | `-O3`, one instruction set per build; Clang 18.1.3 or GCC 13.3 |

With Clang-built KFR AVX2, for real transforms of 1024 to 262144 points (powers of two):

* 1.35 to 1.9 times faster than libfftl, and 1.06 to 1.85 times faster than this FFTW build.
* At 48000 points libfftl is 1.6 to 2.0 times faster than KFR.

With GCC-built KFR the lead shrinks or disappears: AVX2 was slower than FFTW for f64 up to 16384 points, and the AVX-512 build took up to 2.9 times as long as the Clang one. KFR's README at that commit rates GCC on Linux as full performance; this machine disagrees.

A GCC 13.3 program linked against the Clang-built `libkfr_dft.a` ran within 5 % of the all-Clang build and gave matching output checksums.

## Decision

1. `core/` sees only a `Spectrum` port.
2. KFR is the default adapter; sizes are padded to powers of two. **`libkfr_dft` is built with Clang**, also when the rest of the project uses GCC.
3. FFTW (GPL-2.0-or-later) is the independent check in tests.
4. `libfftl` is not a default dependency. It offers the FFTW3 C interface, so it can replace the FFTW adapter, in test builds without sanitizers only.

## Consequences

* The build needs Clang installed even for a GCC build. Mixing the two was tried only with the calls in the benchmark.
* `libfftl` embeds a Julia runtime. It did not run under AddressSanitizer or ThreadSanitizer (GCC 13.3), which conflicts with ADR-0002. Start-up plus one transform took 38 ms against 5 ms for FFTW. It needed Julia 1.13.6 to build; 1.12.7 failed the trim verifier.
* KFR was **not** run under sanitizers: its ASan build exceeded a 560 s limit. That is the first CI job (risk R-17).
* GCC needs a lot of memory for KFR's AVX-512 kernels: on this 7.8 GB machine the default settings were killed (largest compiler process 6.1 GB). With `--param ggc-min-expand=5 --param ggc-min-heapsize=32768` it built in 13 minutes, peaking at 5.3 GB; GCC documents that these two parameters do not change the generated code.
* The numbers are from one virtual machine. Repeat them on the target before relying on them.
