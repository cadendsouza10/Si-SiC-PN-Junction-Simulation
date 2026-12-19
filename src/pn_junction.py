"""
PN junction electrostatic module

Defines 1D abrupt semiconductor homojunction and operation conditions
"""

import math
from dataclasses import dataclass
from src.materials import Semiconductor
from src.constants import T_ref
from src.carrier_concentration import validate_temperature

@dataclass(frozen=True)
class PNJunction:
    """Represents an abrupt semiconductor PN junction"""

    material: Semiconductor
    N_A: float
    N_D: float
    T: float = T_ref
    V_A: float = 0.0

    # checks
    def __post_init__(self):
        if not isinstance(self.material, Semiconductor):
            raise TypeError("material must be an instance of Semiconductor")
        if not math.isfinite(self.N_A) or self.N_A <= 0:
            raise ValueError("N_A must be a positive finite number")
        if not math.isfinite(self.N_D) or self.N_D <= 0:
            raise ValueError("N_D must be a positive finite number")
        if not math.isfinite(self.T) or self.T <= 0:
            raise ValueError("T must be a positive finite number")
        if not math.isfinite(self.V_A):
            raise ValueError("V_A must be a finite number")

    @property
    def is_equilibrium(self) -> bool:
        """Check if the junction is in equilibrium/zero applied bias (V_A = 0)"""
        return self.V_A == 0.0

    @property
    def bias_condition(self) -> str:
        """Determine the bias condition of the junction"""
        if self.V_A < 0:
            return "Reverse Bias"
        elif self.V_A > 0:
            return "Forward Bias"
        else:
            return "Equilibrium"