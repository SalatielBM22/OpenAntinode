# Materials

## Two different physics

| Question | Data | Where it comes from |
| :--- | :--- | :--- |
| How does an enclosure panel vibrate? | density, Young's modulus, Poisson ratio, loss factor | materials science texts and datasheets |
| How does a room surface reflect sound? | absorption and scattering per band, or impedance | acoustics literature, measurement, fitting |

The references suggested by a materials engineer colleague (Callister; Chiaverini; Reed-Hill) are materials science and metallurgy texts and serve the first row. For the second, start with Cox & D'Antonio (absorbers and diffusers) and Allard & Atalla (porous media modelling). See the [bibliography](../references/bibliography.md) for what was actually checked.

## Three tiers for room surfaces

1. **Band table.** Absorption and scattering per octave or third octave. Enough for energetic solvers.
2. **Physical model.** Delany–Bazley or Miki (empirical, driven mainly by airflow resistivity) or Johnson–Champoux–Allard (porosity, resistivity, tortuosity, viscous and thermal lengths), combined in layers by transfer matrices. Model inputs after Jaouen et al. (2025). Gives the complex impedance that wave solvers need.
3. **In-situ fit.** Adjust the values against measurements of the room itself.

## Impedance and absorption

At normal incidence, with `Z` normalized by the impedance of air: `α = 1 - |(Z - 1) / (Z + 1)|²` (Kuttruff 2009, eqns 2.1 and 2.7). The squared magnitude discards the phase of the reflection, so `α` does not determine `Z`. Random-incidence and normal-incidence values are not interchangeable.

## In-situ fit

With Sabine or Eyring, reverberation time is one value for the whole room. One room in one state gives **one equation per band**, however many positions are measured. Fitting three or four surface groups is therefore underdetermined.

What can be done:

* Fit one scale per band on top of the band table, and call it an effective value.
* Cover part of one surface group with a known absorber and measure again: each such state adds an equation for that group. A free-standing absorber adds none.
* Fit the impulse responses themselves with a differentiable renderer ([ADR-0011](../adr/0011-differentiable-fitting.md)). Whether that identifies each surface has to be tested.

The diffuse-field assumption holds only above the Schroeder frequency; in small rooms the low bands cannot be fitted this way.

## Data sources

| Source | Content | Restriction |
| :--- | :--- | :--- |
| PTB absorption database | more than 2000 data sets, unmaintained; its page returned HTTP 404 on 2027-01-01 | "use as you like", no formal license: import from a local copy, do not vendor |
| pyroomacoustics database | seven octave bands | its documentation does not cite the origin of the absorption values |
| Manufacturer datasheets | product specific | check mounting condition and test method |
