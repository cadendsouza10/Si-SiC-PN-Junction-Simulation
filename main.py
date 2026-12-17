"""
Main entry point for the semiconductor simulation project.
"""

from pathlib import Path

from src.materials import Si, SiC

from src.simulation import (
    temperature_sweep,
    export_csv
)


def main():

    print("Semiconductor PN Junction Simulation")
    print("=" * 45)

    # Simulation configuration
    materials = [Si, SiC]

    T_min = 300.0
    T_max = 900.0
    num_points = 601

    print("\nSimulation Configuration")
    print("-" * 45)

    print(f"Materials: {[m.name for m in materials]}")
    print(f"Minimum temperature: {T_min} K")
    print(f"Maximum temperature: {T_max} K")
    print(f"Points per material: {num_points}")

    # Run simulation
    results = temperature_sweep(
        materials=materials,
        T_min=T_min,
        T_max=T_max,
        num_points=num_points
    )

    # Export simulation results
    project_root = Path(__file__).resolve().parent

    output_path = (
        project_root / "data" / "temperature_sweep.csv"
    )

    export_csv(results, output_path)

    # Display simulation summary
    print("\nSimulation Results")
    print("-" * 45)

    print(f"Total data points: {len(results)}")
    print(f"Data columns: {len(results[0])}")
    print("Simulation completed successfully.")
    print("Results saved to: data/temperature_sweep.csv")


if __name__ == "__main__":
    main()
