# Languages and toolchains

| Use | Tool | Note |
| :--- | :--- | :--- |
| Core, adapters, solvers | C++23, CMake 3.28+ | GCC 13.3 compiles `<expected>`; Clang 18.1.3 with libstdc++ does not |
| Memory and UB checks | ASan, UBSan, TSan presets | MSan needs instrumented dependencies: optional |
| Parser fuzzing | libFuzzer | needs Clang |
| Oracles | Julia `BigFloat`, MATLAB | independent implementations |
| Contract checks | Python 3.11+, `jsonschema` | `spec/check.py` |
| Scanner firmware | ESP-IDF | C or C++ |
| Interface (P2) | Qt 6 | ADR-0008 |
