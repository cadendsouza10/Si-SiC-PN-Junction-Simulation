"""
Universal constants used throughout the project.

Semiconductor electrostatic/transport calculations using mostly centimeter based units.

Quantum mechanical calculations require conversions to SI units.
"""

import math

# fundamental constants
q = 1.602176634e-19  # elementary charge, C
k_B = 1.380649e-23  # Boltzmann constant, J/K
k_B_eV = 8.617333262145e-5  # Boltzmann constant, eV/K

# vacuum permittivity
epsilon_0_SI = 8.8541878128e-12  # vacuum permittivity, F/m
epsilon_0 = epsilon_0_SI * 1e-2  # vacuum permittivity, F/cm

# quantum mechanical constants
h = 6.62607015e-34  # Planck constant, J*s
hbar = h / (2 * math.pi)  # reduced Planck constant, J*s
m_0 = 9.1093837015e-31  # electron rest mass, kg

# ref temp
T_ref = 300.0  # reference temperature, K

# conversion factors
CM_TO_M = 1e-2  # cm to m
M_TO_CM = 1e2  # m to cm
EV_TO_J = q  # eV to J
J_TO_EV = 1 / q  # J to eV