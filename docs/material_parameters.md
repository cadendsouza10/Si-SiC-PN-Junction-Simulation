# Semiconductor Material Parameters

## Overview

This document records the physical material parameters
used in the computational modeling of silicon and
4H-silicon carbide PN junction power diodes.

## Reference Conditions

- Reference temperature: 300 K
- Silicon carbide polytype: 4H-SiC
- SiC transport direction: Parallel to c-axis
- Initial model: One-dimensional abrupt PN junction

## Material Properties

| Parameter | Symbol | Si | 4H-SiC | Units | Source |
|---|---|---:|---:|---|---|
| Bandgap | Eg | 1.12 | 3.26 | eV | [1] |
| Relative permittivity | eps_r | 11.9 | 9.8 | Dimensionless | [1] |
| Electron mobility | mu_n | 1350 | 1200 | cm^2/(V*s) | [1] |
| Hole mobility | mu_p | 450 | 120 | cm^2/(V*s) | [1] |
| Critical electric field | E_crit | 3.0e5 | 2.8e6 | V/cm | [1] |
| Thermal conductivity | kappa | 1.3-1.5 | 3.3-4.9 | W/(cm*K) | [1] |
| Electron saturation velocity | v_sat | 1.0e7 | 2.2e7 | cm/s | [1] |

## Model Assumptions

- Initial material properties are evaluated at room temperature.
- Electron mobilities represent high-purity materials.
- Critical electric fields correspond to a doping
  concentration of 1e16 cm^-3.
- Temperature-dependent material models will be
  introduced in later development phases.
- Doping-dependent mobility and breakdown models
  will be considered in later phases.

## Additional Parameters to Research

- [ ] Conduction band effective density of states
- [ ] Valence band effective density of states
- [ ] Intrinsic carrier concentration
- [ ] Electron and hole effective masses
- [ ] Carrier recombination lifetimes
- [ ] Impact ionization coefficients
- [ ] Dopant ionization energies
- [ ] Temperature-dependent bandgap coefficients

## References

[1] See [Scientific References](references.md).
