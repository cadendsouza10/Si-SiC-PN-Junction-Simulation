## Analytical Breakdown Voltage Comparison

### Conditions

- Temperature: 300 K
- Donor concentration: 1e16 cm^-3
- One-sided abrupt PN junction
- Built-in potential neglected
- Constant critical electric field approximation

### Results

| Material | Estimated Breakdown Voltage |
|---|---:|
| Silicon | 29.60 V |
| 4H-SiC | 2123.19 V |

### Key Finding

Under identical doping conditions, the simplified
analytical model predicts that 4H-SiC supports
approximately 71.74 times the reverse breakdown
voltage of silicon.

This advantage arises primarily from the quadratic
dependence of breakdown voltage on the critical
electric field.

### Limitations

The model neglects doping-dependent impact ionization,
temperature dependence, finite drift-region thickness,
edge termination, and device imperfections.

### Future Implementation

These analytical results will serve as initial
verification cases for the Python breakdown voltage
model developed in Phase 5.


## Phase 1.3 — Effective Density of States and Intrinsic Carrier Concentration

### Objective

Investigate the relationship between semiconductor bandgap,
effective density of states, temperature, and intrinsic
carrier concentration. Establish analytical reference
values for verification of the Python simulation.

### Material Parameters

| Parameter | Silicon | 4H-SiC |
|---|---:|---:|
| Bandgap (eV) | 1.12 | 3.26 |
| Nc at 300 K (cm^-3) | 2.8e19 | 1.8e19 |
| Nv at 300 K (cm^-3) | 1.04e19 | 2.1e19 |

### Governing Equations

Thermal voltage:

$$
V_T = \frac{k_BT}{q}
$$

Temperature-dependent effective density of states:

$$
N_C(T)=N_C(300)\left(\frac{T}{300}\right)^{3/2}
$$

$$
N_V(T)=N_V(300)\left(\frac{T}{300}\right)^{3/2}
$$

Intrinsic carrier concentration:

$$
n_i=\sqrt{N_CN_V}\exp\left(-\frac{E_g}{2k_BT}\right)
$$

### Analytical Results

| Parameter | Silicon | 4H-SiC |
|---|---:|---:|
| Thermal voltage at 300 K (V) | 0.02585 | 0.02585 |
| Thermal voltage at 600 K (V) | 0.05170 | 0.05170 |
| Intrinsic carrier concentration at 300 K (cm^-3) | 6.68e9 | 8.06e-9 |
| Intrinsic carrier concentration at 600 K (cm^-3) | 9.53e14 | 1.11e6 |

At 300 K, silicon has approximately 8.3e17 times the
intrinsic carrier concentration of 4H-SiC.

At 600 K, this ratio decreases to approximately 8.6e8.

### Engineering Observations

- Silicon and 4H-SiC have comparable effective densities
  of states but significantly different intrinsic carrier
  concentrations.
- The wider bandgap of 4H-SiC substantially reduces
  thermally generated electron-hole pairs.
- Intrinsic carrier concentration increases with temperature
  for both semiconductor materials.
- The lower intrinsic carrier concentration of SiC contributes
  to lower ideal reverse saturation current and improved
  high-temperature operating capabilities.
- Intrinsic carrier concentration will directly influence
  built-in potential, minority carrier concentrations,
  and diode current-voltage characteristics in later phases.

### Modeling Assumptions and Limitations

- Nondegenerate semiconductor statistics.
- Thermal equilibrium.
- Constant semiconductor bandgap.
- Constant density-of-states effective masses.
- Effective densities of states scale with T^(3/2).
- Preliminary material parameters remain subject to
  literature verification.
- Actual device leakage also depends on defects,
  recombination, and other physical mechanisms.

Temperature-dependent bandgap models will be incorporated
in Phase 6 to improve physical accuracy.

### Engineering Decisions

- Calculate intrinsic carrier concentration dynamically
  rather than hardcoding published values.
