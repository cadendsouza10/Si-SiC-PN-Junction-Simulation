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
