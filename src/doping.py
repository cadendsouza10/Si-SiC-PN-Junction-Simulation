"""
Semiconductor doping module

Provides net doping calculations, semiconductor classification, and carrier type identification.

(Assume complete dopant ionization)
"""


import math

def validate_doping(N_D: float, N_A: float) -> None:
    """Validate donor and acceptor concentrations"""

    if not math.isfinite(N_D) or N_D < 0:
        raise ValueError("Donor concentration (N_D) must be a non-negative finite number.")

    if not math.isfinite(N_A) or N_A < 0:
        raise ValueError("Acceptor concentration (N_A) must be a non-negative finite number.")


def net_doping(N_D: float, N_A: float) -> float:
    """Calculate net doping concentration in cm^-3."""
    validate_doping(N_D, N_A)
    return N_D - N_A


def semiconductor_type(N_D: float, N_A: float) -> str:
    """Classify a semiconductor based on its doping."""

    N_net = net_doping(N_D, N_A)

    if N_net > 0:
        return "N-type"

    elif N_net < 0:
        return "P-type"

    elif N_D == 0 and N_A == 0:
        return "Intrinsic"

    return "Fully compensated"


def majority_carrier(N_D: float, N_A: float) -> str:
    """Identify the majority carrier type."""

    N_net = net_doping(N_D, N_A)

    if N_net > 0:
        return "Electrons"

    elif N_net < 0:
        return "Holes"

    return "Neither"


def minority_carrier(N_D: float, N_A: float) -> str:
    """Identify the minority carrier type."""

    N_net = net_doping(N_D, N_A)

    if N_net > 0:
        return "Holes"

    elif N_net < 0:
        return "Electrons"

    return "Neither"