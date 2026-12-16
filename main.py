from src.materials import Si, SiC


def display_material(material):
    """Display semiconductor material properties."""

    print(f"\nMaterial: {material.name}")
    print("-" * 40)

    print(f"Bandgap: {material.Eg:.2f} eV")
    print(f"Relative permittivity: {material.epsilon_r}")
    print(f"Absolute permittivity: {material.epsilon:.4e} F/cm")
    print(f"Electron mobility: {material.mu_n} cm^2/V/s")
    print(f"Hole mobility: {material.mu_p} cm^2/V/s")
    print(f"Critical electric field: {material.E_crit:.2e} V/cm")
    print(f"Thermal conductivity: {material.k_th} W/cm/K")
    print(f"Conduction band DOS: {material.Nc_ref:.2e} cm^-3")
    print(f"Valence band DOS: {material.Nv_ref:.2e} cm^-3")


if __name__ == "__main__":
    display_material(Si)
    display_material(SiC)