- Use 300 K as the reference temperature.
- Use cm-based units for semiconductor concentrations.
- Use electronvolts for bandgap energy and the corresponding
  Boltzmann constant in eV/K.
- Use the analytical results above as numerical verification
  cases for the Python implementation.

### References

- Reference [1]: Kimoto, Material Science and Device Physics
  in SiC Technology for High-Voltage Power Devices.
- Reference [2]: Kimoto and Cooper, Fundamentals of Silicon
  Carbide Technology.

### Next Steps

Proceed to Phase 1.4: Python Development Environment.

## Phase 1.4 — Python Development Environment

### Objective

Establish a reproducible and modular computational
environment for semiconductor device modeling.

### Development Environment

- Python
- Visual Studio Code
- Git and GitHub
- Isolated Python virtual environment

### Scientific Libraries

- NumPy: Numerical calculations and parameter sweeps.
- SciPy: Numerical integration and scientific solvers.
- Matplotlib: Scientific visualization.
- Pytest: Automated numerical verification.

### Engineering Decisions

- Separate semiconductor modeling code, documentation,
  reference data, figures, and numerical tests.
- Maintain project dependencies using requirements.txt.
- Exclude virtual environments and cache files from
  version control.
- Develop reusable and independently testable modules.

### Next Steps

Proceed to Phase 1.5: Universal Physical Constants.

## Phase 1.5 — Universal Physical Constants

### Objective

Establish a centralized physical constants module
for consistent semiconductor device calculations.

### Implementation

Created src/constants.py containing:

- Elementary charge
- Boltzmann constant in J/K and eV/K
- Vacuum permittivity in F/m and F/cm
- Planck's constant
- Reduced Planck's constant
- Electron rest mass
- Reference temperature
- Unit conversion factors

### Engineering Decisions

- Use centimeter-based units for semiconductor
  electrostatic and carrier transport calculations.
- Use electronvolts for semiconductor bandgap energies.
- Convert to SI units explicitly for quantum mechanical
  calculations.
- Derive related physical constants programmatically
  to maintain mathematical consistency.
- Centralize physical constants to prevent redundant
  definitions across simulation modules.

### Numerical Verification

Calculated thermal voltage at 300 K:

- Thermal voltage: 0.025852 V
- Thermal voltage: 25.8520 mV

The computational result agrees with the analytical
calculation performed in Phase 1.3.

### Next Steps

Proceed to Phase 1.6: Semiconductor Material Model.

## Phase 1.6 — Semiconductor Material Model

### Objective

Develop a reusable computational representation of
silicon and 4H-silicon carbide material properties.

### Implementation

Created src/materials.py containing a Semiconductor
dataclass with the following properties:

- Bandgap energy
- Relative and absolute permittivity
- Electron and hole mobility
- Carrier saturation velocity
- Critical electric field
- Thermal conductivity
- Conduction and valence band effective density of states
- Reference temperature

Created separate semiconductor objects for silicon
and 4H-SiC using the preliminary material parameters
established during Phases 1.2 and 1.3.

### Engineering Decisions

- Use Python dataclasses to organize material properties.
- Use immutable reference material objects to prevent
  accidental parameter modification.
- Calculate absolute permittivity dynamically from
  relative permittivity and vacuum permittivity.
- Maintain consistent centimeter-based semiconductor units.
- Separate material definitions from physical equations.
- Allow the same simulation functions to operate on
  different semiconductor materials.

### Numerical Verification

Absolute semiconductor permittivity:

| Material | Permittivity (F/cm) |
|---|---:|
| Silicon | 1.0536e-12 |
| 4H-SiC | 8.6771e-13 |

Both material objects were successfully initialized
and their properties were displayed through main.py.

### Modeling Limitations

- Material properties are preliminary reference values.
- Temperature-dependent properties are not yet implemented.
- Doping-dependent mobility is not yet implemented.
- Crystal orientation and material anisotropy are simplified.
- Critical electric field is treated as a constant.
- Thermal conductivity values are representative selections
  from the previously documented ranges.

