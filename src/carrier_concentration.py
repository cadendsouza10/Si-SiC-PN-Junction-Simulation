"""
Temp-dependent semiconductor carrier concentration calculations.

Includes thermal voltage, effective density of states, and intrinsic carrier concentration calculations.
"""

import math

from src.constants import q, k_B, k_B_eV
from src.materials import Semiconductor

def validate_temperature(T: float) -> None:
    """Ensure temperature is finite and positive."""
    if not math.isfinite(T) or T <= 0:
        raise ValueError("Temperature must be a finite positive value.")

def thermal_voltage(T: float) -> float:
    """Calculate thermal voltage at temperature T [V]."""
    validate_temperature(T)
    return k_B * T / q

def conduction_band_dos (material: Semiconductor, T: float) -> float:
    """Calculate conduction band effective density of states at temperature T [cm^-3]."""
    validate_temperature(T)
    return material.Nc_ref * (T / material.T_reference) ** 1.5

def valence_band_dos (material: Semiconductor, T: float) -> float:
    """Calculate valence band effective density of states at temperature T [cm^-3]."""
    validate_temperature(T)
    return material.Nv_ref * (T / material.T_reference) ** 1.5

def intrinsic_carrier_concentration(material: Semiconductor, T: float) -> float:
    """Calculate intrinsic carrier concentration at temperature T [cm^-3]."""
    validate_temperature(T)
    Nc = conduction_band_dos(material, T)
    Nv = valence_band_dos(material, T)
    return math.sqrt(Nc * Nv) * math.exp(-material.Eg / (2 * k_B_eV * T))