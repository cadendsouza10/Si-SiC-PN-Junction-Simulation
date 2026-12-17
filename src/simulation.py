"""
Simulation framework for semiconductor devices and modeling
Performs parameter sweeps and exports structured simulation results
"""

import csv
from pathlib import Path
import numpy as np
from src.materials import Semiconductor
from src.carrier_concentration import (
    thermal_voltage,
    conduction_band_dos,
    valence_band_dos,
    intrinsic_carrier_concentration
)

def temperature_sweep(materials: list[Semiconductor], T_min: float = 300.0, T_max: float = 900.0, num_points: int = 601) -> list[dict]:
    """Calculate semiconductor properties over a temperature range."""

    if not np.isfinite(T_min) or not np.isfinite(T_max):
        raise ValueError("Temperature limits must be finite.")
    if T_min <= 0 or T_max <= T_min:
        raise ValueError("Invalid temperature range.")
    if num_points < 2:
        raise ValueError("At least two data points are required.")
    if not materials:
        raise ValueError("At least one material is required.")

    temperatures = np.linspace(
        T_min, T_max, num_points
    )
    results = []

    for material in materials:
        for T in temperatures:
            T = float(T)
            result = {
                "material": material.name,
                "temperature_K": T,
                "thermal_voltage_V": thermal_voltage(T),
                "Nc_cm3": conduction_band_dos(material, T),
                "Nv_cm3": valence_band_dos(material, T),
                "ni_cm3": intrinsic_carrier_concentration(
                    material, T
                )
            }
            results.append(result)
    return results

def export_csv(results: list[dict], filepath: str | Path) -> None:
    """Export simulation results to a CSV file."""

    if not results:
        raise ValueError("No simulation results to export.")

    filepath = Path(filepath)
    filepath.parent.mkdir(
        parents=True, exist_ok=True
    )

    with filepath.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )

        writer.writeheader()
        writer.writerows(results)