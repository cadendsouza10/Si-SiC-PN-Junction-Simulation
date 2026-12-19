"""
Demonstration of PN junction device initialization.
"""

from src.materials import Si, SiC
from src.pn_junction import PNJunction


def display_junction(junction):

    print(f"\nMaterial: {junction.material.name}")
    print("-" * 45)

    print(f"Acceptor concentration: {junction.N_A:.4e} cm^-3")
    print(f"Donor concentration: {junction.N_D:.4e} cm^-3")
    print(f"Temperature: {junction.T:.1f} K")
    print(f"Applied voltage: {junction.V_A:.2f} V")
    print(f"Bias condition: {junction.bias_condition}")
    print(f"At equilibrium: {junction.is_equilibrium}")


def main():

    print("PN Junction Device Initialization")
    print("=" * 45)

    junctions = [
        PNJunction(Si, 1e18, 1e16, 300, 0),
        PNJunction(SiC, 1e18, 1e16, 300, 0),
        PNJunction(Si, 1e18, 1e16, 300, 0.5),
        PNJunction(SiC, 1e18, 1e16, 300, -10)
    ]

    for junction in junctions:
        display_junction(junction)


if __name__ == "__main__":
    main()
