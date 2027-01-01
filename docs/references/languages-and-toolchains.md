# Languages and toolchains

| Use | Tool | Note |
| :--- | :--- | :--- |
| Core, adapters, solvers | C++23, CMake 3.28+, Clang 20 with libc++ | tested with 20.1.2; GCC is not supported (ADR-0002) |
| Memory and UB checks | ASan, UBSan, TSan presets | MSan needs instrumented dependencies: optional |
| Parser fuzzing | libFuzzer | with libc++, a fuzz target also links `-Wl,--no-as-needed,-lstdc++` (Ubuntu's runtime) |
| Oracles | Julia `BigFloat`, MATLAB | independent implementations |
| Contract checks | Python 3.11+, `jsonschema` | `spec/check.py` |
| Scanner firmware | ESP-IDF | C or C++ |
| Interface (P2) | Qt 6 | ADR-0008 |
