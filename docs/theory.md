# Semiconductor Physics and Governing Equations

## 1. Thermal Voltage

Thermal voltage represents the characteristic voltage scale associated with thermal energy.

$$
V_T = \frac{k_BT}{q}
$$

This parameter is used in built-in potential calculations, carrier transport, and diode I-V characteristics.

## 2. Effective Density of States

The effective densities of states describe the thermally accessible carrier states near the conduction and valence band edges.

$$
N_C = 2\left(\frac{2\pi m_{n,DOS}^{*}k_BT}{h^2}\right)^{3/2}
$$

$$
N_V = 2\left(\frac{2\pi m_{p,DOS}^{*}k_BT}{h^2}\right)^{3/2}
$$

Assuming constant density-of-states effective masses:

$$
N_C(T) = N_C(300)\left(\frac{T}{300}\right)^{3/2}
$$

$$
N_V(T) = N_V(300)\left(\frac{T}{300}\right)^{3/2}
$$

## 3. Intrinsic Carrier Concentration

The intrinsic carrier concentration represents the equilibrium concentration of electrons and holes in an undoped semiconductor.

$$
n_i = \sqrt{N_CN_V}\exp\left(-\frac{E_g}{2k_BT}\right)
$$

### Physical Significance

- Larger bandgaps result in lower intrinsic carrier concentrations.
- Increasing temperature increases intrinsic carrier concentration.
- Silicon carbide has a substantially lower intrinsic carrier concentration than silicon due to its wider bandgap.
- Intrinsic carrier concentration influences built-in potential, minority carrier concentrations, and ideal reverse saturation current.

### Assumptions

- Thermal equilibrium.
- Nondegenerate carrier statistics.
- Constant bandgap in the preliminary model.
- Temperature-dependent effective densities of states.

### Future Improvements

Temperature-dependent bandgap models will be incorporated in Phase 6.

### Planned Implementation

src/carrier_concentration.py