### Next Steps

Proceed to Phase 1.7: Intrinsic Carrier Concentration
Implementation.

## Phase 1.8 — Initial Simulation Framework

### Objective

Develop a reusable simulation framework for automated
parameter sweeps and structured data export.

### Implementation

- Created src/simulation.py.
- Implemented NumPy-based temperature sweeps.
- Implemented multi-material simulation support.
- Organized simulation results using dictionaries.
- Implemented automatic CSV export.
- Updated main.py as the central simulation entry point.

### Numerical Verification

| Parameter | Result |
|---|---|
| Materials | Silicon and 4H-SiC |
| Temperature range | 300–900 K |
| Temperature increment | 1 K |
| Points per material | 601 |
| Total data points | 1202 |
| Dataset columns | 6 |
| Execution status | Successful |

### Engineering Decisions

The simulation framework was designed independently
of the underlying semiconductor physics equations.

Additional semiconductor materials can be introduced
without modifying the temperature sweep algorithm.

### Modeling Limitations

- Bandgap energy remains temperature-independent.
- High-temperature predictions are preliminary.
- Experimental validation has not yet been performed.

### Generated Output

data/temperature_sweep.csv

### Next Steps

Phase 1.9 — Scientific Visualization.


### Visual Verification

All four generated figures were visually inspected.

- Intrinsic carrier concentration exhibits the expected
  temperature dependence.
- Silicon maintains a significantly higher intrinsic
  carrier concentration than 4H-SiC.
- Effective conduction and valence band densities of
  states follow the expected T^(3/2) relationship.
- Thermal voltage increases linearly with temperature.
- Graph labels, units, legends, and scaling are consistent.

All four figures passed initial visual verification.

Experimental validation and temperature-dependent
bandgap modeling remain pending.

## Phase 1.10 — Initial Numerical Verification

### Objective

Establish automated numerical verification of the
semiconductor simulation framework using pytest.

### Implementation

Created the following automated testing modules:

- tests/test_constants.py
- tests/test_materials.py
- tests/test_carrier_concentration.py
- tests/test_simulation.py

### Verification Scope

- Universal physical constants
- Physical unit conversions
- Semiconductor material properties
- Thermal voltage calculations
- Effective density of states
- Intrinsic carrier concentration
- Temperature-dependent physical relationships
- Invalid input handling
- Simulation dataset integrity
- CSV export functionality

### Engineering Decisions

- Use pytest for automated numerical verification.
- Use relative numerical tolerances for floating-point
  calculations.
- Use parameterized tests for multiple materials and
  operating conditions.
- Use temporary directories for CSV export testing.
- Separate verification from experimental validation.

### Modeling Limitations

Numerical verification establishes consistency with
the implemented equations and selected parameters.

It does not establish agreement with experimental
semiconductor device behavior.

Temperature-dependent bandgap modeling and
experimental validation remain pending.

### Next Steps

Phase 2 — PN Junction Electrostatics.

### Execution Verification

Successfully initialized a 4H-SiC PN junction with:

- Acceptor concentration: 1e18 cm^-3
- Donor concentration: 1e16 cm^-3
- Operating temperature: 300 K
- Applied voltage: -10 V
- Bias condition: Reverse bias
- Thermal equilibrium: False

The device initialization and reverse-bias
classification produced the expected results.


### Execution Verification

Successfully verified all six semiconductor doping cases:

- Uncompensated N-type
- Uncompensated P-type
- Compensated N-type
- Compensated P-type
- Intrinsic semiconductor
- Fully compensated semiconductor

All net doping calculations, semiconductor
classifications, and majority/minority carrier
identifications matched analytical expectations.

Corrected a classification issue to distinguish
fully compensated semiconductors from intrinsic
semiconductors.

Verification result: 6/6 demonstration cases passed.

Phase 2.2 completed successfully.