"""
Semiconductor materials definitions for silicon and 4H-SiC.

Material parameters represent values at 300 K unless otherwise specified.
"""

from dataclasses import dataclass
from src.constants import epsilon_0, T_ref

# frozen to prevent accidental modification of material properties
@dataclass (frozen=True)
class Semiconductor:
    # physical proeprties of semiconductor material

    name: str

    # Electronic properties
    Eg: float             # Bandgap [eV]
    epsilon_r: float      # Relative permittivity

    # Carrier transport properties
    mu_n: float           # Electron mobility [cm^2/V/s]
    mu_p: float           # Hole mobility [cm^2/V/s]
    v_sat: float          # Saturation velocity [cm/s]

    # Breakdown properties
    E_crit: float         # Critical electric field [V/cm]

    # Thermal properties
    k_th: float           # Thermal conductivity [W/cm/K]

    # Effective density of states
    Nc_ref: float         # Conduction band DOS [cm^-3]
    Nv_ref: float         # Valence band DOS [cm^-3]

    # Reference temperature
    T_reference: float = T_ref

    # epsilon s = epsilon_r * epsilon_0
    @property
    def epsilon(self) -> float:
        """Absolute semiconductor permittivity [F/cm]."""
        return self.epsilon_r * epsilon_0


# silicon material definition
Si = Semiconductor(
    name="Silicon",
    Eg=1.12,
    epsilon_r=11.9,
    mu_n=1350.0,
    mu_p=450.0,
    v_sat=1.0e7,
    E_crit=3.0e5,
    k_th=1.5,
    Nc_ref=2.8e19,
    Nv_ref=1.04e19,
)

# 4H-Silicon Carbide material definition
SiC = Semiconductor(
    name="4H-SiC",
    Eg=3.26,
    epsilon_r=9.8,
    mu_n=1200.0,
    mu_p=120.0,
    v_sat=2.2e7,
    E_crit=2.8e6,
    k_th=4.9,
    Nc_ref=1.8e19,
    Nv_ref=2.1e19
)