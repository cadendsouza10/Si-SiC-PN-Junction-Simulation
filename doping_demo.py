from src.doping import (
    net_doping,
    semiconductor_type,
    majority_carrier,
    minority_carrier
)


def main():

    print("Semiconductor Doping Analysis")
    print("=" * 45)

    cases = [
        ("Uncompensated N-type", 1e16, 0),
        ("Uncompensated P-type", 0, 1e18),
        ("Compensated N-type", 1e17, 3e16),
        ("Compensated P-type", 2e16, 1e17),
        ("Intrinsic", 0, 0),
        ("Fully compensated", 1e16, 1e16)
    ]

    for name, N_D, N_A in cases:

        print(f"\nCase: {name}")
        print("-" * 45)

        print(f"Donor concentration: {N_D:.4e} cm^-3")
        print(f"Acceptor concentration: {N_A:.4e} cm^-3")

        print(f"Net doping: {net_doping(N_D, N_A):.4e} cm^-3")
        print(f"Classification: {semiconductor_type(N_D, N_A)}")
        print(f"Majority carrier: {majority_carrier(N_D, N_A)}")
        print(f"Minority carrier: {minority_carrier(N_D, N_A)}")


if __name__ == "__main__":
    main()